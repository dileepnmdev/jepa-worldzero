# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~21:40 UTC (continuous run 34).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** made the practice website much busier. Every visit now shows a different coloured
picture, a random list of recent activity and an ad box floating over the page.
- **The "remember where each button leads" rule mostly breaks:** on its own it catches **62%**
  of hard stuck cases (it caught 88% when the changes were mild). It misses most "sent back to
  the previous page" cases.
- **The older rules also struggle:** more false alarms (0.64 per 100 steps, up from 0.19).

So remembering exact screens doesn't work once pages change a lot. This is where a learned world
model (the JEPA idea) should do better.

**Next run:** a version of the rule that only remembers the parts of a page that stay the same.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
