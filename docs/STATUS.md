# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~17:20 UTC (continuous run 20).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** tried a rule for the trap the others miss, where the page quietly resets to an
earlier step. The rule: "after a click, the screen looks like it did a few steps ago, twice in a
short time".
- **With the reading agent:** catches of that trap went from 40% to 70%, and of all hard
  stuck cases from 70% to 82%.
- **The cost:** about **twice the false alarms**, and on the old robot's data it added many
  false alarms for little gain.

So it's another trade-off, not a free win. It's really a "going round in circles" detector.

**Best simple detector so far:** the three rules together (70–91% of hard cases, low false
alarms). The new rule can be added if more false alarms are acceptable.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** build a standard test set with the reading agent and correct labels.
