"""Run 106 (BACKLOG item 4): do the four-app headline numbers hold on fresh recordings? Reads the pooled numbers of
reports/agent-headline-{app} and reports/agent-fresh-{app} (both written by real_summary.py) and applies the
pre-registered bar: fresh caught within 3 points of the headline, fresh false alarms <= 2 x headline + 0.1.

    python agentsim/fresh_check.py reports/agent-fresh-check ds tw dj wt
Run 111: an app may also be given as app=DIR[,DIR...] (fresh report dirs; several seeds are pooled by their mean):
    python agentsim/fresh_check.py reports/agent-fresh-check-nolookup ds=reports/agent-fresh-ds100,reports/agent-fresh-ds101 ...
"""
import json
import sys
from pathlib import Path

NAMES = {"ds": "Datasette", "tw": "TiddlyWiki", "dj": "Django", "wt": "Wagtail"}


def main(out_dir, *apps):
    lines = ["# Headline vs fresh recordings (runs 106, 111)", "",
             "| app | headline caught | fresh caught | headline false alarms | fresh false alarms | holds |", "|---|---|---|---|---|---|"]
    res = {}
    for a in apps:
        a, dirs = (a.split("=", 1)[0], a.split("=", 1)[1].split(",")) if "=" in a else (a, [f"reports/agent-fresh-{a}"])
        h = json.loads(Path(f"reports/agent-headline-{a}/real_summary.json").read_text())["pooled"]
        hc, hf = 100 * h["all"]["recall"], h["false_alarms_per_100_steps"]["value"]
        fs = [json.loads(Path(d, "real_summary.json").read_text())["pooled"] for d in dirs]
        fc = sum(100 * f["all"]["recall"] for f in fs) / len(fs)
        ff = sum(f["false_alarms_per_100_steps"]["value"] for f in fs) / len(fs)
        ok_c, ok_f = abs(fc - hc) <= 3, ff <= 2 * hf + 0.1
        res[a] = {"fresh_dirs": dirs, "headline_caught": hc, "fresh_caught": fc, "headline_fa": hf, "fresh_fa": ff, "caught_ok": ok_c, "fa_ok": ok_f}
        verdict = "yes" if ok_c and ok_f else ("no (false alarms)" if ok_c else "no (caught)" if ok_f else "no (both)")
        lines.append(f"| {NAMES[a]} | {hc:.1f}% | {fc:.1f}% | {hf:.2f} | {ff:.2f} | {verdict} |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "fresh_check.md").write_text("\n".join(lines) + "\n")
    (o / "fresh_check.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
