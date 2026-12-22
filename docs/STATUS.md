# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~21:30 UTC (continuous run 118).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested and adopted last run's written-down change for popups that block the page.
- **The change:** a reload or retyped address that lands back on the same screen no longer counts as "the screen
  changed".
- **Result:** on Datasette, blocking popups flagged within 3 steps rose from 61% to 83%. More problems caught on 8 of
  19 test recordings, fewer on none, and exactly the same false alarms on all of them.
- **Published numbers now:** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 95% of problems caught.
- **Next:** Wagtail popups are still slower (the agent types into the editor first).

**Four-app results (run 118 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (runs 109-111, scored before runs 112-118)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
