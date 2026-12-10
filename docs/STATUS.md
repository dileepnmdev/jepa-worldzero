# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~14:00 UTC (continuous run 30).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** made the new practice website harder, with several fields to fill before each main
button. The stuck detector's score fell from 97% to **72%** of hard stuck cases, the same level
as on the other sites, and false alarms rose slightly (0.25 per 100 steps). That confirms the
earlier 97% came from the site being too simple.

**Where things stand:** the packaged simple detector catches about **70–85%** of hard stuck
cases across 4 practice websites, with few false alarms. Its weak spot everywhere is the trap
where the page quietly resets (30–55% caught).

**Next run:** a small learned rule that knows where each button usually leads, so it can tell
when a click sends the agent back instead of forward. It's a first step toward a world model.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
