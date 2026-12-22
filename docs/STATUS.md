# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~23:40 UTC (continuous run 119).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked the last three improvements on brand-new data.
- They were each picked using recordings the detector had already been tested on, so I recorded a new set of
  Datasette sessions that no earlier run has seen, and compared the detector with and without them.
- **They hold:** 94% of problems caught with them vs 92.5% without; false alarms 0.36 vs 0.47 per 100 normal steps.
  One recording only, so the direction is solid, the exact size less so.
- **Next:** Wagtail popups (the agent types into the editor first), or another held-out recording on a second app.

**Four-app results (run 118 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (runs 109-111, scored before runs 112-118)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
