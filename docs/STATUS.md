# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~13:30 UTC (continuous run 114).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** cut false alarms with one tested change, and re-scored the published results.
- **The change:** when the screen stays the same only because the agent repeats steps that normally change nothing
  (picking in a sort box before pressing Apply, reloading, retyping the same address), the detector now waits 5 steps
  instead of 3 before calling it stuck. The pass/fail bar was written down before testing.
- **Result:** exactly the same problems caught on all 19 test recordings; false alarms lower on 11, never higher.
  Published false alarms per 100 normal steps: Datasette 0.22 -> 0.13, TiddlyWiki 0.54 -> 0.39, Django 0.12 -> 0.10,
  Wagtail 0.04 -> 0.03.
- **Next:** look at what causes the remaining TiddlyWiki false alarms (now the highest of the four).

**Four-app results (run 114 settings):** Datasette 94%, TiddlyWiki 96%, Django 95%, Wagtail 95% of problems caught;
false alarms per 100 normal steps 0.13 / 0.39 / 0.10 / 0.03. Fresh recordings (run 109-111, scored before runs 112-114)
match on TiddlyWiki, Django and Wagtail; Datasette catches fewer there (89%).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
