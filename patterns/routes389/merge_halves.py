"""Assemble the half proposals without changing their multipliers."""

from pathlib import Path
import gzip, json, sys

root = Path(sys.argv[1])
out = {}
for word in ("0100130", "0100133", "0101130"):
    data = json.load(gzip.open(root / word / "two.gz"))
    for name, records in data.items():
        assert name.startswith(word + "-") and name not in out
        out[name] = records
with gzip.open(root / "split.gz", "wt") as f:
    json.dump(out, f)
