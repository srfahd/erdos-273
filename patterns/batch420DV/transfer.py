"""Reindex the old inequalities and check every residual against the new ones."""
from itertools import product
from pathlib import Path
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch111 import screen

def run(previous,current):
    old=json.loads(previous.read_text())
    new=json.loads(current.read_text())
    assert list(new)==list(old)
    axis="quarter280-eighth336"
    joint=axis+"/420/462"
    totals=[0,0,0]
    comparisons=0
    print("case total old-residual new-residual")
    for tag in old:
        lifted=[]
        for a,b in zip(old[tag],new[tag],strict=True):
            assert a["source"]==b["source"]
            keep={m:v for m,v in a["gain"].items() if m not in (axis,"420","462")}
            assert list(b["gain"])==[*keep,joint]
            for k,vals in keep.items():
                assert list(b["gain"][k].items())==list(vals.items())
            gains={}
            for u,r,h in product(*(a["gain"][k] for k in (axis,"420","462"))):
                key=f"{u}/{r}/{h}"
                gains[key]=a["gain"][axis][u]+a["gain"]["420"][r]+a["gain"]["462"][h]
                assert a["base"]+gains[key]<=b["base"]+b["gain"][joint][key]
                comparisons+=1
            assert list(gains)==list(b["gain"][joint])
            assert len(gains)==54
            lifted.append(dict(base=a["base"],gain=keep|{joint:gains}))
        orig=screen.matrix(old[tag])
        before=screen.matrix(lifted)
        after=screen.matrix(new[tag])
        size=screen.split(before)[2]
        assert screen.split(before)==screen.split(after)
        assert size==screen.split(orig)[2]
        x=list(screen.bitsets(before))[-1]
        y=list(screen.bitsets(after))[-1]
        assert all((i&j)==j for i,j in zip(x,y,strict=True))
        left=sum(v.bit_count() for v in x)
        assert left==sum(v.bit_count() for v in list(screen.bitsets(orig))[-1])
        values=[size,left,sum(v.bit_count() for v in y)]
        totals=[u+v for u,v in zip(totals,values)]
        print(tag,*values)
    print("total",*totals)
    print("pointwise comparisons",comparisons)

def compare_modes(fast,signed):
    left,right=[json.loads(path.read_text()) for path in (fast,signed)]
    assert list(left)==list(right)
    changes=0
    size=0
    print('case list axis value fast signed')
    for tag in left:
        for a,b in zip(left[tag],right[tag],strict=True):
            assert (a['source'],a['base'])==(b['source'],b['base'])
            assert list(a['gain'])==list(b['gain'])
            for axis,row in a['gain'].items():
                assert list(row)==list(b['gain'][axis])
                for name,val in row.items():
                    new=b['gain'][axis][name]
                    if new==val:continue
                    assert new==val+1
                    changes+=1
                    print(tag,a["source"],axis,name,val,new)
        first=screen.matrix(left[tag])
        second=screen.matrix(right[tag])
        assert list(screen.bitsets(first))==list(screen.bitsets(second))
        size+=screen.split(first)[2]
    print('differences',changes,'identical first matches',size)

if __name__=="__main__":
    assert len(sys.argv) in (1,2)
    fast=here/"cuts.json"
    run(here.parent/"batchSmallDV"/"cuts.json",fast)
    if len(sys.argv)>1:compare_modes(fast,Path(sys.argv[1]))
    print("PASS")
