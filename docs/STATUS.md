# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~03:30 UTC (continuous run 25).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** tried two ways to make the "button did nothing" rule ignore parts of the screen
that are always moving.
- **Ignoring always-moving areas:** on one website false alarms almost vanished (0.50 → 0.03 per
  100 steps) with the same catch rate. On the other two, false alarms went up 2–40 times.
- **The other way** raised false alarms everywhere.

So nothing wins on every site. The default stays as it was, and next I'll test choosing the
method per website using only normal sessions.

**Correction:** last run I said that on the site with the moving banner the rule can't catch
dead buttons. That was a guess I hadn't checked, and it's wrong: it still catches 85% of them.

**Overall picture:** simple rules are still the best detectors in our tests, but they depend on
how a website looks. Our AI world model doesn't beat them yet, and the test that could change
that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
