"""Run 108 (BACKLOG item 4): does the run-104 click-position lookup in record_real.js change the recordings? Reads the
pooled numbers written by real_summary.py for Datasette seeds recorded with the lookup (96, 99) and without it
(`--xy 0`: 100, 101), plus the pre-change headline seeds 56-58, and applies the pre-registered rule (mean of per-seed
false alarms: no-lookup <= 0.39 and lookup > 0.39 -> the lookup is named as the cause).

    python agentsim/lookup_check.py reports/agent-lookup-check
"""
import json
import sys
from pathlib import Path

GROUPS = {"before run 104 (56-58)": ["reports/agent-headline-ds"],
          "with lookup (96, 99)": ["reports/agent-fresh-ds", "reports/agent-fresh-ds99"],
          "without lookup (100, 101)": ["reports/agent-fresh-ds100", "reports/agent-fresh-ds101"]}


def main(out_dir):
    lines = ["# Datasette: recordings with vs without the click-position lookup (run 108)", "",
             "| recordings | caught per seed | false alarms per seed | mean false alarms |", "|---|---|---|---|"]
    res = {}
    for g, dirs in GROUPS.items():
        caught, fa = [], []
        for d in dirs:
            j = json.loads(Path(d, "real_summary.json").read_text())
            for s in j["per_seed"].values() if isinstance(j["per_seed"], dict) else j["per_seed"]:
                caught.append(100 * s["recall_all"])
                fa.append(s["false_alarms_per_100_steps"])
        res[g] = {"caught": caught, "fa": fa, "mean_fa": sum(fa) / len(fa)}
        lines.append(f"| {g} | {', '.join(f'{c:.1f}%' for c in caught)} | {', '.join(f'{x:.2f}' for x in fa)} | {res[g]['mean_fa']:.2f} |")
    named = res["without lookup (100, 101)"]["mean_fa"] <= 0.39 < res["with lookup (96, 99)"]["mean_fa"]
    lines += ["", f"Pre-registered rule: lookup named as the cause: **{'yes' if named else 'no'}**."]
    res["lookup_named"] = named
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "lookup_check.md").write_text("\n".join(lines) + "\n")
    (o / "lookup_check.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
