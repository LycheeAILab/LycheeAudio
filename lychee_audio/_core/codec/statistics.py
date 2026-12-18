# SPDX-License-Identifier: Apache-2.0
# Modified for LycheeAudio's audio-only inference path. See _core/NOTICE.md.
import torch
from torch import nn


class PerChannelStatistics(nn.Module):
    """
    Per-channel statistics for normalizing and denormalizing the latent representation.
    These statistics are computed across the dataset and stored with the decoder.
    Defaults are identity (std=1, mean=0) so models constructed without a checkpoint
    do not inherit allocator garbage / NaNs from ``torch.empty``.
    """

    def __init__(self, latent_channels: int = 128) -> None:
        super().__init__()
        self.register_buffer("std-of-means", torch.ones(latent_channels))
        self.register_buffer("mean-of-means", torch.zeros(latent_channels))

    def un_normalize(self, x: torch.Tensor) -> torch.Tensor:
        return (x * self.get_buffer("std-of-means").to(x)) + self.get_buffer("mean-of-means").to(x)
