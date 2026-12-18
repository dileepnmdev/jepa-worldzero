"""Run 65: build the TiddlyWiki test wiki (second real app) in runs/realapp2/wiki (not committed).

Needs `npm install tiddlywiki@5.4.1` in runs/realapp2 and `npx tiddlywiki wiki --init server` there first (see
docs/RESEARCH_PLAN.md). Writes 48 sample tiddlers (notes about cities, products and projects, with tags) and replaces
any earlier ones, so every recording starts from the same wiki.

Usage: python agentsim/realapp2/make_wiki.py runs/realapp2/wiki
"""
import random
import shutil
import sys
from pathlib import Path

TOPICS = {"City": ["Oslo", "Pune", "Lima", "Porto", "Kyoto", "Accra", "Quito", "Perth"],
          "Product": ["Lamp", "Kettle", "Desk", "Chair", "Mug", "Shelf", "Rug", "Clock"],
          "Project": ["Apollo", "Birch", "Cobalt", "Delta", "Ember", "Fjord", "Garnet", "Harbor"]}
WORDS = ("plan review budget team launch notes draft status meeting summary risk owner date update report list "
         "idea goal task issue design test result next step").split()


def main(wiki):
    d = Path(wiki) / "tiddlers"
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    r = random.Random(0)
    n = 0
    for tag, names in TOPICS.items():
        for name in names:
            for k in (1, 2):
                title = f"{name} {tag.lower()} note {k}"
                tags = f"{tag} {r.choice(['Open', 'Done', 'Waiting'])}"
                text = "\n\n".join(" ".join(r.choice(WORDS) for _ in range(r.randint(12, 30))).capitalize() + "."
                                   for _ in range(r.randint(2, 5)))
                (d / f"{title.replace(' ', '_')}.tid").write_text(f"title: {title}\ntags: {tags}\n\n{text}\n")
                n += 1
    (d / "$__DefaultTiddlers.tid").write_text("title: $:/DefaultTiddlers\n\n[[Oslo city note 1]]\n")
    (d / "$__SiteTitle.tid").write_text("title: $:/SiteTitle\n\nTeam notes\n")
    print(f"wrote {n} tiddlers to {d}")


if __name__ == "__main__":
    main(sys.argv[1])
