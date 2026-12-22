#!/bin/bash
# Run 106: record TiddlyWiki seeds as run 70 did (rebuild the wiki, fresh server, record, convert, delete PNGs).
# Usage: bash agentsim/realapp2/record_seeds.sh 98 [99 ...]. Server log: runs/realapp2/server_SEED.log
cd "$(dirname "$0")/../.."
[ -f /home/user/.venv/bin/activate ] && source /home/user/.venv/bin/activate
for s in "$@"; do
  pkill -f "^node .*tiddlywiki wiki --listen port=8960"; sleep 1
  python agentsim/realapp2/make_wiki.py runs/realapp2/wiki | tail -1
  (cd runs/realapp2 && nohup npx tiddlywiki wiki --listen port=8960 > server_$s.log 2>&1 &)
  for w in $(seq 1 40); do curl -s -o /dev/null http://127.0.0.1:8960/ && break; sleep 0.5; done
  node agentsim/realapp2/record_tw.js --out runs/agent_raw_tw$s --clean 120 --trap 120 --seed $s --workers 8 ${XY:+--xy $XY} | tail -1
  python agentsim/to_npz.py runs/agent_raw_tw$s runs/agent_npz_tw$s | tail -1
  find runs/agent_raw_tw$s -name "*.png" -delete
done
pkill -f "^node .*tiddlywiki wiki --listen port=8960"; pkill -f "^npm exec tiddlywiki"  # run 106: match only the server, never this script
exit 0
