# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~15:35 UTC (continuous run 115).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at TiddlyWiki's remaining false alarms (now the highest of the four apps) and tested one fix.
- **Cause:** a few normal sessions where the agent opens the "Recent" tab, presses Escape and opens it again, and
  clicks on search results whose page depends on what was found.
- **Fix tested and rejected:** ignoring the back-and-forth pattern when it also happens in warm-up removed almost
  nothing (0.39 -> 0.38), because the same steps trip another check too. Nothing got worse; it stays off.
- **Next:** measure how quickly alarms come after an agent gets stuck, per problem type.

**Four-app results (run 114 settings):** Datasette 94%, TiddlyWiki 96%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (run 109-111, scored before runs 112-114)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there (89%).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
