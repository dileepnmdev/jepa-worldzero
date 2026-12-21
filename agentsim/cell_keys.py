"""Run 101 (BACKLOG item 2, "buttons without ids", pre-registered in commit 8969444): real computer-use agents report
where they clicked, not which element. Rewrite every click/type action's `sel` to the 64x64-px cell of its screen
position (`xy`, logged by record_wt.js since run 101; no `xy` -> sel None), in warm-up and test alike, and score the
default detector both ways (protocol of fa_fix_score.py).

    PYTHONPATH=.:agentsim python agentsim/cell_keys.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import fa_fix_score
from fine_change import load

CELL = 64


def to_cells(eps, carry=False, cell=(CELL, CELL)):
    """carry (run 103): a click/type whose element could not be located (no xy) is put where the same session last saw
    that element, as an agent retrying at the same spot would click; the name is used only for this emulation.
    cell (run 105): cell width and height in screen px (default 64x64; the "scaled" row uses 1/8 of each screen side)."""
    out = []
    for e in eps:
        e2 = dict(e)
        e2["log"] = copy.deepcopy(e["log"])
        seen = {}
        for a in e2["log"]:
            if a.get("kind") in ("click", "type"):
                xy = a.get("xy")
                if xy:
                    seen[a.get("sel")] = xy
                elif carry:
                    xy = seen.get(a.get("sel"))
                a["sel"] = f"cell{int(xy[0] // cell[0])},{int(xy[1] // cell[1])}" if xy else None
        out.append(e2)
    return out


def main(out_dir, *specs):
    fa_fix_score.VARIANTS = {"default": {}}
    out, lines = {}, ["# Buttons without ids: rules keyed by screen position (64-px cells) vs element names (run 101)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        meta = json.loads((Path(paths.split(":")[1]) / "ep_0000" / "meta.json").read_text())
        W, H = meta.get("width", 512), meta.get("height", 512)
        n = sum(a.get("kind") == "click" for e in eps for a in e["log"])
        nxy = sum(a.get("kind") == "click" and "xy" in a for e in eps for a in e["log"])
        res = {"by name": fa_fix_score.score(eps)["default"], "by position": fa_fix_score.score(to_cells(eps))["default"],
               "by position, retry at last seen spot": fa_fix_score.score(to_cells(eps, carry=True))["default"],
               "by position, retry, cells 1/8 of screen": fa_fix_score.score(to_cells(eps, carry=True, cell=(W / 8, H / 8)))["default"],
               "clicks": n, "clicks_with_xy": nxy, "screen": [W, H]}
        out[name] = res
        faults = list(res["by name"]["per_trap"])
        lines += [f"## {name} ({nxy} of {n} clicks have a position; screen {W}x{H})", "",
                  "| Keys | " + " | ".join(faults) + " | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons |",
                  "|" + "---|" * (len(faults) + 6)]
        for k in ("by name", "by position", "by position, retry at last seen spot", "by position, retry, cells 1/8 of screen"):
            x = res[k]
            lines.append(f"| {k} | " + " | ".join(f"{100 * x['per_trap'][f]:.1f}%" for f in faults) +
                         f" | **{100 * x['recall_all']:.2f}%** | {100 * x['precision']:.1f}% | "
                         f"{x['false_alarms_per_100_steps']:.2f} | {x['median_delay_steps']} | {x['buttons_rule4']} |")
        lines.append("")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "cell_keys.md").write_text("\n".join(lines))
    (o / "cell_keys.json").write_text(json.dumps(out, indent=1, default=str))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
