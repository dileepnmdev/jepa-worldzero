"""Run 106 (BACKLOG item 4): do the four-app headline numbers hold on fresh recordings? Reads the pooled numbers of
reports/agent-headline-{app} and reports/agent-fresh-{app} (both written by real_summary.py) and applies the
pre-registered bar: fresh caught within 3 points of the headline, fresh false alarms <= 2 x headline + 0.1.

    python agentsim/fresh_check.py reports/agent-fresh-check ds tw dj wt
"""
import json
import sys
from pathlib import Path

NAMES = {"ds": "Datasette", "tw": "TiddlyWiki", "dj": "Django", "wt": "Wagtail"}


def main(out_dir, *apps):
    lines = ["# Headline vs fresh recordings (run 106)", "",
             "| app | headline caught | fresh caught | headline false alarms | fresh false alarms | holds |", "|---|---|---|---|---|---|"]
    res = {}
    for a in apps:
        h = json.loads(Path(f"reports/agent-headline-{a}/real_summary.json").read_text())["pooled"]
        f = json.loads(Path(f"reports/agent-fresh-{a}/real_summary.json").read_text())["pooled"]
        hc, fc = 100 * h["all"]["recall"], 100 * f["all"]["recall"]
        hf, ff = h["false_alarms_per_100_steps"]["value"], f["false_alarms_per_100_steps"]["value"]
        ok_c, ok_f = abs(fc - hc) <= 3, ff <= 2 * hf + 0.1
        res[a] = {"headline_caught": hc, "fresh_caught": fc, "headline_fa": hf, "fresh_fa": ff, "caught_ok": ok_c, "fa_ok": ok_f}
        verdict = "yes" if ok_c and ok_f else ("no (false alarms)" if ok_c else "no (caught)" if ok_f else "no (both)")
        lines.append(f"| {NAMES[a]} | {hc:.1f}% | {fc:.1f}% | {hf:.2f} | {ff:.2f} | {verdict} |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "fresh_check.md").write_text("\n".join(lines) + "\n")
    (o / "fresh_check.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
