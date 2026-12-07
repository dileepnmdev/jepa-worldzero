"""Training loops.

* :func:`train_tiny_jepa` - joint JEPA training of the small encoder and the
  action-conditioned predictor (BYOL/I-JEPA style: EMA target encoder,
  stop-gradient targets, plus VICReg variance/covariance terms against collapse).
* :func:`train_predictor_frozen` - predictor-only training on cached latents of
  a frozen encoder (the V-JEPA 2 path).
"""
from __future__ import annotations

import copy
import time
from typing import Callable

import numpy as np
import torch
import torch.nn.functional as F

from .config import Config
from .encoders.tiny import TinyEncoder, TinyEncoderNet
from .latent import map_error, norm_channels_t
from .models.predictor import build_predictor
from .sim.platformer import NOOP, UNKNOWN


def _vicreg(z: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """z: [B, K, D, h, w] -> treat every patch vector as a sample."""
    z = z.transpose(2, -1).reshape(-1, z.shape[2])
    std = torch.sqrt(z.var(0) + 1e-4)
    var = F.relu(1.0 - std).mean()
    zc = z - z.mean(0)
    cov = (zc.T @ zc) / (len(z) - 1)
    off = cov - torch.diag(torch.diag(cov))
    return var, off.pow(2).sum() / z.shape[1]


def _drop_actions(a: torch.Tensor, p: float, gen: torch.Generator) -> torch.Tensor:
    if p <= 0:
        return a
    mask = torch.rand(a.shape, generator=gen) < p
    return torch.where(mask, torch.full_like(a, UNKNOWN), a)


@torch.no_grad()
def predict_all(pred: torch.nn.Module, Z: np.ndarray, A: np.ndarray, K: int,
                last_action: int | None = None, device: str = "cpu", batch: int = 256) -> np.ndarray:
    """Predict z_i from (z_{i-K..i-1}, a_{i-K..i-1}) for every i >= K. Returns [N-K, D, h, w]."""
    N = len(Z)
    idx = np.arange(K, N)[:, None] + np.arange(-K, 0)[None]
    out = []
    for i in range(0, len(idx), batch):
        j = idx[i:i + batch]
        z = torch.as_tensor(Z[j], device=device)
        a = torch.as_tensor(A[j], device=device).long()
        if last_action is not None:
            a[:, -1] = last_action
        out.append(pred(z, a).cpu().numpy())
    return np.concatenate(out) if out else np.zeros((0,) + Z.shape[1:], np.float32)


def evaluate_prediction(encoder, pred, episodes: list[dict], K: int, device: str = "cpu") -> dict:
    """Mean per-patch prediction error of the world model vs a copy-last-latent baseline."""
    pred.eval()
    errs, base = [], []
    for ep in episodes:
        Z, fidx = encoder.encode_episode(ep["frames"])
        A = ep["actions"][fidx]
        zh = predict_all(pred, Z, A, K, device=device)
        errs.append(map_error(zh, Z[K:]).ravel())
        base.append(map_error(Z[K - 1:-1], Z[K:]).ravel())
    return {"pred_err": float(np.mean(np.concatenate(errs))), "copy_last_err": float(np.mean(np.concatenate(base)))}


def train_tiny_jepa(cfg: Config, train_eps: list[dict], val_eps: list[dict],
                    log: Callable[[str], None] = print) -> tuple[TinyEncoder, torch.nn.Module, list[dict]]:
    torch.manual_seed(cfg.seed)
    gen = torch.Generator().manual_seed(cfg.seed)
    dev, K, D = cfg.device, cfg.context, cfg.latent_dim
    frames = torch.stack([torch.from_numpy(e["frames"]) for e in train_eps])  # [E, T, H, W, 3] uint8
    actions = torch.stack([torch.from_numpy(e["actions"]) for e in train_eps])
    E, T = frames.shape[:2]

    online = TinyEncoderNet(D).to(dev)
    target = copy.deepcopy(online).requires_grad_(False)
    pred = build_predictor(cfg.predictor, D, K, cfg.hidden).to(dev)
    params = list(online.parameters()) + list(pred.parameters())
    opt = torch.optim.AdamW(params, lr=cfg.lr, weight_decay=cfg.weight_decay)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, cfg.lr, total_steps=cfg.steps, pct_start=0.05)

    history, t0 = [], time.time()
    offs = torch.arange(-K, 2)  # frames t-K .. t+1
    for step in range(1, cfg.steps + 1):
        online.train(); pred.train()
        e = torch.randint(0, E, (cfg.batch_size,), generator=gen)
        t = torch.randint(K, T - 1, (cfg.batch_size,), generator=gen)
        clip = frames[e[:, None], t[:, None] + offs]  # [B, K+2, H, W, 3]
        x = clip.permute(0, 1, 4, 2, 3).float().div_(255).to(dev)
        pairs = torch.cat([x[:, :-1], x[:, 1:]], 2)  # [B, K+1, 6, H, W]: z_{t-K+1} .. z_{t+1}
        B = pairs.shape[0]
        z_ctx = online(pairs[:, :K].flatten(0, 1))
        z_ctx = z_ctx.view(B, K, *z_ctx.shape[1:])
        with torch.no_grad():
            z_tgt = target(pairs[:, K])
        a = actions[e[:, None], t[:, None] + torch.arange(-K + 1, 1)]
        a = _drop_actions(a, cfg.action_dropout, gen).to(dev)
        z_hat = pred(z_ctx, a)

        l_pred = F.mse_loss(norm_channels_t(z_hat), norm_channels_t(z_tgt))
        l_var, l_cov = _vicreg(z_ctx)
        loss = l_pred + cfg.var_weight * l_var + cfg.cov_weight * l_cov
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(params, 1.0)
        opt.step(); sched.step()
        with torch.no_grad():
            for p_t, p_o in zip(target.parameters(), online.parameters()):
                p_t.mul_(cfg.ema).add_(p_o.detach(), alpha=1 - cfg.ema)

        if step % cfg.log_every == 0 or step == cfg.steps:
            rec = {"step": step, "loss": loss.item(), "pred": l_pred.item(), "var": l_var.item(),
                   "cov": l_cov.item(), "sec": round(time.time() - t0, 1)}
            rec.update(evaluate_prediction(TinyEncoder(target, dev), pred, val_eps[:8], K, dev))
            history.append(rec)
            log(f"step {step:5d} loss {rec['loss']:.4f} pred {rec['pred']:.4f} var {rec['var']:.3f} "
                f"| val pred_err {rec['pred_err']:.4f} vs copy-last {rec['copy_last_err']:.4f} ({rec['sec']}s)")
    pred.eval()
    return TinyEncoder(target, dev), pred, history


def train_predictor_frozen(cfg: Config, latents: list[tuple[np.ndarray, np.ndarray]],
                           log: Callable[[str], None] = print, init: torch.nn.Module | None = None,
                           steps: int | None = None) -> tuple[torch.nn.Module, list[dict]]:
    """Train (or fine-tune ``init``) the predictor on cached (Z, A) sequences of a frozen encoder."""
    torch.manual_seed(cfg.seed)
    gen = torch.Generator().manual_seed(cfg.seed + 1)
    dev, K = cfg.device, cfg.context
    steps = steps or cfg.steps
    D = latents[0][0].shape[1]  # latents: [N, D, h, w]
    pred = init if init is not None else build_predictor(cfg.predictor, D, K, cfg.hidden)
    pred = pred.to(dev).train()
    opt = torch.optim.AdamW(pred.parameters(), lr=cfg.lr, weight_decay=cfg.weight_decay)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, cfg.lr, total_steps=steps, pct_start=0.05)
    lengths = torch.tensor([len(z) for z, _ in latents])
    Zs = [torch.as_tensor(z) for z, _ in latents]
    As = [torch.as_tensor(a).long() for _, a in latents]
    offs = torch.arange(-K, 0)
    history = []
    for step in range(1, steps + 1):
        ei = torch.randint(0, len(Zs), (cfg.batch_size,), generator=gen)
        ti = (torch.rand(cfg.batch_size, generator=gen) * (lengths[ei] - K)).long() + K
        z = torch.stack([Zs[e][t + offs] for e, t in zip(ei.tolist(), ti.tolist())]).to(dev)
        a = torch.stack([As[e][t + offs] for e, t in zip(ei.tolist(), ti.tolist())])
        y = torch.stack([Zs[e][t] for e, t in zip(ei.tolist(), ti.tolist())]).to(dev)
        a = _drop_actions(a, cfg.action_dropout, gen).to(dev)
        loss = F.mse_loss(norm_channels_t(pred(z, a)), norm_channels_t(y))
        opt.zero_grad(set_to_none=True); loss.backward(); opt.step(); sched.step()
        if step % cfg.log_every == 0 or step == steps:
            history.append({"step": step, "pred": loss.item()})
            log(f"      predictor step {step:5d} loss {loss.item():.4f}")
    pred.eval()
    return pred, history


__all__ = ["train_tiny_jepa", "train_predictor_frozen", "predict_all", "evaluate_prediction", "NOOP"]
