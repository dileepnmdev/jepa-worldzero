# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~21:05 UTC (continuous run 130).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested whether, with last run's new check, the "led somewhere unexpected" rule could stay on for Wagtail.
- **Result: no.** Problems would be flagged sooner (typically 1-2 steps instead of 3), but false alarms rose on 4 of
  5 Wagtail recordings (up to 0.4 per 100 normal steps, limit 0.05). Nothing changed on the other 17 recordings.
- **So:** settings unchanged; for apps whose pages change as the agent uses them, the advice to switch that rule off stays.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
