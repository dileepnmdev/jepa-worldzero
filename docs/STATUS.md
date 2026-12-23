# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~03:40 UTC (continuous run 121).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested one idea for Wagtail's slow popup alarms, and rejected it.
- **Finding:** on Wagtail, typing normally always changes the screen, but under a blocking popup it usually changes
  nothing: a strong sign of being stuck.
- **Fix tested:** let the "did nothing" check judge typing as well as clicks. It helped Wagtail slightly (about 1-2
  more problems caught per 100) but caused many more false alarms on TiddlyWiki and two practice sites, where normal
  typing often changes little. It stays off.
- Also freed space (deleted two old recordings; 3.2 GB).
- **Next:** pick the next open item; Wagtail popups stay a known slow spot.

**Four-app results (run 118 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (runs 109-111, scored before runs 112-118)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
