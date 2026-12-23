# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~11:45 UTC (continuous run 125).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** finished checking the recent improvements on brand-new data, now on all four apps.
- **TiddlyWiki (new recording):** same problems caught (98%), false alarms down from 0.50 to 0.33 per 100 normal steps.
- **All four apps, new recordings:** the improvements never made catching worse and never raised false alarms
  (Datasette +1.7 points caught, Django +0.8, Wagtail +0.8, TiddlyWiki equal).
- **Next:** item 7 (other slow alarm types: hanging saves on TiddlyWiki and Wagtail).

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
