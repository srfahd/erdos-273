"""Two aggregate tests on eight placements, with one and four lists per domain."""
from itertools import combinations
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

weights = {240:15, 250:17, 270:21, 280:19, 330:7, 336:9, 378:11, 600:6}
fail = {m: ("*",) for m in weights}
fail[250] = ("1",)
fail[378] = ("*", "0")
den = 33
compact = {240:5, 250:7, 270:8, 280:8, 330:3, 336:4, 378:5, 600:2}


def score(subset, row):
    return row["base"] + sum(min(row["gain"][str(m)][key] for key in fail[m])
                             for m in subset)



def survives(rows, subset):
    # Choose one tuple minimizing the first list, then test every list
    # at this same complete tuple. There is no claim of optimality.
    chosen = {}
    for key, g in rows[0]["gain"].items():
        m = int(key)
        options = [v for v in g if m not in fail or (v in fail[m]) == (m in subset)]
        chosen[key] = min(options, key=lambda v: (g[v],v))
    return all(r["base"] + sum(r["gain"][k][v] for k,v in chosen.items()) <= 0
               for r in rows)


def run(table):
    assert set(table)=={f"111-{a}-{q}" for a in ("012","013") for q in "0123"
                        if (a,q)!=("012","2")}
    floors={m:[] for m in weights}
    for domain,rows in table.items():
        assert len(rows)==4 and all(len(r["gain"])==14 for r in rows)
        row=rows[0]
        assert row["source"]==domain and row["base"]<=0
        target=1-row["base"]
        costs=[]
        for m,w in weights.items():
            value=min(row["gain"][str(m)][key] for key in fail[m])
            assert den*value>=w*target
            floors[m].append(den*value//target)
            costs.append(value)
        print(domain,target,*costs)
    print("minimum scaled savings",*(min(floors[m]) for m in weights))
    for group,n in [(tuple(weights),4),((240,250,270,280,330,378),3),
                    ((240,250,270,280,336,378),3)]:
        minimum=min(sum(weights[m] for m in subset) for subset in combinations(group,n))
        assert minimum>=den
        print("minimum for",n,"failures in",*group,"is",minimum)
    assert compact.keys() == weights.keys()
    proved, other = [], []
    for k in range(9):
        for subset in combinations(weights,k):
            gap = min(max(score(subset,row) for row in rows) for rows in table.values())
            charge = sum(compact[m] for m in subset)
            assert (charge >= 13) == (gap > 0)
            if charge >= 13:
                proved.append(gap)
            else:
                assert any(survives(rows,subset) for rows in table.values())
                other.append(gap)
                assert k <= 3
                if 270 in subset or 280 in subset:
                    assert k <= 2 and not ({240,250,378} & set(subset))
                    assert not {270,280}.issubset(subset)
    assert len(proved)+len(other) == 256
    print("weight >= 13",len(proved),"minimum",min(proved))
    print("weight <= 12",len(other),"maximum",max(other))
    print("patterns with an undecided full tuple",len(other))
    print("PASS")


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("cuts.json")
    run(json.loads(path.read_text()))
