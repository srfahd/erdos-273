"""Combine the prefix certificates as specified by origin.txt."""

import gzip, json, sys
from pathlib import Path

root = Path(sys.argv[1])
extra = "--extra" in sys.argv[2:]
origin = Path(__file__).with_name("sources.txt" if extra else "origin.txt")
out = {}
for line in origin.read_text().splitlines():
    path, source, key = line.split()
    assert path not in out
    out[path] = json.load(gzip.open(root / f"small_{source}.gz"))[key]
with gzip.open(root / ("extra.gz" if extra else "paths.gz"), "wt") as f:
    json.dump(out, f)
