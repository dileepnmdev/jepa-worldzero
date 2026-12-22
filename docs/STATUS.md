# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~05:50 UTC (continuous run 110).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** re-recorded Django without the recorder change (looking up button positions before clicking).
- **The published Django result holds:** 97% of problems caught, 0.14 false alarms per 100 normal steps (published
  95%, 0.12).
- So far, without that change: Wagtail and Django match the published numbers; Datasette catches slightly fewer
  (88-91%) with somewhat more false alarms (0.36 vs 0.22).
- Also moved older log entries (runs 40-88) to an archive file to keep the log readable.
- **Next:** the same re-check for TiddlyWiki.

**Four-app results:** Datasette 93% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93, 0.08 on fresh seed 102 (seed 94's 2.58 came from a recorder change, run 109).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
