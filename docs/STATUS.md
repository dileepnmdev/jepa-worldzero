# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~05:40 UTC (continuous run 74).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** finished testing the third real app and put all three side by side.

| Real app | Stuck sessions caught | Caught when stuck 5+ steps | False alarms per 100 normal steps |
|---|---|---|---|
| Datasette (data browser) | 93% | 97% | 0.22 |
| TiddlyWiki (notes app) | 96% | 98% | 0.54 |
| Django admin (forms) | 95% | 98% | 0.12 |

- Same detector on all three, never adjusted for any of them; it only watches normal use for a short warm-up first.
- What gets through is mostly a "dead button" the agent gives up on after 1-2 tries.
- Reminder: this is the simple-rules detector. The world-model question still needs the pretrained model below.

**Next run:** test whether the detector still works when the app looks different from its warm-up (dark mode).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
