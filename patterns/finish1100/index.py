"""Exhaustion of the 35 geometries for word 0101100. No floating-point tests."""

from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent.parent

# Replay the previous 15-case index including the common-digit theorem.
with redirect_stdout(StringIO()):
    prior = runpy.run_path(str(root/"finishOppositeX"/"index.py"))
counts,full,seen = (prior[k] for k in ("counts","full","seen"))
assert len(seen)==15 and sum(counts[g] for g in seen)==892
assert len(full)==19 and len(counts)==35 and sum(counts.values())==2048
print("previous",len(seen),sum(counts[g] for g in seen))
print("common digit",len(counts),"geometries",12*len(counts),"comparisons in each mode")

three = {"333D","335T","335D"}
bo = {"331B","551B","331O","551O"}
rest = set("00 01 0S 10 11 1S 330 550 331D 331T 551D 551T".split())
additions = {"end333T":{"333T"},"endWide":three,"lostBO":bo,"lostRest":rest}
for folder,cuts in additions.items():
    assert not cuts & seen and cuts<=set(counts)
    assert (cuts<=full if folder.startswith("end") else not cuts & full)
    seen.update(cuts)
    print(folder,len(cuts),sum(counts[g] for g in cuts),*sorted(cuts))
assert seen==set(counts)

bits = {f"{i:03b}" for i in range(7)}
early = bits | {"111A","111B","111C","S"}
late = {"S","H1","H3","Q0","Q1","Q2","Q3"}
loss = early | {"L0","L1","L2"} | {"b"+t for t in late}
assert len(loss)==21

def selected(folder,mode):
    rows = prior["rows"](folder,mode)
    if folder=="expand333T":
        # The two old failed trials at bQ0 and bQ3 are not proof rows.
        rows = [r for r in rows if r[0] not in ("bQ0","bQ3")]
    assert rows and all(int(r[-1])>0 for r in rows)
    return rows

def verify(mode):
    rows = {}
    def same(folder,keys,indices,test_column):
        data = selected(folder,mode)
        assert Counter(tuple(r[i] for i in indices) for r in data)==Counter(keys)
        rows[folder] = (len(data),sum(int(r[test_column]) for r in data),
                        min(int(r[-1]) for r in data))

    old = {("a110","0","0"),("a111C","3","0"),("bS","4","0")}
    old.update(product(["aL"],["4","5"],["0","1","2"]))
    same("expand333T",old,(0,1,2),3)
    same("aheadWide",product(early-{"110","111C"}),(0,),1)
    slots = set("S01234")
    same("octQ0",product({"S"}|{"Q"+s for s in slots-{"S"}}),(0,),1)
    last = (late-{"S","Q0","Q2"}) | {"Q2"+s for s in slots}
    same("end333T",product(last),(0,),1)
    pre = {(k,"0") for k in early} | {("L","0"),("L","1")}
    same("ahead3",((k,n,c) for k,n in pre for c in three),(0,1,2),3)
    same("endWide",product(three,late),(0,1),2)
    same("lostBO",product(bo,loss),(0,1),2)
    same("lostRest",product(rest,loss),(0,1),2)
    assert sum(n for n,_,_ in rows.values())==430
    assert min(v[2] for v in rows.values())>0
    print(mode,"comparisons tests minimum")
    for folder,result in rows.items():
        print(folder,*result)
    print(mode,"total",sum(n for n,_,_ in rows.values()),sum(m for _,m,_ in rows.values()))
    return {f:v[:2] for f,v in rows.items()}

assert verify("fast")==verify("signed")
print("excluded",len(seen),sum(counts[g] for g in seen))
print("remaining",len(set(counts)-seen))
print("PASS")
