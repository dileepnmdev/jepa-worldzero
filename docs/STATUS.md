# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~07:50 UTC (continuous run 111).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** finished re-checking the published results on fresh recordings made without last week's recorder change.
- **TiddlyWiki holds:** 97% of problems caught, 0.58 false alarms per 100 normal steps (published 96%, 0.54).
- **Overall:** three of four apps match the published numbers on fresh recordings (TiddlyWiki, Django, Wagtail).
  Datasette catches fewer (89% vs 93%), almost all in "button that does nothing", already its known weak spot.
- **Next:** look at why those Datasette dead buttons are missed more often on the new recordings.

**Four-app results:** Datasette 93% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93, 0.08 on fresh seed 102 (seed 94's 2.58 came from a recorder change, run 109).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
