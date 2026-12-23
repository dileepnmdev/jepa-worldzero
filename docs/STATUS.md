# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~01:50 UTC (continuous run 120).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** repeated last run's check on brand-new data for a second app, Django.
- **The recent improvements hold there too:** 93% of problems caught with them vs 92% without, false alarms the same
  (0.06 per 100 normal steps). Two apps now confirm them on data they were not picked from.
- The Django recorder crashed twice partway through (one browser tab died); it now skips such a session instead of
  stopping, and the missing sessions were re-recorded.
- **Next:** Wagtail popups (the agent types into the editor first).

**Four-app results (run 118 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (runs 109-111, scored before runs 112-118)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
