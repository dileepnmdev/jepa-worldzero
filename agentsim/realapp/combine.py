"""Run 51: build a recording in which some sessions are replaced by re-recorded ones (same session numbers).

Non-replaced sessions are symlinked (npz) / copied (meta.json), so it costs almost no disk.

Usage: python agentsim/realapp/combine.py BASE_NPZ BASE_RAW NEW_NPZ NEW_RAW OUT_DIR   -> OUT_DIR/npz, OUT_DIR/raw
"""
import shutil
import sys
from pathlib import Path

base_npz, base_raw, new_npz, new_raw, out = map(Path, sys.argv[1:6])
if out.exists():
    shutil.rmtree(out)
(out / "npz").mkdir(parents=True)
(out / "raw").mkdir()
n_new = 0
for f in sorted(base_npz.glob("ep_*.npz")):
    nf = new_npz / f.name
    if nf.exists():
        shutil.copy(nf, out / "npz" / f.name)
        n_new += 1
    else:
        (out / "npz" / f.name).symlink_to(f.resolve())
    src = new_raw / f.stem if (new_raw / f.stem).exists() else base_raw / f.stem
    (out / "raw" / f.stem).mkdir()
    shutil.copy(src / "meta.json", out / "raw" / f.stem / "meta.json")
print(f"{out}: {len(list((out / 'npz').glob('ep_*.npz')))} sessions, {n_new} replaced")
