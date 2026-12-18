"""Validate three local safetensors files before loading any model weights."""

import json
from dataclasses import dataclass
from pathlib import Path

import torch
from safetensors import safe_open
from torch import nn

from ._core.codec.config import AudioDecoderConfigurator, VocoderConfigurator
from ._core.connector import AudioEmbeddings1DConnectorConfigurator
from ._core.transformer import AudioTransformer
from .conditioning import AudioConditioner


@dataclass(frozen=True)
class ModelPaths:
    """Paths to the audio transformer, packed Gemma encoder and stereo codec."""

    checkpoint: Path | str
    text_encoder: Path | str
    audio_vae: Path | str

    def resolve(self) -> "ModelPaths":
        files = []
        for path in (self.checkpoint, self.text_encoder, self.audio_vae):
            path = Path(path).expanduser()
            if path.suffix != ".safetensors" or not path.is_file():
                raise ValueError(f"Expected a readable safetensors file at {path}")
            files.append(path.resolve())
        return ModelPaths(*files)


@dataclass
class _Component:
    module: nn.Module
    path: Path
    # Each pair translates a local state_dict prefix to a prefix in the file.
    prefixes: tuple[tuple[str, str], ...]

    def read(
        self, device: torch.device | None = None, dtype: torch.dtype | None = None
    ) -> dict[str, torch.Tensor]:
        """Validate expected tensor shapes. Only read data if a destination device was given."""
        state = {}
        with safe_open(self.path, framework="pt", device="cpu") as file:
            keys = set(file.keys())
            for name, target in self.module.state_dict().items():
                source = next(
                    (
                        external + name.removeprefix(local)
                        for local, external in self.prefixes
                        if name.startswith(local)
                    ),
                    None,
                )
                if source not in keys:
                    raise ValueError(f"{self.path.name} is missing {source or name}")
                shape = tuple(file.get_slice(source).get_shape())
                if shape != tuple(target.shape):
                    raise ValueError(f"{source} has shape {shape}, expected {tuple(target.shape)}")
                if device is not None:
                    value = file.get_tensor(source)
                    state[name] = value.to(
                        device=device, dtype=dtype if value.is_floating_point() else value.dtype
                    )
        return state

    def load(self, device: torch.device, dtype: torch.dtype) -> nn.Module:
        state = self.read(device, dtype)
        self.module.load_state_dict(state, strict=True, assign=True)
        return self.module.to(device).eval().requires_grad_(False)


def _metadata(path: Path, key: str) -> tuple[dict, set[str]]:
    with safe_open(path, framework="pt", device="cpu") as file:
        raw = file.metadata() or {}
        if key not in raw:
            raise ValueError(f"{path.name} must contain {key} metadata")
        metadata = {key: json.loads(raw[key])}
        if "gemma_source_checkpoint" in raw:
            metadata["gemma_source_checkpoint"] = json.loads(raw["gemma_source_checkpoint"])
        return metadata, set(file.keys())


def _validate_config(config: dict) -> None:
    if not config.get("caption_proj_before_connector"):
        raise ValueError("Expected a packed text encoder with an audio projection before the connector")
    expected = {
        "dropout": 0,
        "attention_bias": True,
        "activation_fn": "gelu-approximate",
        "use_linear_projection": False,
        "only_cross_attention": False,
        "cross_attention_norm": True,
        "double_self_attention": False,
        "upcast_attention": False,
        "standardization_norm": "rms_norm",
        "norm_elementwise_affine": False,
        "qk_norm": "rms_norm",
        "positional_embedding_type": "rope",
        "use_middle_indices_grid": True,
        "caption_projection_first_linear": False,
        "caption_proj_input_norm": False,
        "caption_projection_second_linear": False,
    }
    for key, value in expected.items():
        if config.get(key, value) != value:
            raise ValueError(f"Unsupported transformer setting {key}={config[key]!r}")


def _components(paths: ModelPaths) -> dict[str, _Component]:
    audio, _ = _metadata(paths.checkpoint, "config")
    text, text_keys = _metadata(paths.text_encoder, "gemma_config")
    vae, _ = _metadata(paths.audio_vae, "config")
    config = audio["config"].get("transformer")
    if not config:
        raise ValueError("The checkpoint must include config.transformer")
    _validate_config(config)
    if "tokenizer_json" not in text_keys:
        raise ValueError("The packed text encoder must include tokenizer_json")
    if not vae["config"].get("vocoder") or not vae["config"].get("audio_vae"):
        raise ValueError("The audio VAE asset must contain decoder and vocoder configurations")

    from ._core.gemma import text_config, text_encoder

    gemma = text_config(text["gemma_config"], audio)
    encoder = text_encoder(gemma)
    with torch.device("meta"):
        transformer = AudioTransformer(config)
        connector = AudioEmbeddings1DConnectorConfigurator.from_metadata(audio)
        projection = nn.Linear(gemma.hidden_size * (1 + gemma.num_hidden_layers), transformer.dim)
        decoder = AudioDecoderConfigurator.from_metadata(vae)
        vocoder = VocoderConfigurator.from_metadata(vae)

    if not decoder.mel_bins:
        raise ValueError("The audio VAE must declare its mel bin count")
    latent_width = decoder.z_channels * (decoder.mel_bins // 4)
    if (
        decoder.mel_bins != 64
        or decoder.out_ch != 2
        or decoder.ch != latent_width
        or transformer.audio_patchify_proj.in_features != latent_width
        or transformer.audio_proj_out.out_features != latent_width
    ):
        raise ValueError("Incompatible stereo codec and transformer latent dimensions")
    if (
        connector.inner_dim != transformer.dim
        or config.get("audio_cross_attention_dim", transformer.dim) != transformer.dim
    ):
        raise ValueError("Incompatible connector and transformer context dimensions")

    # Packed language models use either a nested Hugging Face or flat layout.
    prefix = next(
        (
            p
            for p in ("model.language_model.", "model.", "language_model.model.")
            if p + "embed_tokens.weight" in text_keys
        ),
        None,
    )
    if prefix is None:
        raise ValueError("No Gemma token embeddings in packed text encoder")
    root = "model.diffusion_model."
    parts = {
        "transformer": _Component(transformer, paths.checkpoint, (("", root),)),
        "connector": _Component(connector, paths.checkpoint, (("", root + "audio_embeddings_connector."),)),
        "projection": _Component(
            projection, paths.text_encoder, (("", "text_embedding_projection.audio_aggregate_embed."),)
        ),
        "decoder": _Component(
            decoder,
            paths.audio_vae,
            (("per_channel_statistics.", "audio_vae.per_channel_statistics."), ("", "audio_vae.decoder.")),
        ),
        "vocoder": _Component(vocoder, paths.audio_vae, (("", "vocoder."),)),
        "encoder": _Component(encoder, paths.text_encoder, (("", prefix),)),
    }
    for component in parts.values():
        component.read()
    return parts


def check_weights(paths: ModelPaths) -> ModelPaths:
    """Check the configuration, required tensor names and shapes on CPU."""
    paths = paths.resolve()
    _components(paths)
    return paths


def load_components(
    paths: ModelPaths, device: torch.device, dtype: torch.dtype, min_tokens: int, max_tokens: int
):
    paths = paths.resolve()
    parts = _components(paths)
    from ._core.gemma import load_tokenizer

    tokenizer = load_tokenizer(paths.text_encoder, max_tokens)
    conditioner = AudioConditioner(
        parts["encoder"].load(device, dtype),
        tokenizer,
        parts["projection"].load(device, dtype),
        parts["connector"].load(device, dtype),
        min_tokens,
        max_tokens,
    )
    return (
        conditioner,
        parts["transformer"].load(device, dtype),
        parts["decoder"].load(device, dtype),
        parts["vocoder"].load(device, torch.float32),
    )
