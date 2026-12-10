# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~11:30 UTC (continuous run 29).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** checked why the new practice website was so easy (97% of stuck cases caught, no
false alarms). It wasn't a trick in the screenshots. The tasks are simpler: each page has one
obvious button, so a stuck agent keeps pressing the same button, which the "same action
repeated" rule catches easily. For example, when the page quietly resets, the old site catches
55% and the new one 95%, because the agent no longer has to re-type anything.

So the 97% holds for simple pages but doesn't prove the detector works everywhere. Next I'll
give the new site harder pages with several fields to fill and test again.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
