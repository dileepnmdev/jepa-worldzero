# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~20:00 UTC (continuous run 21).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** made a standard test set: three fresh recordings of the reading test agent with
correct stuck labels. The earlier findings held up:
- **The three simple rules together** catch 70–83% of hard stuck cases, 5–15 points more than
  the best two-rule version, with no extra false alarms.
- **Adding the "going round in circles" rule** lifts that to 82–95%, but costs 2–3.5 times the
  false alarms.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).

**Next run:** check the same results on two other practice websites.
