"""Audit the index of the 35 geometries for 0101100 in both exact replays.

This script checks case coverage and signs. The numerical and theoretical
certificates are verified separately in each cited directory.
"""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from loss0100.confirm import key

positions = 0,1,3,5
orient = tuple(f"{i:03b}" for i in range(7))
abc = tuple("111"+c for c in "ABC")
q = ("S","H1","H3","Q0","Q1","Q2","Q3")
lost = ("00","01","0S","10","11","1S","330","550","331D","331T","551D","551T")
bo = ("331B","331O","551B","551O")
wide = ("333D","335T","335D")


def classify(a,b,c,r,s,p):
    if b<2:
        t = str(b)+(str(c) if c<2 else "S")
    elif a<2:
        t = "LSX"
    elif a!=b:
        t = f"{a}{b}X"
    else:
        t = f"{a}{b}{c}"
        if c:
            t += "B" if r!=8-a else "O" if s!=8-a else "T" if p else "D"
    assert (key(a,b,c,r,s,p) or str(a)*3+("T" if p else "D"))==t
    return t


counts = Counter(classify(*x,p) for x in product(positions,repeat=5) for p in (0,3))
assert sum(counts.values())==2048 and len(counts)==35
starts = [(t,0,0) for t in orient]+[(t,i,0) for i,t in enumerate(abc,1)]
early = starts+[("S",b,0) for b in (4,5)]+[("L",b,j) for b in (4,5) for j in range(3)]
full = [("a"+t,b,j) for t,b,j in early]+[("b"+t,4,0) for t in q]


def verify(mode):
    rows = 0
    done = set()

    def cases(folder,expected,extract=lambda r:(r[0],),exclude=()):
        nonlocal rows
        lines = (root/folder/(mode+".txt")).read_text().splitlines()[1:]
        actual = []
        for line in lines:
            r = line.split()
            if r[0] in exclude:
                continue
            assert int(r[-1])>0,(folder,r)
            actual.append(extract(r))
        assert Counter(actual)==Counter(expected),folder
        rows += len(actual)

    def close(folder,cuts):
        assert done.isdisjoint(cuts) and set(cuts)<=counts.keys()
        done.update(cuts)
        if mode=="fast":
            print(folder,sorted(cuts),sum(counts[c] for c in cuts))

    def single(folder,labels):
        cases(folder,[(t,) for t in labels])

    full_width = set(counts)-set(lost)-set(bo)
    assert len(full_width)==19
    digits = (*orient,*abc,"111D","111E")
    cases("unionPortfolio",product(digits,full_width),lambda r:tuple(r[:2]))
    cases("unionLossR1",product(digits,lost+bo),lambda r:tuple(r[:2]))
    assert rows==420

    xe = ("G","A","B","X0","X2","X3")
    single("finishNG",xe)
    single("finish555T",(*xe,"X1"))
    close("finish555T",("555T",))
    legacy = lambda r:(r[0],int(r[1]),int(r[2]))
    cases("common555D",early,legacy,("R",))
    single("finish555D",q)
    close("finish555D",("555D",))
    single("finishX",(*orient,"111"))
    close("finishX",("LSX",))
    for folder,cuts in (
        ("near555D",("553D","553T")),
        ("fourB",("333B","335B","553B","555B")),
        ("fourO",("333O","335O","553O","555O")),
        ("finishOppositeX",("35X","53X"))
    ):
        def read(r):
            t,c = r[:2]
            if folder=="finishOppositeX":
                c,t = t,c
            return c,t,int(r[2]),int(r[3])
        cases(folder,[(c,*v) for c in cuts for v in full],read)
        close(folder,cuts)

    single("aheadWide",(*orient[:-1],"111A","111B","S"))
    cases("expand333T",[("a110",0,0),("a111C",3,0),("bS",4,0)]+
          [("aL",b,j) for b in (4,5) for j in range(3)],legacy,("bQ0","bQ3"))
    slots = ("S","0","1","2","3","4")
    single("octQ0",("S",)+tuple("Q"+t for t in slots[1:]))
    single("end333T",("H1","H3","Q1","Q3")+tuple("Q2"+t for t in slots))
    close("end333T",("333T",))

    preR = [(t,0) for t in (*orient,*abc,"S","L")]+[("L",1)]
    cases("ahead3",[(c,*v) for c in wide for v in preR],
          lambda r:(r[2],r[0],int(r[1])))
    cases("endWide",product(wide,q),lambda r:tuple(r[:2]))
    close("endWide",wide)
    side = (*orient,*abc,"S","L0","L1","L2",*("b"+t for t in q))
    for folder,cuts in (("lostBO",bo),("lostRest",lost)):
        cases(folder,product(cuts,side),lambda r:tuple(r[:2]))
        close(folder,cuts)
    assert done==set(counts)
    print(mode,"index rows",rows,"geometries",len(done),"placements",sum(counts.values()))


for mode in ("fast","signed"):
    verify(mode)
print("PASS")
