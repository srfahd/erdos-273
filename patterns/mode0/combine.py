"""Combine the sixteen candidates for subsequent verification."""
from pathlib import Path
import gzip, json, sys

directory = Path(sys.argv[1])
pieces = [json.load(gzip.open(directory / f"{m}.gz")) for m in range(16)]
data = json.dumps(pieces, separators=(",", ":")).encode()
(directory / "cert.json.gz").write_bytes(gzip.compress(data, mtime=0))
