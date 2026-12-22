# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~09:20 UTC (continuous run 112).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked at why Datasette's "button that does nothing" problems were caught less often on the new recordings.
- **Nothing new:** per recording the catch rate for these varies a lot (old recordings 12, 16 and 12 of 20; new ones
  11 and 9 of 20), and the misses are the same kinds found before: the agent gives up after one click, or the broken
  button still makes the screen change as usual, or it's a button never seen during warm-up.
- **Next:** test a small change for that last kind (judge never-seen buttons against an average button), with the
  pass/fail bar written down first.

**Four-app results:** Datasette 93% (fresh seeds without the run-104 recorder change: 88-91%, false alarms 0.36), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93, 0.08 on fresh seed 102 (seed 94's 2.58 came from a recorder change, run 109).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
