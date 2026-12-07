# Handover: jepa-worldzero

Paste this whole file as the first message of a new Claude Code session that has
the repository **dileepnmdev/jepa-worldzero** selected.

---

## 1. Who I am and what I want

I'm building **jepa-worldzero**: an action-conditioned JEPA-style world model.
Its first product is **automated game QA**, which watches gameplay recordings and flags bugs
(soft-locks, frame freezes, clipping, teleports, broken animations, missing textures)
without custom test scripts.

The long-term goal is a world model valuable enough for a big company to acquire. The strategy:
1. **Wedge:** a QA tool that studios actually use and that catches real bugs.
2. **Data moat:** recordings of gameplay with the matching player inputs, collected across many games.
   Web video lacks this, and it's exactly what world models need.
3. **World model:** action-conditioned models of game physics and UI trained on that data.
4. **Strategic asset:** the largest action-labelled interactive dataset, plus the models built on it.

The repository is currently empty apart from a README. Work directly in it, commit often and
push to a `claude/` branch. Don't open a pull request unless I ask.

## 2. Decisions already made (don't revisit them)

- **JEPA, not generative.** Predict the future in latent space, not pixels (LeCun's argument).
  The frozen encoder is Meta's open **V-JEPA 2** (ViT-L, from Hugging Face `transformers`).
- **Action-conditioned from day one.** The predictor takes `(z_{t-1}, z_t, a_t) -> ẑ_{t+1}`.
  Inputs are logged alongside frames everywhere.
- **Two-part anomaly scorer.** Prediction error alone misses soft-locks and freezes, because a
  frozen screen is easy to predict and lowers the error.
  - **Surprise:** `1 - cos(ẑ_{t+1}, z_{t+1})`, for clipping, teleports, broken animations and
    missing textures.
  - **Stagnation:** how long latent velocity `||z_{t+1} - z_t||` stays near zero, especially while
    inputs are being pressed. This catches soft-locks and freezes, plus an "input had no effect"
    signal from the action-conditioned model.
- **False-positive control matters more than recall.** Include shot-boundary and scene-cut
  suppression, per-video adaptive thresholds (e.g. a top-percentile cutoff or a robust z-score),
  and a per-game calibration step on clean footage.
- **Data licensing.** No YouTube scraping with yt-dlp: it goes against YouTube's terms and is
  copyrighted. Use a game simulator we write ourselves (unlimited labelled data), my own
  recordings, or CC-licensed footage. For evaluation on real bugs, plan to support the public
  GamePhysics dataset (r/GamePhysics glitch clips) as an optional loader.
- **Compute.** The session container has no GPU. Everything must run end to end on CPU with a
  tiny stand-in encoder. Full V-JEPA 2 training runs on Colab or rented GPU time. I'm not buying
  hardware yet: rent first, then decide.
- **Business order.** Prove accuracy first. Don't build Stripe billing, the Hugging Face Space or
  marketing yet.

## 3. First build: scope

A modular Python package (Python 3.10+, PyTorch) with this layout:

```
jepa_worldzero/
  sim/          # simple 2D game simulator (e.g. platformer: gravity, jumping, walls, platforms)
                # rendered to RGB frames, controlled by discrete actions; scripted + random agents
  data/         # recorder: writes episodes as frames + actions + metadata (npz or similar);
                # video loader for .mp4 (ffmpeg / PyAV), clip slicing, dataset classes
  bugs/         # synthetic bug injectors with ground-truth labels:
                # frame freeze, soft-lock (inputs ignored), teleport / state jump,
                # clipping through walls/floor, missing texture / colour blocks, stutter
                # some bugs injected inside the simulator (physics-level), some post-hoc on frames
  encoders/     # Encoder interface; TinyEncoder (small CNN, CPU-trainable, e.g. trained with a
                # JEPA / VICReg-style objective); VJEPA2Encoder (frozen, HF transformers,
                # tubelet-level embeddings pooled over patches)
  models/       # action-conditioned latent predictor (MLP + small Transformer options)
  scoring/      # surprise, stagnation, input-no-effect, scene-cut suppression,
                # adaptive thresholds, event merging into timestamped bug reports
  eval/         # precision / recall / F1 per bug type, false alarms per minute,
                # timestamp tolerance matching, report generation (markdown + plots)
  cli.py        # commands: simulate, train, score <video>, eval
notebooks/
  colab_train_vjepa2.ipynb   # full GPU run with the real V-JEPA 2 encoder
tests/          # pytest: fast CPU tests for each module and one tiny end-to-end run
configs/        # yaml configs (tiny CPU config, full GPU config)
```

Score output format (JSON timeline):
```json
{"video": "...", "fps": 30, "events": [
  {"start_s": 12.4, "end_s": 15.0, "type": "stagnation", "score": 0.91,
   "suspected": "soft-lock"}
]}
```

## 4. Acceptance criteria for this first build

1. `pip install -e .` works; `pytest` passes on CPU in a few minutes.
2. One command runs the whole pipeline on CPU: simulate episodes, train the tiny encoder and
   predictor, inject bugs into held-out episodes, score them, and write an evaluation report.
3. The report lists precision, recall and false alarms per minute **per bug type**, plus a
   comparison of surprise-only vs surprise + stagnation (to show why both are needed).
4. The `VJEPA2Encoder` class and Colab notebook exist and are written against the real HF model
   API. Say clearly they were not run here (no GPU), and don't invent results for them.
5. README: what it is, quick start, architecture diagram (text or mermaid), current results from
   the CPU run, known limitations, and the roadmap from section 1.
6. Report honestly: what passed, what failed, what is untested.

## 5. Later (don't build yet)

- FastAPI inference server (upload .mp4 → JSON timeline)
- pip CLI release + reusable GitHub Action for CI bug checks
- GamePhysics real-glitch evaluation at scale
- Hugging Face demo, Stripe billing, launch posts
- Per-studio calibration flow and the opt-in data pipeline (the moat)
