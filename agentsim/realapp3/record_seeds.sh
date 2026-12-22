#!/bin/bash
# Run 74: record Django admin seeds the way runs 73-74 did: rebuild the site and restart the server before each seed,
# count server errors (must be 0), convert to npz, delete PNGs. Usage: bash agentsim/realapp3/record_seeds.sh 75 [76 ...]
# THEME=dark bash agentsim/realapp3/record_seeds.sh 76 records in dark mode (run 75); ZOOM=1.25 at 125% zoom (run 78); SIZE=768x512 (run 80); START=random (run 80, slice 2); LINGER=3 (run 82); PATIENCE=0.6 (run 84).
# Server log per seed: runs/realapp3/server_SEED.log
cd "$(dirname "$0")/../.."
[ -f /home/user/.venv/bin/activate ] && source /home/user/.venv/bin/activate
for s in "$@"; do
  pkill -f "runserver 127.0.0.1:8970"; sleep 1
  runs/realapp3/venv/bin/python agentsim/realapp3/make_site.py runs/realapp3/site | tail -1
  (nohup runs/realapp3/venv/bin/python runs/realapp3/site/manage.py runserver 127.0.0.1:8970 --noreload > runs/realapp3/server_$s.log 2>&1 &)
  sleep 3
  node agentsim/realapp3/record_dj.js --out runs/agent_raw_dj$s --clean 120 --trap 120 --seed $s --workers 8 ${THEME:+--theme $THEME} ${ZOOM:+--zoom $ZOOM} ${SIZE:+--size $SIZE} ${START:+--start $START} ${LINGER:+--linger $LINGER} ${PATIENCE:+--patience $PATIENCE} ${XY:+--xy $XY} | tail -1
  echo "seed $s server 500s: $(grep -c '" 500 ' runs/realapp3/server_$s.log) of POSTs $(grep -c 'POST /admin/shop' runs/realapp3/server_$s.log)"
  python agentsim/to_npz.py runs/agent_raw_dj$s runs/agent_npz_dj$s | tail -1
  find runs/agent_raw_dj$s -name "*.png" -delete
done
pkill -f "runserver 127.0.0.1:8970"
