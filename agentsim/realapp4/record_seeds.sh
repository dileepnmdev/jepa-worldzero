#!/bin/bash
# Run 89: record Wagtail admin seeds as agentsim/realapp3/record_seeds.sh does for Django: rebuild the site and restart
# the server before each seed, count server errors (must be 0), convert to npz, delete PNGs.
# Usage: bash agentsim/realapp4/record_seeds.sh 90 [91 ...]; PATIENCE=0.6 for a patient agent; ORDER=interleave mixes normal and fault sessions in time (run 90); N=16 for a smoke test
# (N/2 normal + N/2 trap sessions, written to OUT_PREFIX, default runs/agent_raw_wt). Server log: runs/realapp4/server_SEED.log
cd "$(dirname "$0")/../.."
[ -f /home/user/.venv/bin/activate ] && source /home/user/.venv/bin/activate
N=${N:-240}; P=${OUT_PREFIX:-runs/agent_raw_wt}
for s in "$@"; do
  pkill -f "runserver 127.0.0.1:8980"; sleep 1
  runs/realapp4/venv/bin/python agentsim/realapp4/make_site.py runs/realapp4/site | tail -1
  (nohup runs/realapp4/venv/bin/python runs/realapp4/site/manage.py runserver 127.0.0.1:8980 --noreload > runs/realapp4/server_$s.log 2>&1 &)
  sleep 4
  node agentsim/realapp4/record_wt.js --out $P$s --clean $((N / 2)) --trap $((N / 2)) --seed $s --workers 8 ${PATIENCE:+--patience $PATIENCE} ${ORDER:+--order $ORDER} ${XY:+--xy $XY} | tail -1
  echo "seed $s server 500s: $(grep -c '" 500 ' runs/realapp4/server_$s.log) of POSTs $(grep -c 'POST /admin/pages' runs/realapp4/server_$s.log)"
  if [ "$N" = 240 ]; then
    python agentsim/to_npz.py $P$s runs/agent_npz_wt$s | tail -1
    find $P$s -name "*.png" -delete
  fi
done
pkill -f "runserver 127.0.0.1:8980"
