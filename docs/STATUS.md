# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~20:00 UTC (continuous run 105).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked that the "click positions only" mode also works on a wider screen (768x512 instead of 512x512).
- **It does:** on a freshly recorded Django set, 98.3% of problems caught with 0.03 false alarms per 100 normal steps,
  exactly the same with button names or with positions (either grid size).
- **So, done:** the detector now works with what real computer-use agents report (screen positions), tested on three
  apps and two screen sizes.
- **Next:** the remaining backlog items (the learned world model still waits for the bigger V-JEPA 2 video model).

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
