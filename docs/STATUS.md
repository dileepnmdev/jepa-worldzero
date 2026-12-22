# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~19:10 UTC (continuous run 117).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** found why popups that block the page are flagged late on Datasette and Wagtail.
- **Cause:** when the popup appears, the agent first tries to escape by reloading the page, retyping the address or
  typing into a field. Each of these really changes the screen for a moment, so the "screen has not changed" check
  restarts, and the alarm only comes a few steps later when clicks stop working.
- **Next:** test a written-down change: a reload that lands back on the same screen does not count as a change.

**Four-app results (run 114 settings):** Datasette 94%, TiddlyWiki 96%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (run 109-111, scored before runs 112-114)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there (89%).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
