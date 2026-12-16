# Status (plain English)

*Updated by every research run. Last update: 2026-12-16 ~15:30 UTC (continuous run 43).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.
**How to use the detector:** `docs/STUCK_DETECTOR.md` (new).

**This run:** made the stuck detector usable outside this project.
- **A command-line tool:** point it at a folder of normal sessions and a folder with an agent's
  screenshots plus a list of its actions, and it prints for every step whether the agent looks
  stuck and why.
- **A one-page guide:** input format, what it checks, how well it works, and where it's weak.
- **Checked:** gives exactly the same answers as the research version on 1,600 steps, and takes
  about a second.

**Next run:** build a third practice website with different kinds of tasks (tables with pages
and filters, a shopping cart, fixable form errors) to check the detector isn't tuned to one
kind of website.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
