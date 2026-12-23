# Status (plain English)

*Updated by every research run. Last update: 2026-12-23 ~05:50 UTC (continuous run 122).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed a gap in run 118's improvement, on Wagtail.
- **Gap:** the "reload came back to the same screen" check took its tolerance from a part of the detector that
  Wagtail switches off, so on Wagtail it only accepted pixel-identical screens and almost never applied.
- **Fix:** when that tolerance is missing, use a quarter of how much a normal reload changes the screen (learned
  from the warm-up). Written down before testing.
- **Result:** Wagtail now catches 97% of problems (was 95%); "bounced back" problems flagged within 3 steps 69% ->
  74%. No other app changed except a tiny false-alarm rise on one Datasette recording (0.08 -> 0.11 per 100 steps).

**Four-app results (run 122 settings):** Datasette 95%, TiddlyWiki 97%, Django 95%, Wagtail 97% of problems caught;
false alarms per 100 normal steps 0.14 / 0.39 / 0.10 / 0.03. New unseen recordings (runs 119-120): Datasette 94%,
Django 93%, with the recent changes helping on both.

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
