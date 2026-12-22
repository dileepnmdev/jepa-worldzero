"""Run 112: per-recording summary of dead_effect.py's json (dead-click stuck windows): sessions caught/missed, mean
stuck steps and clicks, missed sessions with a single click, and in missed windows the clicks on buttons rule 2 cannot
judge (unknown = never clicked in warm-up) or that changed the screen as usual (ratio >= 0.5, e.g. 'home').

    python agentsim/dead_seed.py reports/agent-dead-effect-fresh
"""
import json
import sys
from pathlib import Path


def main(rep):
    d = json.loads(Path(rep, "dead_effect.json").read_text())
    lines = ["# Dead-click windows per recording (run 112, from dead_effect.json)", "",
             "| recording | caught / sessions | missed: mean steps | missed: mean clicks | missed with 1 click | "
             "caught: mean steps | caught: mean clicks | missed-window clicks: unknown | ratio >= 0.5 | counted bad |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    out = {}
    for name, x in d.items():
        m = [s for s in x["sessions"] if s["group"] == "missed"]
        c = [s for s in x["sessions"] if s["group"] == "caught"]
        mc = x["clicks"]["missed"]
        mean = lambda v: sum(v) / len(v) if v else float("nan")  # noqa: E731
        r = {"caught": len(c), "sessions": len(c) + len(m), "missed_steps": mean([s["steps"] for s in m]),
             "missed_clicks": mean([s["clicks"] for s in m]), "missed_one_click": sum(s["clicks"] == 1 for s in m),
             "caught_steps": mean([s["steps"] for s in c]), "caught_clicks": mean([s["clicks"] for s in c]),
             "mc_unknown": sum(not k["known"] for k in mc), "mc_usual": sum(k["known"] and (k["ratio"] or 0) >= 0.5 for k in mc),
             "mc_bad": sum(k["bad"] for k in mc), "mc": len(mc)}
        out[name] = r
        lines.append(f"| {name} | {r['caught']} / {r['sessions']} | {r['missed_steps']:.1f} | {r['missed_clicks']:.1f} | "
                     f"{r['missed_one_click']} | {r['caught_steps']:.1f} | {r['caught_clicks']:.1f} | "
                     f"{r['mc_unknown']} of {r['mc']} | {r['mc_usual']} | {r['mc_bad']} |")
    Path(rep, "dead_seed.md").write_text("\n".join(lines) + "\n")
    Path(rep, "dead_seed.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
