# SPDX-License-Identifier: Apache-2.0
# Modified for LycheeAudio's audio-only inference path. See _core/NOTICE.md.
"""Shifted noise schedule for the audio sampler."""

import math

import torch


def noise_schedule(steps: int) -> torch.Tensor:
    """Return K+1 noise levels, including the final zero."""
    if type(steps) is not int or steps < 1:
        raise ValueError("steps must be a positive integer")
    sigma = torch.linspace(1.0, 0.0, steps + 1, dtype=torch.float32)
    if steps == 1:
        return sigma
    # The exported sampler uses a fixed 4096-token shift anchor, independent of duration.
    shift = math.exp(2.05)
    nonzero = shift / (shift + (1 / sigma[:-1] - 1))
    # Stretch the positive part so the last prediction is made at sigma = 0.1.
    scale = (1.0 - nonzero[-1]) / 0.9
    sigma[:-1] = 1.0 - (1.0 - nonzero) / scale
    return sigma
