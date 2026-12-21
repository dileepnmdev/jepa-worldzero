# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~11:50 UTC (continuous run 101).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** made the recorder note *where on the screen* each click lands (real AI agents report positions, not
button names), recorded a fresh Wagtail set (240 sessions), and tested the detector using positions only.
- **Positions instead of names: close but not good enough.** 94.2% of problems caught vs 97.5% with names (the bar
  allowed a 2-point drop), though with fewer false alarms.
- **A problem found:** on this fresh Wagtail set the detector itself gave many false alarms (2.6 per 100 normal steps,
  not the 0.04 reported for the two earlier sets). Its automatic warm-up check, which should switch off the "where did
  the click lead" rule on sites like this, didn't trigger. The results page now says so.
- **Next:** find out why the warm-up check missed it.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
