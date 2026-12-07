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
from .models.predictor import build_predictor
from .sim.platformer import NOOP, UNKNOWN


def _vicreg(z: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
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
                last_action: int | None = None, device: str = "cpu") -> np.ndarray:
    """Predict z_i from (z_{i-K..i-1}, a_{i-K..i-1}) for every i >= K. Returns [N-K, D]."""
    N = len(Z)
    idx = np.arange(K, N)[:, None] + np.arange(-K, 0)[None]
    z = torch.as_tensor(Z[idx], device=device)
    a = torch.as_tensor(A[idx], device=device).long()
    if last_action is not None:
        a[:, -1] = last_action
    return pred(z, a).cpu().numpy()


def cosine_error(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a = a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-8)
    b = b / (np.linalg.norm(b, axis=-1, keepdims=True) + 1e-8)
    return 1.0 - (a * b).sum(-1)


def evaluate_prediction(encoder, pred, episodes: list[dict], K: int, device: str = "cpu") -> dict:
    """Mean cosine error of the predictor vs a copy-last-latent baseline."""
    pred.eval()
    errs, base = [], []
    for ep in episodes:
        Z, fidx = encoder.encode_episode(ep["frames"])
        A = ep["actions"][fidx]
        zh = predict_all(pred, Z, A, K, device=device)
        errs.append(cosine_error(zh, Z[K:]))
        base.append(cosine_error(Z[K - 1:-1], Z[K:]))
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
        z_ctx = online(pairs[:, :K].flatten(0, 1)).view(B, K, D)
        with torch.no_grad():
            z_tgt = target(pairs[:, K])
        a = actions[e[:, None], t[:, None] + torch.arange(-K + 1, 1)]
        a = _drop_actions(a, cfg.action_dropout, gen).to(dev)
        z_hat = pred(z_ctx, a)

        l_pred = (1 - F.cosine_similarity(z_hat, z_tgt, dim=-1)).mean()
        l_var, l_cov = _vicreg(z_ctx.flatten(0, 1))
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
                           log: Callable[[str], None] = print) -> tuple[torch.nn.Module, list[dict]]:
    """Train only the predictor on cached (Z, A) sequences from a frozen encoder."""
    torch.manual_seed(cfg.seed)
    gen = torch.Generator().manual_seed(cfg.seed)
    dev, K = cfg.device, cfg.context
    D = latents[0][0].shape[1]
    pred = build_predictor(cfg.predictor, D, K, cfg.hidden).to(dev)
    opt = torch.optim.AdamW(pred.parameters(), lr=cfg.lr, weight_decay=cfg.weight_decay)
    Zs = [torch.as_tensor(z) for z, _ in latents]
    As = [torch.as_tensor(a).long() for _, a in latents]
    history = []
    for step in range(1, cfg.steps + 1):
        z_b, a_b, y_b = [], [], []
        for _ in range(cfg.batch_size):
            i = int(torch.randint(0, len(Zs), (1,), generator=gen))
            t = int(torch.randint(K, len(Zs[i]), (1,), generator=gen))
            z_b.append(Zs[i][t - K:t]); a_b.append(As[i][t - K:t]); y_b.append(Zs[i][t])
        z, a, y = torch.stack(z_b).to(dev), torch.stack(a_b), torch.stack(y_b).to(dev)
        a = _drop_actions(a, cfg.action_dropout, gen).to(dev)
        loss = (1 - F.cosine_similarity(pred(z, a), y, dim=-1)).mean()
        opt.zero_grad(set_to_none=True); loss.backward(); opt.step()
        if step % cfg.log_every == 0 or step == cfg.steps:
            history.append({"step": step, "pred": loss.item()})
            log(f"step {step:5d} pred {loss.item():.4f}")
    pred.eval()
    return pred, history


__all__ = ["train_tiny_jepa", "train_predictor_frozen", "predict_all", "cosine_error", "evaluate_prediction", "NOOP"]
