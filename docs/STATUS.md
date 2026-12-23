# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~19:05 UTC (continuous run 129).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked how quickly last run's new "learn while in use" check starts helping.
- **Answer:** after about 2 normal sessions. On Wagtail's problem recording, false alarms went from 1-3.5 per 100
  normal steps to 0 from the very first group of 10 sessions. Without it the first false alarm came in session 4.
- **It does not learn from sessions where something went wrong** (checked: its memory stays unchanged after them).
- **Housekeeping:** deleted three old practice-site recordings (they can be re-made); runs/ is 3.1 GB.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
