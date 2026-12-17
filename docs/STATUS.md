# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~05:40 UTC (continuous run 50).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md` (being updated next run). **How to use the detector:**
`docs/STUCK_DETECTOR.md`.

**This run:** tried to catch more dead buttons on the real app by looking at the agent's last few clicks instead of
its last few actions. **It made no difference, so it's not adopted** (tested on a fresh recording against a rule
written beforehand).
- **Why:** in the missed cases the agent clicks the dead button only once or twice, then works around it by typing
  web addresses, and those pages really do load. From screenshots alone that looks like progress; only knowing what
  the agent is trying to do would show it can't finish.
- **Where things stand on the real app** (3 fresh recordings, less predictable agent): about 92–94% of stuck moments
  caught, at 0.2–0.6 false alarms per 100 normal steps.

**Next run:** bring the plain-language results summary up to date (it stops 10 runs ago).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
