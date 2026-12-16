# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~17:40 UTC (continuous run 44).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** built a third practice website, "Field Office", with tasks unlike the first two: a table with pages and a
filter, a shopping cart with quantity buttons and a checkout that sometimes shows a fixable error, and a list you reorder.
Recorded 240 sessions on it.

**What we learned:**
- The detector still catches the traps: 98% overall and every one of the hard cases.
- **But it raises far too many false alarms here:** about 6 per 100 normal steps, versus almost none on the other sites.
- **Cause found:** one of its rules says "the screen hasn't changed for 3 steps". It looks at a very shrunken copy of
  the screen, so small changes (a cart counter going up, a list item moving, the next page of a table) look like nothing
  happened. Real apps do this constantly, so this has to be fixed before the detector is trusted on real sites.

**Next run:** fix that rule. The pass/fail test for the fix is already written down in the backlog, and the fix will be
checked on a fresh recording so it can't be tuned to this one.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
