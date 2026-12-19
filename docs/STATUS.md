# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~17:35 UTC (continuous run 80).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested a different browser window size after the warm-up (Django admin, 512 wide vs 768 wide).
- **Learned on the narrow window, used on the wide one: no change at all** (97% of stuck sessions caught, 0.06 false
  alarms per 100 steps). The look check added in runs 77-79 noticed the change in every session.
- **The other way round is slightly worse:** 0.25 false alarms instead of 0.08, from a different rule. Small; noted.
- Look changes now tested: dark mode, zoom, window size. All handled, apart from that one small case.

**Next run:** test sessions that start somewhere other than the home page. Every test so far started on the home page,
and the look check could wrongly switch a rule off there.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
