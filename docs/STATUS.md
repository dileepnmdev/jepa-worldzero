# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~01:30 UTC (continuous run 24).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** found out why false alarms vary so much between our practice websites. Almost all
of them come from the "button did nothing" rule, and it depends on the site's design:
- **A site with a big moving banner** (site C): something on screen always changes, so every
  click looks like it worked. The rule never raises false alarms there, but it also can't catch
  a dead button.
- **A calm site with small buttons** (site E): many normal clicks change only a little of the
  screen, so the rule often thinks a click failed.

**Next run:** try making the rule ignore parts of the screen that are always moving.

**Overall picture:** simple rules are still the best detectors in our tests, but they depend a
lot on how a website looks. Our AI world model doesn't beat them yet, and the test that could
change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
