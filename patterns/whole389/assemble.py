"""Merge the selected positive proposals after the searches."""

import gzip
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
root = Path(sys.argv[1])
sources = {}
certs = {}
for line in (here / "sources.txt").read_text().splitlines():
    word, batch = line.split()
    if batch not in sources:
        sources[batch] = json.load(gzip.open(root / f"batch_{batch}.gz"))
    assert word not in certs and word in sources[batch]
    certs[word] = sources[batch][word]
(root / "whole.gz").write_bytes(gzip.compress(json.dumps(certs).encode(), mtime=0))
print("words", len(certs))
