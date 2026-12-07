# jepa-worldzero: evaluation report

Encoder: **tiny**, predictor: **conv** (context 2), latent dim 64, 3000 training steps. Total runtime 20.6 min on CPU.

Data: simulated platformer, 160 clean training episodes, 30 clean calibration episodes, 60 test episodes with 2 injected bugs each, 20 clean test episodes (300 frames at 15 fps each).

## World-model prediction quality (clean test footage)

* Per-patch prediction error of the world model: **0.0057**
* Copy-last-latent baseline (assume nothing changes): 0.0058

## Bug detection (recall per bug type)

A bug counts as detected when an event overlaps its frames (± 3 frames). Thresholds were calibrated on the clean calibration episodes (quantile 0.9995), never on test data.

| Detector | freeze | softlock | teleport | clipping | missing_texture | stutter | All bugs | Precision | False alarms / min (clean) |
|---|---|---|---|---|---|---|---|---|---|
| Pixel-difference baseline (no learning) | 100% | 5% | 10% | 100% | 100% | 25% | **57%** | 88% | 0.45 |
| Surprise only, no scene-cut suppression | 60% | 10% | 50% | 60% | 100% | 15% | **49%** | 63% | 3.45 |
| Surprise only | 15% | 0% | 50% | 55% | 100% | 15% | **39%** | 93% | 0.30 |
| Stagnation only | 100% | 0% | 0% | 0% | 0% | 0% | **17%** | 95% | 0.00 |
| Unresponsive only | 0% | 5% | 0% | 10% | 5% | 0% | **3%** | 22% | 1.35 |
| Surprise + stagnation | 100% | 0% | 50% | 55% | 100% | 15% | **53%** | 93% | 0.30 |
| Full model (with input log) | 100% | 5% | 50% | 55% | 100% | 15% | **54%** | 79% | 1.65 |
| Full model, raw video (no input log) | 100% | 0% | 50% | 55% | 100% | 15% | **53%** | 93% | 0.30 |

## Calibrated thresholds

```json
{
  "surprise": 23.78499984741211,
  "velocity": 0.002316269790753722,
  "stagnation_len": 9,
  "unresponsive": 0.0005083170835860074,
  "cut": 0.2
}
```

## Plots

![training](training.png)

![timeline](timeline_0.png)

![timeline](timeline_1.png)

![timeline](timeline_2.png)

## Demo: scoring a raw .mp4 (no inputs available)

Command: `jwz score runs/tiny/demo_bug.mp4 --checkpoint runs/tiny/checkpoint.pt`

```json
{
  "video": "runs/tiny/demo_bug.mp4",
  "fps": 15.0,
  "n_frames": 300,
  "events": [
    {
      "start_frame": 59,
      "end_frame": 98,
      "start_s": 3.93,
      "end_s": 6.53,
      "signals": [
        "stagnation"
      ],
      "severity": 4.333,
      "confidence": 0.769,
      "suspected": "freeze/soft-lock (screen stopped changing)"
    }
  ],
  "ground_truth": [
    {
      "type": "freeze",
      "start": 58,
      "end": 99
    },
    {
      "type": "softlock",
      "start": 137,
      "end": 181
    }
  ]
}
```
