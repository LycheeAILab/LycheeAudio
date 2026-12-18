# SPDX-License-Identifier: Apache-2.0
# Modified for LycheeAudio's audio-only inference path. See _core/NOTICE.md.
"""Audio velocity predictor. Parameter names follow the exported checkpoint."""

import torch
from torch import Tensor, nn

from .adaln import AdaLayerNormSingle, adaln_embedding_coefficient
from .attention import Attention
from .feed_forward import FeedForward
from .rope import RopeType, generate_freq_grid_np, generate_freq_grid_pytorch, precompute_freqs_cis
from .utils import rms_norm


class AudioBlock(nn.Module):
    """Self-attention, text cross-attention and a feed-forward residual."""

    def __init__(self, config: dict):
        super().__init__()
        heads = config.get("audio_num_attention_heads", 32)
        head_dim = config.get("audio_attention_head_dim", 64)
        dim = heads * head_dim
        self.eps = config.get("norm_eps", 1e-6)
        args = dict(
            query_dim=dim,
            heads=heads,
            dim_head=head_dim,
            norm_eps=self.eps,
            rope_type=RopeType(config.get("rope_type", "split")),
            apply_gated_attention=config.get("apply_gated_attention", False),
        )
        self.audio_attn1 = Attention(**args)
        self.audio_attn2 = Attention(context_dim=config.get("audio_cross_attention_dim", dim), **args)
        self.audio_ff = FeedForward(dim, dim_out=dim, bias=config.get("audio_ff_bias", True))
        self.cross_adaln = config.get("cross_attention_adaln", False)
        self.audio_scale_shift_table = nn.Parameter(
            torch.zeros(adaln_embedding_coefficient(self.cross_adaln), dim)
        )
        if self.cross_adaln:
            self.audio_prompt_scale_shift_table = nn.Parameter(torch.zeros(2, dim))

    def forward(
        self,
        x: Tensor,
        context: Tensor,
        pe: tuple[Tensor, Tensor],
        modulation: Tensor,
        prompt_modulation: Tensor | None,
    ) -> Tensor:
        params = (self.audio_scale_shift_table + modulation).unbind(dim=2)
        shift, scale, gate, ff_shift, ff_scale, ff_gate = params[:6]
        y = rms_norm(x, eps=self.eps) * (1 + scale) + shift
        x = x + self.audio_attn1(y, pe=pe) * gate

        query = rms_norm(x, eps=self.eps)
        if self.cross_adaln:
            q_shift, q_scale, q_gate = params[6:]
            kv = self.audio_prompt_scale_shift_table[None, None]
            if prompt_modulation is not None:
                kv = kv + prompt_modulation
            kv_shift, kv_scale = kv.unbind(dim=2)
            query = query * (1 + q_scale) + q_shift
            context = context * (1 + kv_scale) + kv_shift
            x = x + self.audio_attn2(query, context=context) * q_gate
        else:
            x = x + self.audio_attn2(query, context=context)

        y = rms_norm(x, eps=self.eps) * (1 + ff_scale) + ff_shift
        return x + self.audio_ff(y) * ff_gate


class AudioTransformer(nn.Module):
    """Predict a velocity for every audio token at a single noise level."""

    def __init__(self, config: dict):
        super().__init__()
        self.heads = config.get("audio_num_attention_heads", 32)
        self.dim = self.heads * config.get("audio_attention_head_dim", 64)
        self.theta = config.get("positional_embedding_theta", 10000.0)
        self.max_pos = config.get("audio_positional_embedding_max_pos", [20])
        self.time_scale = config.get("timestep_scale_multiplier", 1000)
        self.rope_type = RopeType(config.get("rope_type", "split"))
        self.double_precision_rope = config.get("frequencies_precision") == "float64"
        cross_adaln = config.get("cross_attention_adaln", False)
        self.audio_patchify_proj = nn.Linear(config.get("audio_in_channels", 128), self.dim)
        self.audio_adaln_single = AdaLayerNormSingle(self.dim, adaln_embedding_coefficient(cross_adaln))
        self.audio_prompt_adaln_single = None
        if cross_adaln and config.get("use_prompt_adaln_single", True):
            self.audio_prompt_adaln_single = AdaLayerNormSingle(self.dim, 2)
        self.transformer_blocks = nn.ModuleList(
            AudioBlock(config) for _ in range(config.get("num_layers", 48))
        )
        self.audio_scale_shift_table = nn.Parameter(torch.zeros(2, self.dim))
        self.audio_norm_out = nn.LayerNorm(
            self.dim, elementwise_affine=False, eps=config.get("norm_eps", 1e-6)
        )
        self.audio_proj_out = nn.Linear(self.dim, config.get("audio_out_channels", 128))

    def forward(self, latent: Tensor, sigma: Tensor, positions: Tensor, context: Tensor) -> Tensor:
        """Map (batch, frames, latent width) to a velocity of the same shape."""
        x = self.audio_patchify_proj(latent)
        batch, frames, dim = x.shape
        pe = precompute_freqs_cis(
            positions,
            dim=dim,
            out_dtype=x.dtype,
            theta=self.theta,
            max_pos=self.max_pos,
            use_middle_indices_grid=True,
            num_attention_heads=self.heads,
            rope_type=self.rope_type,
            freq_grid_generator=generate_freq_grid_np
            if self.double_precision_rope
            else generate_freq_grid_pytorch,
        )
        time = sigma.reshape(-1).expand(batch) * self.time_scale
        token_time = time[:, None].expand(batch, frames).reshape(-1)
        modulation, embedding = self.audio_adaln_single(token_time, hidden_dtype=x.dtype)
        modulation = modulation.view(batch, frames, -1, dim)
        prompt_modulation = None
        if self.audio_prompt_adaln_single is not None:
            prompt_modulation, _ = self.audio_prompt_adaln_single(time, hidden_dtype=x.dtype)
            prompt_modulation = prompt_modulation.view(batch, 1, 2, dim)

        for block in self.transformer_blocks:
            x = block(x, context, pe, modulation, prompt_modulation)

        shift, scale = (self.audio_scale_shift_table + embedding.view(batch, frames, 1, dim)).unbind(dim=2)
        return self.audio_proj_out(self.audio_norm_out(x) * (1 + scale) + shift)
