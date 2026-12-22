# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~17:15 UTC (continuous run 116).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** measured how quickly the detector raises the alarm after an agent gets stuck, per problem type.
- **Usually fast:** a median of 1-3 steps after getting stuck, out of the 6-12 steps a stuck period lasts.
- **Slowest:** popups that block the page on Datasette and Wagtail: only about 60% flagged within 3 steps (90% within
  6). Saves that hang on TiddlyWiki and Wagtail are next slowest (about 70% within 3 steps).
- **Next:** find out why blocking popups are flagged late.

**Four-app results (run 114 settings):** Datasette 94%, TiddlyWiki 96%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (run 109-111, scored before runs 112-114)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there (89%).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
