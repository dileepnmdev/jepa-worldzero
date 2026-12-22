# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~03:40 UTC (continuous run 109).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** re-recorded Wagtail without the recorder change found last run (looking up button positions before clicking).
- **The published Wagtail result holds:** 94% of problems caught, 0.08 false alarms per 100 normal steps (published
  95%, 0.04). The detector's warm-up self-check worked normally again.
- **So the bad Wagtail recording from run 101 was also caused by that recorder change**, not by the detector.
- A worker restart cut the recording short; 4 of 240 sessions were re-recorded (details in the log).
- **Next:** the same re-check for Django and TiddlyWiki.

**Four-app results:** Datasette 93% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93, 0.08 on fresh seed 102 (seed 94's 2.58 came from a recorder change, run 109).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
