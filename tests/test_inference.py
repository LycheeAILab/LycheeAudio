"""Exercise the inference path with small, random local weights. No downloads."""

import json
import wave
from pathlib import Path

import pytest
import torch
from safetensors import safe_open
from safetensors.torch import load_file, save_file
from tokenizers import Tokenizer, models, pre_tokenizers
from transformers import AutoModel, Gemma4UnifiedTextConfig

from lychee_audio import AudioTransformer, LycheeAudio, ModelPaths, check_weights, infer, save_wav
from lychee_audio._core.codec.config import AudioDecoderConfigurator, VocoderConfigurator
from lychee_audio._core.connector import AudioEmbeddings1DConnectorConfigurator
from lychee_audio._core.schedule import noise_schedule


def _write(path: Path, tensors: dict, **metadata):
    save_file(tensors, str(path), metadata={k: json.dumps(v) for k, v in metadata.items()})


def _state(module, prefix):
    return {prefix + k: v for k, v in module.state_dict().items()}


@pytest.fixture()
def paths(tmp_path):
    torch.manual_seed(42)
    files = ModelPaths(
        tmp_path / "audio.safetensors", tmp_path / "text.safetensors", tmp_path / "vae.safetensors"
    )
    config = dict(
        num_layers=2,
        audio_attention_head_dim=8,
        audio_num_attention_heads=2,
        audio_in_channels=16,
        audio_out_channels=16,
        audio_cross_attention_dim=16,
        audio_connector_attention_head_dim=8,
        audio_connector_num_attention_heads=2,
        audio_connector_num_layers=1,
        caption_proj_before_connector=True,
        cross_attention_adaln=True,
        apply_gated_attention=True,
        audio_ff_bias=False,
    )
    audio = {"config": {"transformer": config}}
    connector = AudioEmbeddings1DConnectorConfigurator.from_metadata(audio)
    transformer = AudioTransformer(config)
    for name, param in transformer.named_parameters():
        if "scale_shift_table" in name:
            torch.nn.init.normal_(param, std=0.1)
    _write(
        files.checkpoint,
        {
            **_state(transformer, "model.diffusion_model."),
            **_state(connector, "model.diffusion_model.audio_embeddings_connector."),
        },
        **audio,
    )

    text = Gemma4UnifiedTextConfig(
        vocab_size=16,
        hidden_size=16,
        intermediate_size=32,
        num_hidden_layers=2,
        num_attention_heads=2,
        num_key_value_heads=1,
        head_dim=8,
        global_head_dim=8,
        layer_types=["sliding_attention", "full_attention"],
        max_position_embeddings=256,
    )
    tokenizer = Tokenizer(
        models.WordLevel({"<pad>": 0, "<eos>": 1, "<bos>": 2, "<unk>": 3, "hello": 4}, unk_token="<unk>")
    )
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()
    options = {"pad_token": "<pad>", "bos_token": "<bos>", "eos_token": "<eos>", "unk_token": "<unk>"}
    _write(
        files.text_encoder,
        {
            **_state(AutoModel.from_config(text), "model.language_model."),
            **_state(torch.nn.Linear(48, 16), "text_embedding_projection.audio_aggregate_embed."),
            "tokenizer_json": torch.tensor(list(tokenizer.to_str().encode()), dtype=torch.uint8),
            "hf_asset__tokenizer_config.json": torch.tensor(
                list(json.dumps(options).encode()), dtype=torch.uint8
            ),
        },
        gemma_config={"model_type": "gemma4_unified", "text_config": text.to_dict()},
    )

    decoder_config = dict(
        ch=16,
        ch_mult=[1, 1, 1],
        z_channels=1,
        mel_bins=64,
        num_res_blocks=0,
        attn_resolutions=[],
        mid_block_add_attention=False,
    )
    vae = {
        "config": {
            "audio_vae": {"model": {"params": {"ddconfig": decoder_config}}},
            "vocoder": dict(
                resblock="1",
                stereo=True,
                upsample_initial_channel=8,
                resblock_kernel_sizes=[3],
                resblock_dilation_sizes=[[1, 3, 5]],
                upsample_rates=[4],
                upsample_kernel_sizes=[8],
                output_sampling_rate=400,
            ),
        }
    }
    decoder = AudioDecoderConfigurator.from_metadata(vae)
    vocoder = VocoderConfigurator.from_metadata(vae)
    state = {
        ("audio_vae." if k.startswith("per_channel_statistics.") else "audio_vae.decoder.") + k: v
        for k, v in decoder.state_dict().items()
    }
    _write(files.audio_vae, {**state, **_state(vocoder, "vocoder.")}, **vae)
    return files


def test_pipeline(paths, tmp_path):
    assert check_weights(paths) == paths
    model = LycheeAudio(paths, device="cpu")
    calls = []
    model.transformer.register_forward_hook(lambda *args: calls.append("velocity"))
    audio = model.generate("hello", 0.12, steps=2)
    assert len(calls) == 4
    assert audio.waveform.shape == (2, 48)
    assert torch.isfinite(audio.waveform).all() and audio.waveform.any()
    calls.clear()
    model.generate("hello", 0.12, steps=1, cfg=1)
    assert len(calls) == 1
    output = tmp_path / "test.wav"
    repeated = infer(paths, "hello", 0.12, device="cpu", steps=2, output=output)
    torch.testing.assert_close(audio.waveform, repeated.waveform, rtol=0, atol=0)
    with wave.open(str(output)) as wav:
        assert (wav.getnchannels(), wav.getframerate(), wav.getnframes(), wav.getsampwidth()) == (
            2,
            400,
            48,
            2,
        )
    with pytest.raises(FileExistsError):
        save_wav(audio, output)
    with pytest.raises(ValueError, match="nonempty"):
        model.generate(" ", 1.0)


def test_missing_connector(paths):
    tensors = load_file(str(paths.checkpoint))
    del tensors["model.diffusion_model.audio_embeddings_connector.learnable_registers"]
    with safe_open(paths.checkpoint, framework="pt") as file:
        metadata = file.metadata()
    other = paths.checkpoint.with_name("incomplete.safetensors")
    save_file(tensors, other, metadata=metadata)
    with pytest.raises(ValueError, match="learnable_registers"):
        check_weights(ModelPaths(other, paths.text_encoder, paths.audio_vae))


@pytest.mark.parametrize("steps", [1, 2, 20, 32])
def test_schedule(steps):
    sigmas = noise_schedule(steps)
    assert sigmas.shape == (steps + 1,)
    assert sigmas[0].item() == pytest.approx(1.0, abs=1e-6) and sigmas[-1] == 0
    assert (sigmas[1:] < sigmas[:-1]).all()


@pytest.mark.parametrize("options", [{"steps": 0}, {"cfg": float("nan")}, {"seed": -1}])
def test_reject_invalid_options_before_loading(options):
    with pytest.raises(ValueError, match="sampling step|Seed"):
        infer(ModelPaths("missing", "missing", "missing"), "hello", 1.0, device="cpu", **options)


def test_flat_encoder_and_bandwidth_extension(paths, tmp_path):
    # A second export layout uses flat text weights and a nested, two-stage vocoder.
    with safe_open(paths.text_encoder, framework="pt") as file:
        metadata = file.metadata()
        tensors = {k.replace("model.language_model.", "model."): file.get_tensor(k) for k in file.keys()}
    flat = tmp_path / "flat.safetensors"
    save_file(tensors, flat, metadata=metadata)

    with safe_open(paths.audio_vae, framework="pt") as file:
        config = json.loads(file.metadata()["config"])
        state = {k: file.get_tensor(k) for k in file.keys() if k.startswith("audio_vae.")}
    params = dict(
        resblock="AMP1",
        stereo=True,
        activation="snakebeta",
        upsample_initial_channel=16,
        resblock_kernel_sizes=[3],
        resblock_dilation_sizes=[[1, 3, 5]],
    )
    config["vocoder"] = {
        "vocoder": dict(**params, upsample_rates=[12, 10, 2], upsample_kernel_sizes=[24, 20, 4]),
        "bwe": dict(
            **params,
            upsample_rates=[12, 10, 4],
            upsample_kernel_sizes=[24, 20, 8],
            input_sampling_rate=24000,
            output_sampling_rate=48000,
            n_fft=1024,
            hop_length=240,
            num_mels=64,
        ),
    }
    vocoder = VocoderConfigurator.from_metadata({"config": config})
    nested = tmp_path / "nested.safetensors"
    _write(nested, {**state, **_state(vocoder, "vocoder.")}, config=config)

    model = LycheeAudio(ModelPaths(paths.checkpoint, flat, nested), device="cpu", text_max_tokens=128)
    audio = model.generate("hello", 0.12, steps=2)
    assert audio.sampling_rate == 48000
    assert audio.waveform.shape == (2, 5760)
    with pytest.raises(ValueError, match="token limit"):
        model.generate("hello " * 129, 0.12)
