# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~17:45 UTC (continuous run 128).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed and adopted the "learn while in use" check from last run.
- **Why last run's version lost 2 catches:** it still learned from sessions where the agent was stuck (when only that
  check had fired), so it started ignoring two buttons that were actually broken.
- **Fix:** learn only from sessions with no alarm at all. On all 21 earlier recordings: nothing missed that was caught
  before, and false alarms the same or lower (Wagtail's problem recording 2.5 -> 0 per 100 normal steps).
- **Fresh check:** a new Wagtail recording (seed 109) came out identical with and without it (94% caught, 0.06 false
  alarms), so it is now on by default. The four-app headline numbers below are unchanged.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
