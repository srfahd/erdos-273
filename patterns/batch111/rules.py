"""Sufficient conditions holding in every parent, with unmentioned axes free."""
from itertools import product, combinations
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def rules(data, limit=3):
    domains = list(data.values())
    first = domains[0][0]["gain"]
    assert all(r["gain"].keys() == first.keys() and
               all(g.keys() == first[m].keys() and min(g.values()) >= 0
                   for m,g in r["gain"].items()) for rows in domains for r in rows)
    found = set()
    for size in range(1,limit+1):
        for axes in combinations(first,size):
            for values in product(*(first[m] for m in axes)):
                condition = tuple(zip(axes,values))
                if any(set(p).issubset(condition) for p in found):
                    continue
                floor = min(max(r["base"] + sum(r["gain"][m][k] for m,k in condition)
                                for r in rows) for rows in domains)
                if floor > 0:
                    found.add(condition)
                    yield condition,floor


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("cuts.json")
    data = json.loads(path.read_text())
    counts = [0]*4
    for condition,value in rules(data):
        counts[len(condition)] += 1
        print(*(m+"="+k for m,k in condition),value)
    print("singles pairs triples",*counts[1:])
