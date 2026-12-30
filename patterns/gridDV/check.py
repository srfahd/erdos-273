"""Restrict projected addresses and count survivors by integer score vectors."""
from collections import Counter
from itertools import product
from math import prod
import json
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import grid
else:
    import grid
here=Path(__file__).resolve().parent
axis=grid.axis
divisors={180:12,198:6,240:24,396:12,400:8,448:8,600:6,630:6}


def restrict(rows,live,exchange):
    direct={str(n):set(map(str,(t%d for t in live[n][1]))) for n,d in divisors.items()}
    new=[]
    for row in rows:
        gain={}
        for name,options in row["gain"].items():
            if name==axis:
                assert len(options)==54
                for key in options:
                    qi,r,h=key.split("/")
                    q,i=map(int,qi)
                    assert 2*q in live[280][1]
                    assert 2*i in {x%16 for x in live[336][1]}
                    assert int(r) in live[420][1] and int(h) in live[462][1]
                gain[name]=options
            else:
                gain[name]={key:v for key,v in options.items() if key in direct[name]}
                assert gain[name]
        if exchange:
            a,b=gain.pop("198"),gain.pop("396")
            gain["198/396"]={f"{i}/{j}":a[i]+b[j] for i,j in product(a,b)
                             if (int(i),int(j))!=(5,3)}
        new.append(dict(source=row["source"],base=row["base"],gain=gain))
    return new


def count(rows):
    schema=rows[0]["gain"]
    for row in rows:
        assert row["gain"].keys()==schema.keys()
        for name,options in row["gain"].items():
            assert options.keys()==schema[name].keys()
            assert all(type(v) is int and v>=0 for v in options.values())
    start=tuple(row["base"] for row in rows)
    partial={start:1}
    for name in sorted(schema,key=lambda k:len(schema[k])):
        adds=Counter(tuple(row["gain"][name][i] for row in rows) for i in schema[name])
        current=Counter()
        for scores,n in partial.items():
            for inc,m in adds.items():
                values=tuple(x+y for x,y in zip(scores,inc))
                if max(values)<=0:current[values]+=n*m
        partial=current
    return prod(len(opts) for opts in schema.values()),sum(partial.values())


def run(export):
    table=grid.support()
    assert {x%12 for x in table[180][1]}=={0,4,10,11}
    assert {x%12 for x in table[396][1]}=={0,3,4,10,11}
    assert {x%8 for x in table[448][1]}=={0,3,4,6,7}
    data=json.loads((here.parent/"blendDV"/"cuts.json").read_text())
    assert len(data)==12
    filtered={tag:restrict(rows,table,True) for tag,rows in data.items()}
    if export:
        print(json.dumps(filtered,indent=1))
        return
    print("case original-residual grid-residual exchange-residual")
    total=[0]*3
    sizes=[0]*3
    for tag,rows in data.items():
        prev=[]
        for i,current in enumerate([rows,restrict(rows,table,False),filtered[tag]]):
            all_count,survivors=count(current)
            sizes[i]+=all_count
            total[i]+=survivors
            prev.append(survivors)
        assert prev[0]>=prev[1]>=prev[2]>=0
        print(tag,*prev,flush=True)
    print("residual",*total)
    print("domain sizes",*sizes)
    print("removed",total[0]-total[1],total[1]-total[2])
    print("PASS")


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--export"])
    run(sys.argv[1:]==["--export"])
