# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~23:15 UTC (continuous run 131).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** recorded a new TiddlyWiki test (seed 110) to check the new "learn while in use" check on fresh data.
- **Result:** identical with and without it: 98% of problems caught, 0.67 false alarms per 100 normal steps. It stays on.
- **Note:** this seed has more false alarms than earlier TiddlyWiki seeds (0.3-0.5); the cause is not yet known.
- **Next:** look at where those extra false alarms come from.

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03 — but Wagtail is about 2.5 on 2 of its 5 recordings
(run 123). New unseen recordings: Datasette 94%, Django 93%, Wagtail 96%, TiddlyWiki 98% caught.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
