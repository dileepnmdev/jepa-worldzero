# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~16:00 UTC (continuous run 103).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** made the detector work when an AI agent reports only *where* it clicked on the screen, not which
button, which is how most computer-use agents work.
- **Why it failed last time:** in the few missed cases the recording had no click position at all (the button was
  hidden behind a popup or menu). A real agent always clicks somewhere; retrying, it clicks where it saw the button.
- **With that fixed, positions work as well as button names** on two apps: Wagtail 97.5% caught either way; Django
  (freshly recorded) 95.8% either way. Instructions added to the user guide.
- **Next:** other screen sizes and a third app.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
