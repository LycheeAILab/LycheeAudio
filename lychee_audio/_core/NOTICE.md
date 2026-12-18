# Third-party notices

This directory contains an audio-only adaptation of LTX Core 1.6.2, part of
[LTX-2](https://github.com/Lightricks/LTX-2) by Lightricks. The source snapshot
supplied with the inference export is licensed under the [Apache License,
Version 2.0](LICENSE).

LycheeAudio changes include a standalone audio transformer and PyTorch attention
path, the text-only Gemma integration, a reduced codec and scheduler, and revised
imports and configuration handling. Video, training and other unused components
are omitted. The license covers the adapted source code. Model weights are
separate and are subject to their own terms.

## Notice from the supplied source snapshot

> # Bundled LTX Core
>
> LTX Core is part of the LTX-2 project by Lightricks. This directory contains
> the source snapshot used by the exported inference implementation.
>
> The source files are preserved. The package build configuration was adapted
> to use setuptools and explicitly include the bundled Gemma prompt assets.
>
> The software license is included in `LICENSE`. Model weights are distributed
> separately from this source snapshot.

## BigVGAN

The resampling functions in `codec/vocoder.py` adapt code from
[NVIDIA BigVGAN](https://github.com/NVIDIA/BigVGAN).

MIT License

Copyright (c) 2024 NVIDIA CORPORATION.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
