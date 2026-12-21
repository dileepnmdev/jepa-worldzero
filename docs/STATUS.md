# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~05:30 UTC (continuous run 98).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** gave the small learned world model the pretrained image model as its "eyes", trained it on one
practice site and tested it on a site it had never seen.
- **No improvement.** On the new site it caught at most 10% of the hard cases (the old tiny model: also 10%; the simple
  screen-fingerprint rule: 67%). Its predictions on the new site were worse than just guessing "nothing changes".
- **What this tells us:** better eyes alone don't help; the part that learns what happens next does not carry over to
  a new site. The rule-based detector remains the one to use.
- **Next:** train that part on many sites at once, using the same pretrained eyes.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
