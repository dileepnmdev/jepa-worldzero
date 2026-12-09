# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~12:10 UTC (continuous run 17).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** built a less scripted test agent that reads the page (button labels, empty
fields) and decides what to do, more like an AI agent, then re-tested the simple rules.
- **The "button did nothing" + "screen stopped changing" combination** was good with both
  agents: about 78–86% of hard stuck cases caught.
- **The simple "same action repeated" check** was useless with the old robot (11%) but excellent
  with the reading agent (80%, almost no false alarms), because it keeps retrying a dead button.

**What that means:** which rule wins depends on the agent's habits. Only the combination held
up everywhere. The reading agent's retry habit is my own guess, so the next run varies it.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
