"""Assign every joint placement to a positive comparison and check disjointness."""
from collections import defaultdict
from itertools import product
from math import prod
from pathlib import Path
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from batch111.screen import matrix, split, bitsets, narrow
from position180V.replay import table, groups


def blocks():
    # Keep every original choice in the axes. Only the names of the blocks
    # and the gains use normalized positions.
    bins=defaultdict(dict)
    for gap,x,y in product((0,2,3),range(0,8,2),range(0,8,2)):
        a="012" if gap==3 else "013"
        e=0 if gap==3 or x%4!=gap else 2
        i=e if y==x else e+4 if y%4==x%4 else 2-e
        bins[a,e][f"{gap}{x}{y}"]=str(i)
    assert set(bins)=={("012",0),("013",0),("013",2)}
    for (a,e),axis in sorted(bins.items()):
        assert len(axis)==16
        yield a,str(e),axis


def relation(c,r,s):
    if c!=r and c!=s and r!=s:return "C"
    if r==s:return "B"
    return "D"


def make(axis,tag):
    a,q,k=tag.split("-")
    d,h,e,w,kind,i,b=k
    assert (w,kind) in {("0","C"),("0","H"),("1","B"),("1","C"),("1","D")}
    assert (i!="9")==((w,kind)==("1","C"))
    gain={
        "gap-112-336":{x:int(i=="9" or i==y) for x,y in axis.items()},
        "352":{str(x):int((b=="3")==(x%8==6)) for x in range(33)},
        "digit":{x:int(x==d) for x in "DF"},
        "396-half":{x:int(x==w) for x in "01"},
        "270-180":{f"{y}{j}":int(int(h)==int(y%3!=j)) for y,j in product(range(9),range(3))},
        "126-198-396-378":{}
    }
    # The envelope maximizes over 378. Retain the complete ninth on the axis.
    for c,r,s,v in product(range(3),range(3),range(3),range(9)):
        x=relation(c,r,s)
        gain["126-198-396-378"][f"{c}{r}{s}{v}"]=int(kind==x or (kind=="H" and x!="C"))
    return dict(source=tag,base=1-len(gain),gain=gain)


def export():
    groups["leftJointV"]=168
    data=table("leftJointV","signed")
    assert data==table("leftJointV","fast")
    tags=[t for _,t in data]
    assert tags==(root/"leftJointV/cases.txt").read_text().split()
    out={}
    print("domain rows placements min-per-row max-per-row residual")
    for a,e,axis in blocks():
        key=a+"-e"+e
        cuts=[make(axis,t) for t in tags if t[:6]==a+"-3-" and t[8]==e]
        assert len(cuts)==56
        rows=matrix(cuts)
        assert rows==list(narrow(rows))
        _,width,n=split(rows)
        counts=[sum(map(int.bit_count,mask)) for mask in bitsets(rows)]
        assert counts[-1]==0 and n==13856832 and sum(counts)==n
        # A first hit has the full size of each Cartesian box iff no
        # earlier box took one of its members.
        assert counts[:-1]==[prod(sum(col) for col in values) for _,values in rows]
        assert min(counts[:-1])>0
        print(key,len(cuts),n,min(counts[:-1]),max(counts[:-1]),counts[-1])
        out[key]=cuts
    print("total",sum(len(c) for c in out.values()),len(out)*n)
    print("PASS")
    return out


if __name__=="__main__":
    result=export()
    if len(sys.argv)>1:
        assert len(sys.argv)==2
        Path(sys.argv[1]).write_text(json.dumps(result)+"\n")
