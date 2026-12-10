# Status (plain English)

*Updated by every research run. Last update: 2026-12-10 ~23:30 UTC (continuous run 35).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run (a failed idea, reported as such):** tried to fix the "remember where each button leads"
rule on busy websites by only comparing the parts of the page that look the same on every visit.
- **It got worse, not better:** on the busy site it caught 57% of hard stuck cases (the plain rule
  catches 62%), and it lost ground on almost every other site too (on one, 40% vs 100%).
- **Likely reason:** the parts that never change are the header and menus, which a wrong page
  shares with the right one. The part that tells pages apart is the part that was thrown away.

**Next run:** one more try that allows for the page being pushed up or down. If that fails too,
I stop hand-making this kind of rule and record that a learned model is needed here.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
