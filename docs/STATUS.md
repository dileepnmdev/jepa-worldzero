# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~02:20 UTC (continuous run 96).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:**
- **Closed the self-check line:** comparing the earliest third of warm-up with the latest third did not separate
  Wagtail from the other apps any better (gap 2.9 points vs 6.8 before). The current check and its written-down limit stay.
- **A free pretrained image model now works here.** The usual download sites are still blocked, but the same
  well-known models are published on GitHub, which is allowed. Two of them (MobileNetV3, ResNet50; free licence,
  checksums verified) now run on the CPU.
- **First check:** on Wagtail, they tell "same page" from "different page" clearly better than the screen
  fingerprint the detector uses today (score 0.83 vs 0.75, where 0.5 is a coin flip and 1.0 is perfect). On Datasette
  all three are already near perfect.
- **Next:** try them inside the detector's "where did this click lead" rule, with the pass/fail bar written down first.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
