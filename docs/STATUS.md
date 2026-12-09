# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~03:30 UTC (continuous run 13).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** looked at every false alarm the two best rules raise on normal sessions of the
unseen site (90 sessions).
- **"Screen stopped changing" check (31 false alarms):** almost all happen when the agent did
  something that *shouldn't* change the screen anyway: pressing Escape or Close with nothing
  open, waiting, scrolling a short page, picking from a list.
- **Extra alarms from the "button did nothing" check (33):** mostly ordinary clicks like
  "Back" or "Pay" that changed the screen less than usual.

**What that suggests:** a rule that knows which actions are not supposed to change the screen
might drop many false alarms. That is the next test (settings picked on the first site only,
then checked once on the unseen one).

**Overall picture (unchanged):** simple rules are the best detectors so far. Our AI world model
doesn't beat them, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
