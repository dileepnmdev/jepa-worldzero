# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~08:00 UTC (continuous run 15).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** re-recorded the unseen site with a bigger window (800x600) and with the browser
zoomed to 125%, then re-ran the two best simple rules with their settings unchanged.
- **Bigger window:** the plain "screen stopped changing" check raised about **twice the false
  alarms**.
- **125% zoom:** the same check caught only **38%** of the hard stuck cases instead of 73%.
- **The "button did nothing" combination held up better:** 77% at zoom, 92% with the bigger
  window, but with more false alarms.

**What that means:** the simple rules are fragile. They would need re-tuning for every screen
setup. A model that actually understands screens shouldn't need that, which is a good reason
to keep pushing for the pretrained-model test.

**Overall picture (unchanged):** simple rules are the best detectors so far. Our AI world model
doesn't beat them, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** find out why zoom breaks the plain check.
