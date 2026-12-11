# Status (plain English)

*Updated by every research run. Last update: 2026-12-11 ~01:30 UTC (continuous run 36).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run (another failed idea, reported as such):** tried to make the "remember where each
button leads" rule cope with busy pages by allowing for the page being pushed up or down.
- **No better on the busy site:** 55% of hard stuck cases caught, against 62% for the plain rule.
- **Worse on calm sites:** up to about 1 extra false alarm per 100 agent steps.

**Decision:** I'm done with hand-made versions of this rule. On calm pages the simple one
already catches 97–100%. On busy pages, telling "landed on the right page" from "was sent back"
needs a learned model, which is the JEPA idea itself.

**Next run:** a first small learned model of this kind, trained on the computer here (no
downloads needed) on the busy site's own normal sessions.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
