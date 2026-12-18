"""Turn one complete prompt into the context used by every sampling step."""

import torch
from torch import Tensor, nn

from ._core.features import (
    _apply_right_pad_order,
    _compute_right_pad_order,
    _rescale_norm,
    convert_to_additive_mask,
    norm_and_concat_per_token_rms,
)


class AudioConditioner(nn.Module):
    """Encode the prompt and, for classifier-free guidance, the empty string."""

    def __init__(
        self,
        encoder: nn.Module,
        tokenizer,
        projection: nn.Linear,
        connector: nn.Module,
        min_tokens: int,
        max_tokens: int,
    ):
        super().__init__()
        self.encoder = encoder
        self.tokenizer = tokenizer
        self.projection = projection
        self.connector = connector
        self.min_tokens = min_tokens
        self.max_tokens = max_tokens

    def _tokens(self, prompt: str) -> list[int]:
        tokens = self.tokenizer(prompt.strip(), padding=False, truncation=False)["input_ids"]
        bos = self.tokenizer.bos_token_id
        if not tokens or tokens[0] != bos:
            tokens = [bos, *tokens]
        return tokens

    def _encode(self, tokens: list[int], length: int) -> Tensor:
        device = self.projection.weight.device
        padding = length - len(tokens)
        ids = torch.tensor([[self.tokenizer.pad_token_id] * padding + tokens], device=device)
        mask = torch.tensor([[0] * padding + [1] * len(tokens)], device=device)
        outputs = self.encoder(input_ids=ids, attention_mask=mask, output_hidden_states=True, use_cache=False)
        hidden = torch.stack(outputs.hidden_states, dim=-1)
        normalized = norm_and_concat_per_token_rms(hidden, mask).to(hidden.dtype)
        features = self.projection(_rescale_norm(normalized, self.projection.out_features, hidden.shape[2]))

        # Gemma uses left padding. The connector expects valid tokens first.
        order, connector_mask = _compute_right_pad_order(convert_to_additive_mask(mask, features.dtype))
        context, _ = self.connector(_apply_right_pad_order(features, order), connector_mask)
        if not torch.isfinite(context).all():
            raise ValueError("Text conditioning produced nonfinite values")
        return context

    def forward(self, prompt: str, *, guidance: bool) -> tuple[Tensor, Tensor | None]:
        positive = self._tokens(prompt)
        empty = self._tokens("") if guidance else []
        length = max(self.min_tokens, ((max(len(positive), len(empty)) + 127) // 128) * 128)
        if length > self.max_tokens:
            raise ValueError(f"Prompt exceeds the {self.max_tokens}-token limit")
        return self._encode(positive, length), self._encode(empty, length) if guidance else None
