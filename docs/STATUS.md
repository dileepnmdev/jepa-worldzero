# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~18:00 UTC (continuous run 104).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked on a third app that the detector works from click positions alone (no button names).
- **It does:** on a freshly recorded Datasette set, 95.8% of problems caught and the same false-alarm rate whether it
  knows the button names or only where the clicks landed. That makes three apps (Wagtail, Django, Datasette).
- Also tidied stored recordings (3.6 GB down to 3.1 GB before this recording) and made the Datasette recorder wait
  for its server to start.
- **Next:** a different screen size.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
