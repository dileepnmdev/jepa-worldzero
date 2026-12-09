# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~14:10 UTC (continuous run 18).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** changed how often the reading test agent retries a button that did nothing (10%,
25%, 40%) and re-tested the rules.
- **"Same action repeated" check:** strong when the agent retries a lot (82% of hard stuck
  cases), much weaker when it doesn't (55%).
- **"Button did nothing" + "screen stopped changing" combination:** steady at 69–78%, but with
  the most false alarms.

**Also fixed:** a labelling bug. In one trap, the page silently resets to step 1. Our checker
counted that as progress, so some genuinely stuck sessions weren't marked as stuck. It's fixed
for future recordings.

**Overall picture:** no single simple rule is best for every kind of agent. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** re-record with the labelling fix, then try all three rules together.
