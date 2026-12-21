# Rule 4 on frozen MobileNetV3 features (dest_features, run 97) — rejected by the pre-registered bar

`PYTHONPATH=.:agentsim python agentsim/dest_features_score.py reports/agent-dest-features "wt91=runs/agent_npz_wt91:runs/agent_raw_wt91"` (and wt92, wt93)

| Recording | Detector | Caught | Precision | False alarms /100 steps | Median delay | rule-4 buttons |
|---|---|---|---|---|---|---|
| Wagtail 91 (normal-first order) | default | 94.87% | 47.2% | 0.83 | 1 | 6 |
| | dest_features | 94.87% | 92.7% | 0.33 | 1 | 6 |
| Wagtail 92 | default | 95.00% | 100.0% | 0.03 | 3 | 0 (self-check off) |
| | dest_features | 95.83% | 99.2% | 0.06 | 1 | 6 |
| Wagtail 93 | default | 95.00% | 99.2% | 0.06 | 3 | 0 (self-check off) |
| | dest_features | 95.83% | 95.3% | 0.08 | 2 | 6 |

Bar (BACKLOG item 1, committed before testing): caught not lower and false alarms not higher on each of 91-93, and +1
point caught on at least one. False alarms rose on 92 (+0.03) and 93 (+0.02) and the best gain is +0.83 points:
**not adopted**. Guardrails not scored (the candidate failed on Wagtail first).
