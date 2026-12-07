from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Dict, Optional, Sequence

import torch
import torch.nn.functional as F
from torch import nn


@dataclass
class LatentActionModelConfig:
    image_size: int = 128
    patch_size: int = 16
    in_channels: int = 3
    embed_dim: int = 512
    encoder_depth: int = 6
    decoder_depth: int = 4
    num_heads: int = 8
    codebook_size: int = 1024
    num_action_tokens: int = 8
    commitment_cost: float = 0.25
    use_optical_flow: bool = True
    flow_channels: int = 2
    prompt_vocab_size: int = 32768
    prompt_embed_dim: int = 384
    prompt_max_tokens: int = 32
    flow_dropout: float = 0.5
    gate_temperature: float = 1.0
    dropout: float = 0.1


class VectorQuantizer(nn.Module):
    def __init__(self, codebook_size: int, embed_dim: int, commitment_cost: float):
        super().__init__()
        self.codebook_size = codebook_size
        self.embed_dim = embed_dim
        self.commitment_cost = commitment_cost
        self.embedding = nn.Embedding(codebook_size, embed_dim)
        self.embedding.weight.data.uniform_(-1.0 / codebook_size, 1.0 / codebook_size)

    def forward(self, z: torch.Tensor) -> Dict[str, torch.Tensor]:
        flat_z = z.reshape(-1, self.embed_dim)
        distances = (
            flat_z.pow(2).sum(dim=1, keepdim=True)
            - 2 * flat_z @ self.embedding.weight.t()
            + self.embedding.weight.pow(2).sum(dim=1)
        )
        indices = torch.argmin(distances, dim=1)
        z_q = self.embedding(indices).view_as(z)

        codebook_loss = F.mse_loss(z_q, z.detach())
        commitment_loss = F.mse_loss(z_q.detach(), z)
        loss = codebook_loss + self.commitment_cost * commitment_loss
        z_q_st = z + (z_q - z).detach()

        return {
            "z_q": z_q_st,
            "indices": indices.view(*z.shape[:-1]),
            "vq_loss": loss,
            "codebook_loss": codebook_loss.detach(),
            "commitment_loss": commitment_loss.detach(),
        }


class TransformerBlock(nn.Module):
    def __init__(self, dim: int, num_heads: int, dropout: float):
        super().__init__()
        self.norm1 = nn.LayerNorm(dim)
        self.attn = nn.MultiheadAttention(dim, num_heads, dropout=dropout, batch_first=True)
        self.norm2 = nn.LayerNorm(dim)
        self.mlp = nn.Sequential(
            nn.Linear(dim, dim * 4),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(dim * 4, dim),
            nn.Dropout(dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h, _ = self.attn(self.norm1(x), self.norm1(x), self.norm1(x), need_weights=False)
        x = x + h
        return x + self.mlp(self.norm2(x))


class LatentActionModel(nn.Module):
    """VQ latent action tokenizer used as PhysCode stage-1.

    The model encodes frame-to-frame dynamics from video, optional optical flow,
    and optional action-language embeddings into a small set of discrete action
    tokens. A lightweight decoder reconstructs the next frame so the codes are
    trained without environment labels.
    """

    def __init__(self, config: LatentActionModelConfig):
        super().__init__()
        self.config = config
        visual_patch_dim = config.in_channels * 2 * config.patch_size * config.patch_size
        frame_patch_dim = config.in_channels * config.patch_size * config.patch_size
        num_patches = (config.image_size // config.patch_size) ** 2
        self.num_patches = num_patches

        self.visual_embed = nn.Linear(visual_patch_dim, config.embed_dim)
        self.frame_embed = nn.Linear(frame_patch_dim, config.embed_dim)
        flow_dim = config.flow_channels * config.patch_size * config.patch_size
        self.flow_embed = nn.Linear(flow_dim, config.embed_dim) if config.use_optical_flow else None
        self.prompt_embedding = nn.Embedding(config.prompt_vocab_size, config.prompt_embed_dim, padding_idx=0)
        self.prompt_proj = nn.Linear(config.prompt_embed_dim, config.embed_dim)

        self.visual_pos_embed = nn.Parameter(torch.zeros(1, num_patches, config.embed_dim))
        self.flow_pos_embed = nn.Parameter(torch.zeros(1, num_patches, config.embed_dim))
        self.action_queries = nn.Parameter(torch.randn(1, config.num_action_tokens, config.embed_dim) * 0.02)
        self.visual_encoder = nn.ModuleList(
            [TransformerBlock(config.embed_dim, config.num_heads, config.dropout) for _ in range(config.encoder_depth)]
        )
        self.flow_encoder = nn.ModuleList(
            [TransformerBlock(config.embed_dim, config.num_heads, config.dropout) for _ in range(config.encoder_depth)]
        )
        self.fusion_gate = nn.Sequential(
            nn.LayerNorm(config.embed_dim * 3),
            nn.Linear(config.embed_dim * 3, config.embed_dim),
            nn.GELU(),
            nn.Linear(config.embed_dim, 1),
        )
        self.query_norm = nn.LayerNorm(config.embed_dim)
        self.query_attn = nn.MultiheadAttention(config.embed_dim, config.num_heads, batch_first=True)
        self.quantizer = VectorQuantizer(config.codebook_size, config.embed_dim, config.commitment_cost)

        self.decoder_pos = nn.Parameter(torch.zeros(1, num_patches, config.embed_dim))
        self.decoder = nn.ModuleList(
            [TransformerBlock(config.embed_dim, config.num_heads, config.dropout) for _ in range(config.decoder_depth)]
        )
        self.action_to_patch = nn.MultiheadAttention(config.embed_dim, config.num_heads, batch_first=True)
        self.reconstruct = nn.Linear(config.embed_dim, frame_patch_dim)

        nn.init.trunc_normal_(self.visual_pos_embed, std=0.02)
        nn.init.trunc_normal_(self.flow_pos_embed, std=0.02)
        nn.init.trunc_normal_(self.decoder_pos, std=0.02)

    def _patchify(self, frames: torch.Tensor) -> torch.Tensor:
        b, c, h, w = frames.shape
        p = self.config.patch_size
        if h != self.config.image_size or w != self.config.image_size:
            frames = F.interpolate(frames, size=(self.config.image_size, self.config.image_size), mode="bilinear")
        patches = frames.unfold(2, p, p).unfold(3, p, p)
        patches = patches.permute(0, 2, 3, 1, 4, 5).reshape(b, -1, c * p * p)
        return patches

    def _unpatchify(self, patches: torch.Tensor) -> torch.Tensor:
        b = patches.size(0)
        p = self.config.patch_size
        h = w = self.config.image_size // p
        c = self.config.in_channels
        frames = patches.reshape(b, h, w, c, p, p).permute(0, 3, 1, 4, 2, 5)
        return frames.reshape(b, c, self.config.image_size, self.config.image_size)

    def tokenize_prompts(self, prompts: Sequence[str], device: torch.device) -> torch.Tensor:
        rows = []
        max_len = self.config.prompt_max_tokens
        vocab = self.config.prompt_vocab_size
        for prompt in prompts:
            tokens = str(prompt or "").lower().replace(",", " ").replace(";", " ").split()
            ids = []
            for token in tokens[:max_len]:
                digest = hashlib.blake2b(token.encode("utf-8"), digest_size=4).digest()
                ids.append(int.from_bytes(digest, "little") % (vocab - 1) + 1)
            ids.extend([0] * (max_len - len(ids)))
            rows.append(ids)
        return torch.tensor(rows, dtype=torch.long, device=device)

    def encode_prompt(
        self,
        prompts: Optional[Sequence[str]] = None,
        prompt_tokens: Optional[torch.Tensor] = None,
    ) -> Optional[torch.Tensor]:
        if prompt_tokens is None:
            if prompts is None:
                return None
            prompt_tokens = self.tokenize_prompts(prompts, next(self.parameters()).device)
        prompt_tokens = prompt_tokens.to(next(self.parameters()).device)
        embedded = self.prompt_embedding(prompt_tokens)
        mask = (prompt_tokens != 0).unsqueeze(-1)
        denom = mask.sum(dim=1).clamp_min(1)
        pooled = (embedded * mask).sum(dim=1) / denom
        return self.prompt_proj(pooled)

    def _encode_visual_tokens(self, frames_t: torch.Tensor, frames_tp1: torch.Tensor) -> torch.Tensor:
        visual = self.visual_embed(self._patchify(torch.cat([frames_t, frames_tp1], dim=1)))
        visual = visual + self.visual_pos_embed
        for block in self.visual_encoder:
            visual = block(visual)
        return visual

    def _encode_flow_tokens(
        self,
        optical_flow: Optional[torch.Tensor],
        batch_size: int,
        device: torch.device,
        flow_available: Optional[torch.Tensor] = None,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        if self.flow_embed is None or optical_flow is None or optical_flow.numel() == 0:
            flow = torch.zeros(batch_size, self.num_patches, self.config.embed_dim, device=device)
            available = torch.zeros(batch_size, 1, 1, device=device)
            return flow, available
        flow = self.flow_embed(self._patchify(optical_flow)) + self.flow_pos_embed
        for block in self.flow_encoder:
            flow = block(flow)
        if flow_available is None:
            available = torch.ones(batch_size, 1, 1, device=device)
        else:
            available = flow_available.to(device=device, dtype=flow.dtype).view(batch_size, 1, 1)
        return flow, available

    def encode(
        self,
        frames_t: torch.Tensor,
        frames_tp1: torch.Tensor,
        optical_flow: Optional[torch.Tensor] = None,
        prompts: Optional[Sequence[str]] = None,
        prompt_tokens: Optional[torch.Tensor] = None,
        flow_available: Optional[torch.Tensor] = None,
        use_flow: Optional[bool] = None,
    ) -> Dict[str, torch.Tensor]:
        if use_flow is False:
            optical_flow = None
            flow_available = None

        visual = self._encode_visual_tokens(frames_t, frames_tp1)
        flow, flow_available = self._encode_flow_tokens(
            optical_flow,
            visual.size(0),
            visual.device,
            flow_available=flow_available,
        )
        prompt = self.encode_prompt(prompts=prompts, prompt_tokens=prompt_tokens)
        if prompt is None:
            prompt = torch.zeros(visual.size(0), self.config.embed_dim, device=visual.device)

        queries = self.action_queries.expand(visual.size(0), -1, -1)
        visual_actions, _ = self.query_attn(self.query_norm(queries), visual, visual, need_weights=False)
        flow_actions, _ = self.query_attn(self.query_norm(queries), flow, flow, need_weights=False)
        prompt_actions = prompt.unsqueeze(1).expand_as(visual_actions)

        gate_input = torch.cat([visual_actions, flow_actions, prompt_actions], dim=-1)
        gate_logits = self.fusion_gate(gate_input) / max(self.config.gate_temperature, 1e-6)
        gate = torch.sigmoid(gate_logits) * flow_available

        if self.training and self.config.flow_dropout > 0 and flow_available.any():
            keep = torch.empty(visual.size(0), 1, 1, device=visual.device).bernoulli_(1.0 - self.config.flow_dropout)
            gate = gate * keep

        actions = visual_actions + prompt_actions + gate * flow_actions
        actions = self.query_norm(actions)
        quantized = self.quantizer(actions)
        quantized["flow_gate"] = gate.detach()
        quantized["flow_available"] = flow_available.detach()
        quantized["prompt_embedding"] = prompt.detach()
        return quantized

    def decode(self, frames_t: torch.Tensor, z_q: torch.Tensor) -> torch.Tensor:
        patches = self.frame_embed(self._patchify(frames_t)) + self.decoder_pos
        action_context, _ = self.action_to_patch(patches, z_q, z_q, need_weights=False)
        x = patches + action_context
        for block in self.decoder:
            x = block(x)
        return torch.sigmoid(self._unpatchify(self.reconstruct(x)))

    def forward(
        self,
        frames_t: torch.Tensor,
        frames_tp1: torch.Tensor,
        optical_flow: Optional[torch.Tensor] = None,
        prompts: Optional[Sequence[str]] = None,
        prompt_tokens: Optional[torch.Tensor] = None,
        flow_available: Optional[torch.Tensor] = None,
        use_flow: Optional[bool] = None,
    ) -> Dict[str, torch.Tensor]:
        encoded = self.encode(
            frames_t,
            frames_tp1,
            optical_flow=optical_flow,
            prompts=prompts,
            prompt_tokens=prompt_tokens,
            flow_available=flow_available,
            use_flow=use_flow,
        )
        pred_tp1 = self.decode(frames_t, encoded["z_q"])
        recon_loss = F.mse_loss(pred_tp1, frames_tp1)
        loss = recon_loss + encoded["vq_loss"]
        return {
            **encoded,
            "pred_tp1": pred_tp1,
            "recon_loss": recon_loss,
            "loss": loss,
        }
