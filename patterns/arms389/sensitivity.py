"""Read the --relax transcript, then take the worst margin over leaves and placements."""

import json
from pathlib import Path
from math import gcd
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

manifest = Path(__file__).with_name("manifest.txt")
seen = {}
for line in manifest.read_text().splitlines():
    name, s, at, *_ = line.split()
    header = input().split()
    assert header[:2] == [name, s] and header[-2] == "margin" and int(header[-1]) > 0
    prefix, data = input().split(maxsplit=1)
    assert prefix == "relax"
    prices = json.loads(data)
    assert len(prices) == 11
    for m, margins in prices.items():
        assert len(margins) == gcd(48, int(m)) and int(header[-1]) in margins
        seen.setdefault((int(s), int(at), int(m)), []).extend(
            (v, name, j) for j, v in enumerate(margins)
        )
assert input() == "PASS" and not sys.stdin.read().strip()
print("side,region162,modulus,minimum,leaf,residue")
for key, data in sorted(seen.items()):
    print(*key, *min(data), sep=",")
