# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~07:40 UTC (continuous run 27).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** built last run's self-tuning into the packaged stuck detector
(`agentsim/stuck_detector.py`). Given about 30 normal sessions from a website, it now picks for
itself how to judge whether a click did anything.
- It matches the research version exactly on 5 test sets.
- On one new set, false alarms dropped from 0.50 to 0.06 per 100 steps while catches went up
  from 70% to 75% of hard stuck cases.
- 18 automated tests pass.

**Next:** a practice website with genuinely different pages and tasks, to see whether the
detector still works when more than the look changes.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
