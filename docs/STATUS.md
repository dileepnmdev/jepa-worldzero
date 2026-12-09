# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~05:20 UTC (continuous run 14).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** tried to cut false alarms by teaching the rules which actions shouldn't change
the screen (pressing Escape, waiting, scrolling and so on). **It didn't work.** On the unseen
site it raised more false alarms than the plain "screen stopped changing" check and caught no
more stuck cases. Ignoring those actions removes real stuck moments as fast as harmless ones,
probably because a stuck agent does the same things.

**Takeaway after three tries:** with simple rules, fewer false alarms always costs missed stuck
cases. I'm stopping this line of work.

**Overall picture (unchanged):** simple rules are the best detectors so far. Our AI world model
doesn't beat them, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** check whether the rules still work with a different window size and browser zoom.
