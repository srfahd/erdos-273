"""Lower bound for the number of Cartesian products in the UWU screen."""
import json
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

rows = json.loads(Path(__file__).with_name("cuts.json").read_text())["UWU"]
axes = ["112", "180", "240", "280", "336", "352", "396", "420"]
assert all(list(r["gain"]) == axes for r in rows)
points = [(0,0,0,0,4,2,5,4), (0,0,0,6,4,1,4,0),
          (6,0,0,0,4,2,4,4), (6,0,0,0,4,1,5,0)]


def maximum(row, x, y):
    return row["base"] + sum(max(row["gain"][k][str(a)], row["gain"][k][str(b)])
                             for k, a, b in zip(axes, x, y, strict=True))


assert all(maximum(r, x, x) <= 0 for x in points for r in rows)
spare, = (r for r in rows if r["source"] == "spare")
for i, j in combinations(range(len(points)), 2):
    margin = maximum(spare, points[i], points[j])
    assert margin > 0
    print(i+1, j+1, margin)
print("PASS")
