# Status (plain English)

*Updated by every research run. Last update: 2026-12-21 ~07:40 UTC (continuous run 99).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** trained the learned world model (with the pretrained image model as its eyes) on four practice sites
instead of one, then tested it on a site it had never seen.
- **Still no improvement:** it caught 10% of the hard problems on the new site. The old tiny model trained on the same
  four sites caught 23%; the simple screen-fingerprint rule catches 67%.
- **What this tells us:** a photo-trained model's view of screens does not help the world model generalise to a new
  site on this data. The rule-based detector remains the one to use.
- **Next:** one last cheap try (adjust the image features to each new site using its first few normal sessions); if
  that fails, this line waits for the bigger video model (V-JEPA 2).

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Still useful from you (optional):** allowing huggingface.co downloads, or running
`notebooks/colab_train_vjepa2.ipynb` on free Google Colab, would let us test the bigger video model (V-JEPA 2).
