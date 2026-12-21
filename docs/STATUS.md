# Status (plain English)

*Updated by every research run. Last update: 2026-12-22 ~00:00 UTC (continuous run 107).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked into Datasette's higher false-alarm rate on fresh recordings.
- **Where they come from:** the "screen unchanged" rule firing on normal steps where nothing is supposed to change
  (choosing in the "Sort by" box before pressing Apply, reloading, retyping the same address).
- **Another fresh recording agrees:** 0.69 per 100 normal steps (published: 0.22). So on new recordings Datasette's
  false alarms are higher than published; the results page says so. Catch rate stays 95%.
- **Open question:** both new recordings were made after a small recorder change; the next run records one without that
  change to rule it in or out.

**Four-app results:** Datasette 93% (fresh seeds 95-96%, false alarms 0.56-0.69), TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail seeds 92-93 but 2.58 on the new seed 94 (run 101).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
