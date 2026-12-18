# SPDX-License-Identifier: Apache-2.0
# Modified for LycheeAudio's audio-only inference path. See _core/NOTICE.md.
"""Read the text backbone and tokenizer from one packed Gemma export."""

import json
from pathlib import Path

import torch
from safetensors import safe_open
from tokenizers import Tokenizer
from transformers import AutoConfig, AutoModel, PreTrainedTokenizerFast


def text_config(config: dict, metadata: dict):
    family = config.get("model_type")
    if family not in ("gemma3", "gemma4", "gemma4_unified"):
        raise ValueError(f"Unsupported Gemma model_type {family!r}")
    expected = metadata.get("gemma_source_checkpoint")
    if expected is not None and expected.get("gemma_version") != config.get("gemma_version"):
        raise ValueError("Gemma version differs from the checkpoint's gemma_source_checkpoint")
    if not config.get("text_config"):
        raise ValueError("Packed Gemma export is missing text_config")
    return AutoConfig.for_model(family, text_config=config["text_config"]).text_config


def text_encoder(config) -> torch.nn.Module:
    # The LM is the only submodel used by a text prompt. Construct its parameters
    # on meta and rebuild the derived, non-persistent buffers on CPU.
    with torch.device("meta"):
        encoder = AutoModel.from_config(config)
    encoder.rotary_emb = type(encoder.rotary_emb)(config)
    encoder.embed_tokens.register_buffer(
        "embed_scale", torch.tensor(config.hidden_size**0.5), persistent=False
    )
    if hasattr(encoder, "embed_tokens_per_layer"):
        encoder.embed_tokens_per_layer.register_buffer(
            "embed_scale", torch.tensor(config.hidden_size_per_layer_input**0.5), persistent=False
        )
    return encoder


def load_tokenizer(path: Path, max_tokens: int) -> PreTrainedTokenizerFast:
    with safe_open(path, framework="pt", device="cpu") as file:
        raw = file.get_tensor("tokenizer_json").to(torch.uint8).numpy().tobytes()
        name = "tokenizer_config.json"
        key = "hf_asset__" + name
        if key in file.keys():
            config = file.get_tensor(key).to(torch.uint8).numpy().tobytes()
        else:
            config = (file.metadata() or {}).get(name)
        if not config:
            raise ValueError(f"{path} does not contain {name}")
    # These settings only apply to from_pretrained or are specified here.
    skip = {
        "tokenizer_class",
        "auto_map",
        "model_max_length",
        "backend",
        "is_local",
        "local_files_only",
        "processor_class",
        "added_tokens_decoder",
        "tokenizer_object",
        "tokenizer_file",
    }
    options = {k: v for k, v in json.loads(config).items() if k not in skip}
    tokenizer = PreTrainedTokenizerFast(
        tokenizer_object=Tokenizer.from_buffer(raw),
        model_max_length=max_tokens,
        **options,
    )
    tokenizer.padding_side = "left"
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    if tokenizer.bos_token_id is None or tokenizer.pad_token_id is None:
        raise ValueError("The packed tokenizer must define BOS and padding or EOS tokens")
    return tokenizer
