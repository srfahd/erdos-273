"""Repair empty projected cells without changing the three address prices."""
from collections import Counter
import json
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import grid
else:
    import grid
here=Path(__file__).resolve().parent


def run(export):
    table=grid.support()
    text=json.loads((here.parent/"batch420DV"/"vectors.json").read_text())
    labels=text["labels"]
    assert len(labels)==544 and len(text["vectors"])==12
    replacements=Counter()
    for tag,vals in text["vectors"].items():
        old=dict(zip(labels,vals,strict=True))
        new={}
        changed=[]
        for n,r in old.items():
            g=gcd(n,144)
            assert type(r) is int and 0<=r<g
            options={t%g for t in grid.live}
            if n in table:options&=table[n][1]
            if r in options:
                new[n]=r
                continue
            assert r%2 and n not in (112,126,270,280,336,420,462)
            same={x for x in options if (x-r)%gcd(6,n)==0}
            assert same,(tag,n,r,options)
            # Keep five pure labels on five different projections.
            preferred={432:71,576:23,1152:59,1296:107,2592:143}
            new[n]=preferred.get(n,min(same))
            assert new[n] in same
            if n in table:changed.append(n)
            replacements[n]+=1
        assert {432,576,1008,1152,1296,2016,2160,2592}<=set(changed)
        assert not (new[198]%6==5 and new[396]%12==3)
        text["vectors"][tag]=[new[n] for n in labels]
        if not export:
            print(tag,sum(new[n]!=old[n] for n in old),len(changed),*changed)
    if export:print(json.dumps(text,separators=(",",":")))
    else:
        print("repaired",sum(replacements.values()),"distinct",len(replacements))
        print("PASS")


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--export"])
    run(sys.argv[1:]==["--export"])
