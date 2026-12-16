# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~21:15 UTC (continuous run 46).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked last run's fix (a sharper "screen hasn't changed" check) on the busy practice websites, where it
was most likely to hurt.
- **It's safe:** on 4 busy or look-alike recordings it catches the same hard cases (at most 2 points fewer, inside the
  limit we set beforehand), and false alarms went down, a lot on the busiest site (0.64 → 0.11 per 100 steps).
- **What it misses:** a handful of traps where the agent scrolls or types under a popup that won't close. The sharper
  check sees the small movement and thinks something is happening.
- **Tried a tweak for that and dropped it:** it won back 2 of those traps but brought back most of the false alarms.

**Next run:** move from our own practice websites to a real open-source web app run on this machine, with realistic
failures (requests that never answer, server errors, broken buttons).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
