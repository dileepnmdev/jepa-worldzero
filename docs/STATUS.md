# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~13:30 UTC (continuous run 102).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** found why the detector raised many false alarms on the newest Wagtail recording, and tried two fixes.
- **Why:** the detector's warm-up check judged with a looser yardstick than the detector itself uses, so it didn't notice
  that Wagtail's pages keep changing, and it left the "where did the click lead" rule switched on.
- **Both fixes worked on Wagtail** (false alarms 2.58 -> 0.08 per 100 normal steps) **but were rejected:** they also
  switched that rule off on practice sites where it's what catches "page bounces back" problems (up to 17 points fewer
  caught).
- **Outcome:** written down as a known limit, with simple advice: if normal use of an app shows many "clicks did not
  lead anywhere expected" alarms, switch that rule off for the app.
- **Next:** back to the main list (item 2: buttons without names).

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
