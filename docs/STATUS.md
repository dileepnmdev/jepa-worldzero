# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~11:20 UTC (continuous run 113).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** re-scored the published four-app results with last run's improvement switched on.
- **Datasette: 94% of problems caught (was 93%)**, popups that block the page 98% (was 93%), same false alarms.
- TiddlyWiki, Django and Wagtail: exactly the same as before.
- **Next:** the weakest spot is still "button that does nothing" (68% on Datasette); next run picks the next open item.

**Four-app results:** Datasette 94% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93, 0.08 on fresh seed 102 (seed 94's 2.58 came from a recorder change, run 109).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
