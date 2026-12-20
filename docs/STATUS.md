# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~19:30 UTC (continuous run 93).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** taught the detector to notice by itself when its "where clicks lead" check won't work for an app.
- **How:** during warm-up it learns from the first half and tests itself on the second half. If more than 1 in 10
  clicks lands somewhere it has never seen, it switches that check off.
- **Result:** Wagtail false alarms fell from 1.5-2.8 to 0.03-0.06 per 100 steps (about 1 point fewer stuck sessions
  caught). On the other three apps and all practice sites nothing changed at all.
- **Blind spot:** if a site only starts changing after warm-up, the check can't see it.
- **Next:** refresh the headline numbers for all four apps with every setting adopted so far.

**Four-app results:** Datasette 93%, TiddlyWiki 96%, Django 95%, Wagtail 95% caught; false alarms 0.12-0.54 per 100
normal steps on the first three, 0.03-0.06 on Wagtail (since run 93).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
