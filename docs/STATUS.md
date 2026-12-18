# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~14:30 UTC (continuous run 66).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** finished the test agent for the second real app (TiddlyWiki, a notes app whose page never reloads) and
recorded its first full test set (240 sessions).
- **The detector carries over:** it catches **97%** of stuck sessions on this very different app, without any change.
- **But more false alarms:** 0.78 per 100 steps (about 1 every 130 steps), 2-5 times the first app. Two habits of
  normal use trigger them: pressing Escape twice to close the search box, and a "search result" button that opens a
  different note every time, so its "usual destination" is never learned.
- Two fixes, each learned from normal sessions, and the pass/fail rule are written down for the next run.

**Next run:** test those two fixes on a fresh TiddlyWiki recording, checking they don't hurt the first app or the
practice websites.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
