"""Index the nominal assignments and the two exact sets of comparison tables.

This checks the geometry partition and the indices of the published tables.
The local proof directories verify the inequalities and their premises.
"""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from agree.confirm import cuts, domain, key, regions


def geometry(a,b,c,u,v,p):
    if b<2:
        code = str(b)+("S" if c>=2 else str(c))
    elif a<2:
        code = "LSX"
    elif a!=b:
        code = f"{a}{b}X"
    else:
        suffix = ("" if c==0 else "B" if u!=8-a else "O" if v!=8-a
                  else "T" if p else "D")
        code = f"{a}{b}{c}"+suffix
    assert code==(key(a,b,c,u,v,p) or str(a)*3+("T" if p else "D"))
    return code


def rows(folder, mode):
    data = (root/folder/(mode+".txt")).read_text().splitlines()[1:]
    return [s.split() for s in data]


counts = Counter(geometry(*args,p) for args in product(regions,repeat=5) for p in (0,3))
assert set(counts)==cuts() and sum(counts.values())==2048
full = {c for c in counts if all(domain(c)[z][0]==((128,)*81,5) for z in (0,1))}
assert len(full)==19
all_tags = {f"{i:03b}" for i in range(7)} | {"111"+s for s in "ABCDE"}
closed = {
    "finish555T":{"555T"}, "finish555D":{"555D"}, "near555D":{"553D","553T"},
    "fourB":{"333B","335B","553B","555B"}, "fourO":{"333O","335O","553O","555O"},
    "finishX":{"LSX"}, "finishOppositeX":{"35X","53X"}
}
seen = set()
for folder,names in closed.items():
    assert not seen.intersection(names) and names<=full
    seen.update(names)
    assert (root/folder/"README.md").is_file()
    print(folder,*sorted(names),sum(counts[c] for c in names))
for mode in ("fast","signed"):
    pairs = []
    for folder,subset in (("unionPortfolio",full),("unionLossR1",set(counts)-full)):
        data = rows(folder,mode)
        assert all(r[1] in subset and int(r[-1])>0 for r in data)
        pairs.extend((r[0],r[1]) for r in data)
    assert Counter(pairs)==Counter(product(all_tags,counts))
    for folder,names in closed.items():
        data = rows(folder,mode)
        assert all(int(r[-1])>0 for r in data)
        if len(names)==1:
            assert len(data)=={"finish555T":7,"finish555D":7,"finishX":8}[folder]
            continue
        i = 0 if folder=="finishOppositeX" else 1
        assert Counter(r[i] for r in data)==Counter({c:25 for c in names})
        assert len({tuple(r[:4]) for r in data})==25*len(names)
    print(mode,"common digit checks",len(pairs))
left = set(counts)-seen
assert full-seen=={"333D","333T","335D","335T"}
print("excluded",len(seen),sum(counts[c] for c in seen))
print("remaining",len(left),sum(counts[c] for c in left))
print("remaining full",*sorted(full-seen))
print("remaining with lost rows",*sorted(left-full))
print("PASS")
