# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~10:10 UTC (continuous run 112).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at Datasette's missed "button that does nothing" problems, and adopted one small improvement.
- **The drop on new recordings is normal variation**, with the same kinds of misses as before.
- **Improvement adopted:** buttons the detector never saw during warm-up used to be ignored by its "click did
  nothing" check; now they are compared with a typical button. Datasette's "button does nothing" catches rose from 60%
  to 65%, with no new false alarms anywhere and no app getting worse (tested on 20 recordings).
- **Next:** re-score the published four-app numbers with this change.

**Four-app results:** Datasette 93% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93, 0.08 on fresh seed 102 (seed 94's 2.58 came from a recorder change, run 109).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
