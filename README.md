# jepa-worldzero

**An action-conditioned JEPA world model for automated game QA.** It watches gameplay, predicts
what should happen next *in latent space*, and flags the moments where reality disagrees:
soft-locks, freezes, clipping, teleports, missing textures and frame-pacing stutter. No test
scripts needed.

> Status: first research version. Everything runs end to end on CPU with a small trainable
> encoder on a built-in simulator. The V-JEPA 2 GPU path is written but **not yet run**.
> See [Current results](#current-results) and [Limitations](#limitations).

## Why this design

* **JEPA, not pixels.** Predicting every pixel wastes capacity on unpredictable detail (particles,
  lighting). Predicting the next *representation* focuses on what matters: objects, motion, state.
* **Action-conditioned.** The model sees the player's inputs: `(z_{t-1}, z_t, a_t) -> ẑ_{t+1}`.
  So it can tell that "jump was pressed but nothing happened" is wrong.
* **Two kinds of evidence.** Prediction error alone **misses** freezes and soft-locks, because a
  frozen screen is the *easiest* thing to predict. So the scorer combines:

| Signal | Definition | Catches |
|---|---|---|
| **Surprise** | per-patch prediction error, standardised per screen location on clean footage, top-2 patches | teleports, clipping, broken visuals |
| **Stagnation** | long runs where no patch latent changes | freezes, hangs |
| **Unresponsive** | outcome matches the model's "no input" prediction better than its "with input" prediction, although a key was pressed | input-ignored soft-locks |

* **Spatial latents.** Like V-JEPA's patch tokens, the model keeps a feature grid instead of one
  vector per frame, so a 4×6-pixel character is not averaged away.
* **False alarms are the enemy.** Thresholds are calibrated per game on clean footage, and frames
  around scene cuts (level loads, camera cuts) are suppressed.
* **Two-stage training.** Stage 1 trains encoder + predictor JEPA-style (EMA target encoder,
  VICReg anti-collapse). Stage 2 freezes the encoder and fine-tunes the predictor on cached latents,
  which is also exactly the V-JEPA 2 recipe.

## Architecture

```mermaid
flowchart LR
    V[Gameplay frames] --> E[Encoder<br/>tiny CNN or frozen V-JEPA 2]
    I[Player inputs<br/>optional] --> P
    E -->|z_t-1, z_t| P[Action-conditioned<br/>latent predictor]
    P -->|ẑ_t+1| S[Scorer<br/>surprise · stagnation · unresponsive]
    E -->|z_t+1| S
    C[Per-game calibration<br/>+ scene-cut suppression] --> S
    S --> J[JSON timeline<br/>of bug events]
```

```
jepa_worldzero/
  sim/        2D platformer: RGB frames + logged inputs, lighting drift, random particles, level cuts
  data/       episode recorder (frames + actions + labels), .npz storage, ffmpeg video I/O
  bugs/       6 synthetic bug types with ground-truth frame intervals
  encoders/   TinyEncoder (CPU, trained JEPA-style) · VJEPA2Encoder (frozen, Hugging Face)
              both output an 8×8 grid of patch features per 2-frame tubelet
  models/     action-conditioned predictors on patch grids (conv, spatial Transformer)
  scoring/    signals, per-game calibration, scene-cut suppression, event merging
  eval/       per-bug-type recall, precision, false alarms/min, plots, markdown report
  pipeline.py simulate -> train -> calibrate -> evaluate -> report
  cli.py      `jwz run | simulate | score`
notebooks/colab_train_vjepa2.ipynb   GPU run with V-JEPA 2
docs/HANDOVER.md                     project brief and decisions
```

## Quick start (CPU)

```bash
pip install -e ".[dev]"          # needs ffmpeg on PATH for video I/O
pytest                           # ~1 min
jwz run --config configs/tiny.yaml   # ~20 min on 4 CPU cores: trains, evaluates, writes runs/tiny/REPORT.md
jwz score some_gameplay.mp4 --checkpoint runs/tiny/checkpoint.pt
```

`jwz score` prints a timeline like:

```json
{"video": "gameplay.mp4", "fps": 15.0, "events": [
  {"start_s": 4.4, "end_s": 6.53, "signals": ["stagnation"], "confidence": 0.71,
   "suspected": "freeze/soft-lock (screen stopped changing)"}
]}
```

Add `--fail-on-bugs` to get exit code 1 when anything is found (for CI).

Other commands:

```bash
jwz simulate --out runs/sim -n 4 --bugs 2 --mp4   # record episodes with injected bugs
```

## GPU: frozen V-JEPA 2

Open `notebooks/colab_train_vjepa2.ipynb` in Colab with a GPU runtime, or:

```bash
pip install -e ".[vjepa2]"
jwz run --config configs/gpu_vjepa2.yaml
```

## Current results

CPU run of `configs/tiny.yaml` (21 min on 4 CPU cores): 160 clean training episodes, 60 test
episodes with 2 injected bugs each (120 bugs), 20 clean test episodes for the false-alarm rate.
Thresholds are calibrated on separate clean footage, never on test data. Full report:
[`reports/cpu-tiny/REPORT.md`](reports/cpu-tiny/REPORT.md).

| Detector | freeze | softlock | teleport | clipping | missing_texture | stutter | **All** | Precision | False alarms/min |
|---|---|---|---|---|---|---|---|---|---|
| Pixel-difference baseline (no learning) | 100% | 5% | 10% | 100% | 100% | 25% | **57%** | 88% | 0.45 |
| Surprise only | 15% | 0% | 50% | 55% | 100% | 15% | **39%** | 93% | 0.30 |
| Stagnation only | 100% | 0% | 0% | 0% | 0% | 0% | **17%** | 95% | 0.00 |
| Surprise + stagnation | 100% | 0% | 50% | 55% | 100% | 15% | **53%** | 93% | 0.30 |
| Full model (with input log) | 100% | 5% | 50% | 55% | 100% | 15% | **54%** | 79% | 1.65 |
| Full model, raw video (no input log) | 100% | 0% | 50% | 55% | 100% | 15% | **53%** | 93% | 0.30 |

**What this shows, honestly:**

* **Works:** freezes (100%) and missing textures (100%) at 0.3 false alarms per minute, with 93% precision.
  The learned model catches **teleports far better than pixel differencing (50% vs 10%)**.
  Stagnation and scene-cut suppression clearly earn their place.
* **Not yet:** soft-locks (~0–5%), stutter (15%) and clipping (55%, where the naive pixel baseline gets 100%).
  Overall the tiny model (53%) is **not yet better than the pixel baseline (57%)** on this simple simulator.
* **Why:** the tiny CPU encoder only beats "assume nothing changes" by ~2% in prediction error
  (0.0057 vs 0.0058), so it has learned little of the player's dynamics.
  Soft-locks need exactly that: knowing that a pressed key *should* have moved the player.
* **Next:** run the frozen V-JEPA 2 encoder on GPU (notebook), then a longer/larger tiny run and
  multi-step prediction to force real dynamics learning.

![timeline](reports/cpu-tiny/timeline_1.png)


## Limitations

* **Simulated data only so far.** The platformer is deliberately simple (64×64, one screen per
  level). Real games are far more varied; expect lower accuracy and more false alarms until the
  model is trained and calibrated on real footage.
* **Synthetic bugs are not real bugs.** Next step: evaluate on real glitch clips (e.g. the public
  GamePhysics dataset) and on recordings from real projects.
* **V-JEPA 2 path untested.** Code follows the documented Hugging Face API, but it has not been run
  on a GPU yet.
* **Per-game calibration is required.** Thresholds come from clean footage of the same game.
* **Raw videos lose the "unresponsive" signal.** Without an input log, only surprise and stagnation
  are available.

## Roadmap

1. **Wedge:** a QA tool studios actually use. Next: real-glitch evaluation, a FastAPI server, a
   pip release and a GitHub Action for CI.
2. **Data moat:** opt-in recordings of gameplay *with matching inputs* across many games.
3. **World model:** action-conditioned models of game physics and UI trained on that data.
4. **Strategic asset:** the largest action-labelled interactive dataset and the models built on it.

## License

Not chosen yet. Add a LICENSE file before publishing.
