# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~18:00 UTC (continuous run 32).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** stress-tested last run's best rule ("remember which screen each button leads to")
on a website whose content changes on every visit: different banner text, different search
results and numbers, and a box that pushes the layout up or down.
- **It still works, a bit weaker:** on its own it catches **88%** of hard stuck cases (was 98%)
  with almost no false alarms.
- **Together with the other three rules:** 90%, compared with 67% for those three rules alone.

The changes I added are milder than on real websites, so harsher tests come later.

**Next run:** add this rule to the packaged detector.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
