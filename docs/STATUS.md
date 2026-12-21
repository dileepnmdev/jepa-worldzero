# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~03:35 UTC (continuous run 97).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried the free pretrained image model inside the detector's "where did this click lead" check.
- **Not adopted.** It halved false alarms on one Wagtail recording (0.83 -> 0.33 per 100 steps) and caught problems a
  bit sooner, but on the two fairly recorded Wagtail sets false alarms went up slightly (0.03 -> 0.06, 0.06 -> 0.08) and
  the catch rate rose by only 0.8 points, short of the bar set before the test. The detector stays as it was.
- **Next:** use the image model as the "eyes" of a small learned world model, train it on one practice site and test it
  on a site it has never seen.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
