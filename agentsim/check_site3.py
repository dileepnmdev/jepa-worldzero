"""Sanity check of a site3 recording (run 44): do normal sessions finish tasks without clicks that do nothing, does every
trap session get a stuck label, and how often do the new site3 behaviours occur (paging, filters, ZIP errors fixed)?

Usage: python agentsim/check_site3.py runs/agent_raw_s3r50 reports/agent-site3
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path


def summarise(raw: Path) -> dict:
    out = {"normal": collections.Counter(), "trap": collections.Counter(), "finished_tasks": collections.Counter(),
           "trap_types": collections.Counter()}
    for d in sorted(raw.glob("ep_*")):
        m = json.loads((d / "meta.json").read_text())
        log, kind = m["log"], "normal" if m["trap"] == "none" else "trap"
        c = out[kind]
        c["sessions"] += 1
        c["with_stuck_label"] += bool(m["labels"])
        clicks = [l for l in log[1:] if l["kind"] == "click"]
        c["clicks"] += len(clicks)
        c["clicks_with_no_effect"] += sum(not l["progressed"] for l in clicks)
        c["next_page_clicks"] += sum(l["sel"] == "#next-page" for l in clicks)
        c["filter_applies"] += sum(l["sel"] == "#apply" for l in clicks)
        c["move_clicks"] += sum(str(l["sel"]).startswith(("#up-", "#down-")) for l in clicks)
        c["quantity_clicks"] += sum(str(l["sel"]).startswith(("#inc-", "#dec-")) for l in clicks)
        c["zip_errors_shown"] += sum(l["kind"] == "click" and l["sel"] == "#place" and "checkout.html" in l["url"] for l in log[1:])
        fin = [log[i]["url"].split("task=")[1] for i in range(1, len(log))
               if "done.html?task=" in log[i]["url"] and "done.html" not in log[i - 1]["url"]]
        c["tasks_finished"] += len(fin)
        if kind == "normal":
            out["finished_tasks"].update(fin)
            c["sessions_finishing_no_task"] += not fin
        else:
            out["trap_types"][m["trap"]] += 1
    return {k: dict(v) for k, v in out.items()}


def main() -> None:
    raw, rep = Path(sys.argv[1]), Path(sys.argv[2])
    res = summarise(raw)
    rep.mkdir(parents=True, exist_ok=True)
    (rep / f"check_{raw.name}.json").write_text(json.dumps(res, indent=1, sort_keys=True))
    print(json.dumps(res, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
