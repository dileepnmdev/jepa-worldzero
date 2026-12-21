# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~09:30 UTC (continuous run 100).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** last cheap try at making the learned world model work on a site it has never seen: adjusting the
pretrained image features to each site using that site's first normal sessions.
- **It failed:** 3% of the hard problems caught on the new site (the simple screen rule: 67%).
- **Conclusion of runs 96-100:** a free photo-trained image model doesn't fix the learned model's main weakness (it
  doesn't carry over to new sites). This line now waits for the bigger video model (V-JEPA 2).
- **Next:** make the rule-based detector work when an agent reports only where it clicked (screen position), not
  which button, as real computer-use agents do.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
