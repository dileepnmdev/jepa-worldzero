# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~15:50 UTC (continuous run 19).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md` (new section on runs 13-19).

**This run:**
- **Combined all three simple rules** ("screen stopped changing", "button did nothing",
  "same action repeated"). With the reading agent it catches 5-13 points more of the hard stuck
  cases than the best previous combination, with almost no extra false alarms. That makes it the
  best simple detector so far: 70-91% of hard cases.
- **Re-recorded with the labelling bug fixed.** It shows one trap the rules barely catch: when
  the page quietly resets to an earlier step ("bounce back"), only 0-30% get caught.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.
"Bounce back" is a good test case for a world model later: it should notice "I expected to move
forward but I'm back where I was".

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** a rule that notices when the screen goes back to an earlier state.
