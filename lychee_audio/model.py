"""Single-device LycheeAudio inference from text to a decoded waveform."""

from __future__ import annotations

import math
import wave
from itertools import pairwise
from pathlib import Path

import torch
from torch import nn

from ._core.audio import Audio, AudioLatentShape
from ._core.codec.decoder import decode_audio
from ._core.schedule import noise_schedule
from .weights import ModelPaths, load_components


def _validate_request(prompt: str, duration: float, steps: int, cfg: float, seed: int) -> None:
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Provide a nonempty prompt")
    if type(duration) not in (int, float) or not math.isfinite(duration) or duration <= 0:
        raise ValueError("Duration must be finite and positive")
    if (
        type(steps) is not int
        or steps < 1
        or type(cfg) not in (float, int)
        or not math.isfinite(cfg)
        or cfg < 0
    ):
        raise ValueError("Use at least one sampling step and a finite nonnegative CFG")
    if type(seed) is not int or not 0 <= seed < 2**63:
        raise ValueError("Seed must be an integer in [0, 2**63)")


class LycheeAudio(nn.Module):
    """Load a compatible checkpoint once and reuse the model across prompts."""

    def __init__(
        self,
        paths: ModelPaths,
        *,
        device: str | torch.device = "cuda:0",
        text_min_tokens: int = 128,
        text_max_tokens: int = 4096,
    ) -> None:
        super().__init__()
        if (
            type(text_min_tokens) is not int
            or type(text_max_tokens) is not int
            or not 128 <= text_min_tokens <= text_max_tokens
            or text_min_tokens % 128
            or text_max_tokens % 128
        ):
            raise ValueError("Text padding bounds must be positive multiples of 128 in ascending order")
        self.device = torch.device(device)
        if self.device.type not in ("cuda", "cpu"):
            raise ValueError("This inference runner supports CUDA and CPU devices")
        if self.device.type == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("CUDA was selected but is unavailable")
        self.dtype = torch.bfloat16
        self.conditioner, self.transformer, self.decoder, self.vocoder = load_components(
            paths,
            self.device,
            self.dtype,
            text_min_tokens,
            text_max_tokens,
        )
        self.patchifier = self.decoder.patchifier
        self.latent_channels = self.decoder.z_channels
        self.latent_mel_bins = self.decoder.mel_bins // self.patchifier.audio_latent_downsample_factor
        self.eval().requires_grad_(False)

    @torch.inference_mode()
    def generate(
        self,
        prompt: str,
        duration: float,
        *,
        seed: int = 44,
        steps: int = 32,
        cfg: float = 2.0,
    ) -> Audio:
        """Return a stereo waveform at the vocoder sample rate."""
        _validate_request(prompt, duration, steps, cfg, seed)
        sample_rate = self.vocoder.output_sampling_rate
        samples = round(duration * sample_rate)
        if samples < 1:
            raise ValueError("Duration is shorter than one output sample")

        positive, negative = self.conditioner(prompt, guidance=cfg != 1.0)
        # Include the endpoint frame required by the causal audio codec.
        frames_per_second = self.patchifier.sample_rate / (
            self.patchifier.hop_length * self.patchifier.audio_latent_downsample_factor
        )
        tokens = math.ceil(duration * frames_per_second) + 1
        shape = AudioLatentShape(
            batch=1, channels=self.latent_channels, frames=tokens, mel_bins=self.latent_mel_bins
        )
        positions = self.patchifier.get_patch_grid_bounds(shape, device=self.device)
        generator = torch.Generator(device=self.device).manual_seed(seed)
        state = torch.randn(
            (1, tokens, self.latent_channels * self.latent_mel_bins),
            generator=generator,
            device=self.device,
            dtype=torch.float32,
        )
        sigmas = noise_schedule(steps).to(self.device)
        for sigma, next_sigma in pairwise(sigmas):
            latent = state.to(self.dtype)
            velocity = self.transformer(latent, sigma, positions, positive).float()
            if negative is not None:
                unconditioned = self.transformer(latent, sigma, positions, negative).float()
                velocity = unconditioned + cfg * (velocity - unconditioned)
            # One Euler update after the entire transformer stack and guidance.
            state = state + (next_sigma - sigma) * velocity

        if not torch.isfinite(state).all():
            raise ValueError("Sampling produced nonfinite latents")
        latent = self.patchifier.unpatchify(state.to(self.dtype), shape)
        audio = decode_audio(latent, self.decoder, self.vocoder)
        waveform = audio.waveform
        if waveform.ndim != 2 or waveform.shape[0] != 2 or waveform.shape[-1] < samples:
            raise ValueError("The decoder did not produce enough stereo samples for the requested duration")
        waveform = waveform[:, :samples]
        if not torch.isfinite(waveform).all() or not waveform.any():
            raise ValueError("Decoder returned nonfinite or silent audio")
        return Audio(waveform=waveform.float().cpu(), sampling_rate=audio.sampling_rate)


def save_wav(audio: Audio, path: Path | str) -> None:
    """Write a stereo PCM16 WAV without replacing an existing file."""
    if audio.waveform.ndim != 2 or audio.waveform.shape[0] != 2 or audio.waveform.shape[-1] == 0:
        raise ValueError("A nonempty, channel-first stereo waveform is required")
    if not torch.isfinite(audio.waveform).all() or audio.sampling_rate <= 0:
        raise ValueError("Expected finite samples at a positive sampling rate")
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    pcm = (audio.waveform.detach().float().cpu().T * 32768).round().clamp(-32768, 32767).to(torch.int16)
    data = pcm.contiguous().numpy().astype("<i2", copy=False).tobytes()
    with destination.open("xb") as stream:
        try:
            with wave.open(stream, "wb") as wav:
                wav.setnchannels(2)
                wav.setsampwidth(2)
                wav.setframerate(audio.sampling_rate)
                wav.writeframes(data)
        except BaseException:
            stream.close()
            destination.unlink(missing_ok=True)
            raise


def infer(
    paths: ModelPaths,
    prompt: str,
    duration: float,
    *,
    output: Path | str | None = None,
    device: str | torch.device = "cuda:0",
    seed: int = 44,
    steps: int = 32,
    cfg: float = 2.0,
    text_min_tokens: int = 128,
    text_max_tokens: int = 4096,
) -> Audio:
    """Synthesize one prompt, optionally writing a new WAV. Reuse LycheeAudio for multiple calls."""
    _validate_request(prompt, duration, steps, cfg, seed)
    if output is not None and (Path(output).exists() or Path(output).suffix.lower() != ".wav"):
        raise ValueError("Choose a new .wav output path")
    model = LycheeAudio(
        paths, device=device, text_min_tokens=text_min_tokens, text_max_tokens=text_max_tokens
    )
    audio = model.generate(prompt, duration, seed=seed, steps=steps, cfg=cfg)
    if output is not None:
        save_wav(audio, output)
    return audio
