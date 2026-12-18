"""Generate a stereo WAV from a single LycheeAudio prompt."""

from __future__ import annotations

import argparse
from pathlib import Path

import torch


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--checkpoint", type=Path, required=True, help="Audio transformer and connector safetensors."
    )
    parser.add_argument(
        "--text-encoder", type=Path, required=True, help="Packed Gemma encoder with audio projection."
    )
    parser.add_argument(
        "--audio-vae", type=Path, required=True, help="Audio VAE safetensors with decoder and vocoder."
    )
    prompt = parser.add_mutually_exclusive_group()
    prompt.add_argument("--prompt", help="Complete natural language prompt.")
    prompt.add_argument("--prompt-file", type=Path, help="UTF-8 file containing one complete prompt.")
    parser.add_argument("--duration", type=float, help="Requested audio duration in seconds.")
    parser.add_argument("--output", type=Path, help="Destination WAV file.")
    parser.add_argument("--steps", type=int, default=32)
    parser.add_argument("--cfg", type=float, default=2.0)
    parser.add_argument("--seed", type=int, default=44)
    parser.add_argument("--device", default="cuda:0")
    parser.add_argument("--text-min-tokens", type=int, default=128)
    parser.add_argument("--text-max-tokens", type=int, default=4096)
    parser.add_argument(
        "--check", action="store_true", help="Inspect weight compatibility without allocating model tensors."
    )
    args = parser.parse_args()

    from safetensors import SafetensorError

    from . import ModelPaths, check_weights, infer

    paths = ModelPaths(args.checkpoint, args.text_encoder, args.audio_vae)
    try:
        if args.check:
            check_weights(paths)
            print("Checkpoint, packed encoder and audio codec tensor layouts are compatible.")
            return

        text = args.prompt_file.read_text(encoding="utf-8-sig") if args.prompt_file else args.prompt
        if not text or not text.strip() or args.duration is None or args.output is None:
            parser.error("Provide --prompt or --prompt-file, --duration and --output")
        if args.device.startswith("cuda") and not torch.cuda.is_available():
            parser.error(
                "CUDA is unavailable. Select --device cpu or install a matching CUDA build of PyTorch."
            )
        audio = infer(
            paths,
            text,
            args.duration,
            device=args.device,
            steps=args.steps,
            cfg=args.cfg,
            seed=args.seed,
            text_min_tokens=args.text_min_tokens,
            text_max_tokens=args.text_max_tokens,
            output=args.output,
        )
    except (OSError, ValueError, SafetensorError) as exc:
        parser.error(str(exc))
    print(f"Saved {args.output} at {audio.sampling_rate} Hz")


if __name__ == "__main__":
    main()
