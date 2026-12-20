# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~23:25 UTC (continuous run 95).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried to make the Wagtail self-check steadier by averaging several ways of splitting the warm-up.
- **It got worse**, not better: the check works because it compares earlier sessions with later ones (the site
  changes over time). Mixing early and late sessions hides exactly that.
- **Next:** one last try in this direction (compare the earliest third with the latest third); if that doesn't help,
  keep the current check and its written-down limit.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.04 on Wagtail (since run 93).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
