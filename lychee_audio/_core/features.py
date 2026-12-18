# SPDX-License-Identifier: Apache-2.0
# Modified for LycheeAudio's audio-only inference path. See _core/NOTICE.md.
import math

import torch


def norm_and_concat_per_token_rms(
    encoded_text: torch.Tensor,
    attention_mask: torch.Tensor,
) -> torch.Tensor:
    """Per-token RMSNorm normalization for V2 models.
    Args:
        encoded_text: [B, T, D, L]
        attention_mask: [B, T] binary mask
    Returns:
        [B, T, D*L] normalized tensor with padding zeroed out.
    """
    B, T, D, L = encoded_text.shape  # noqa: N806
    variance = torch.mean(encoded_text**2, dim=2, keepdim=True)  # [B,T,1,L]
    normed = encoded_text * torch.rsqrt(variance + 1e-6)
    normed = normed.reshape(B, T, D * L)
    mask_3d = attention_mask.bool().unsqueeze(-1)  # [B, T, 1]
    return torch.where(mask_3d, normed, torch.zeros_like(normed))


def _rescale_norm(x: torch.Tensor, target_dim: int, source_dim: int) -> torch.Tensor:
    """Rescale normalization: x * sqrt(target_dim / source_dim)."""
    return x * math.sqrt(target_dim / source_dim)


def convert_to_additive_mask(attention_mask: torch.Tensor, dtype: torch.dtype) -> torch.Tensor:
    """Convert binary attention mask to additive form for transformer masking."""
    return (attention_mask.to(torch.int64) - 1).to(dtype).reshape(
        (attention_mask.shape[0], 1, -1, attention_mask.shape[-1])
    ) * torch.finfo(dtype).max


def _compute_right_pad_order(additive_mask: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """Compute the index permutation that places valid tokens before pads in each row.
    Stable sort: valid tokens keep their relative order. Idempotent for inputs already
    right-padded. The sort and reordered mask depend only on the mask, so they can be
    computed once and reused across multiple feature tensors that share the mask.
    Args:
        additive_mask: (B, 1, 1, S) additive mask, ``0.0`` for valid, ``-finfo.max`` for pad.
    Returns:
        ``(sort_idx, reordered_additive_mask)``: ``sort_idx`` is (B, S); the reordered mask
        has the same shape as the input.
    """
    binary = (additive_mask[:, 0, 0, :] >= 0).to(torch.int32)  # (B, S)
    sort_idx = torch.argsort(binary, dim=-1, descending=True, stable=True)  # (B, S)
    new_binary = torch.gather(binary, 1, sort_idx)
    new_additive = (new_binary.to(additive_mask.dtype) - 1) * torch.finfo(additive_mask.dtype).max
    return sort_idx, new_additive[:, None, None, :]


def _apply_right_pad_order(features: torch.Tensor, sort_idx: torch.Tensor) -> torch.Tensor:
    """Apply a precomputed right-pad permutation (from ``_compute_right_pad_order``) to features."""
    return torch.gather(features, 1, sort_idx.unsqueeze(-1).expand_as(features))
