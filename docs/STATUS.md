# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~23:30 UTC (continuous run 23).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** packaged the best simple stuck detector (the three rules together) as one small
piece of code, `agentsim/stuck_detector.py`. You feed it each screenshot and action as the agent
works, and it says "stuck" with a reason, such as "clicks did nothing" or "same action repeated".
- It catches exactly the same cases as the research version, one step later on average
  (it can't look back in time).
- It takes about half a millisecond per step and has 6 new automated tests.

This is now the baseline any AI world model has to beat. It's also something that could be
tried on real AI agents.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** find out why false alarms differ so much between websites.
