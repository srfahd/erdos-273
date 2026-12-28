"""Exact check and disjointness of prefixes for 389 at (10,6)."""

import gzip, json, itertools, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, update
from high389 import prices

if not __debug__:
    raise RuntimeError("Enable assertions")
core.K, core.E = prices.table(update, core)
R = Replay(10, 6)
seq = (30, 42, 22, 60, 66, 70, 88)
opts = ("035", "0135", "03", "0135", "0135", "03", "03")
paths = {"".join(row) for row in itertools.product(*opts)}
covered = set()
cert = json.load(gzip.open(here / "paths.gz"))
extra = json.load(gzip.open(here / "extra.gz"))
assert cert.keys().isdisjoint(extra)
cert.update(extra)
floors = []
print("prefix tests H floor covered")
for path, rows in sorted(cert.items()):
    assert len(path) <= len(seq) and all(c in options for c, options in zip(path, opts))
    matches = {p for p in paths if p.startswith(path)}
    assert matches and not (covered & matches)
    covered.update(matches)
    tests, shapes, floor = R.test(
        rows, {10: 0, 28: 0, 40: 0, **dict(zip(seq, map(int, path)))}
    )
    print(path, tests, shapes, floor, len(matches), flush=True)
    floors.append(floor)
print(
    "prefixes",
    len(cert),
    "minimum",
    min(floors),
    "states",
    len(covered),
    "of",
    len(paths),
    "left",
    len(paths - covered),
)
for w in paths - covered:
    assert w[0] == "0" and w[1] in "01" and w[3] in "01"
    if w[1] == "0":
        assert w[5] == "0"
print("PASS")
