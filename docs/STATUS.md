# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~02:00 UTC (continuous run 108).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested whether a small recorder change (run 104) explains Datasette's higher false alarms.
- **It does, mostly.** Two new Datasette recordings made without that change: 0.36 false alarms per 100 normal steps
  each (with the change: 0.56 and 0.69; published: 0.22). Catch rates without it: 91% and 88% (with it: 95-96%).
- **What it means:** the change (looking up where each button is before clicking) slightly alters how the simulated
  agent behaves, so recent "fresh" recordings aren't like-for-like with the published ones. The detector itself is
  unchanged. Comparisons of button names vs click positions are unaffected (they use the same recording both ways).
- **Next:** re-record one set per app without the change to re-check the published numbers properly.

**Four-app results:** Datasette 93% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
