"""Combine the six extra candidates for subsequent verification."""

from pathlib import Path
import gzip, json, sys

directory = Path(sys.argv[1])
pieces = [json.load(gzip.open(directory / f"{m}.gz")) for m in (25, 29, 37, 41, 45, 61)]
data = json.dumps(pieces, separators=(",", ":")).encode()
(directory / "extra.json.gz").write_bytes(gzip.compress(data, mtime=0))
