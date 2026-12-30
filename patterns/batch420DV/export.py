"""Bind 420 and 462 to the joint coordinate of 280 and 336."""
from pathlib import Path
from functools import cache
from itertools import product
import sys
import json
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchSmallDV import export as base
from markRightFV import check as mark
m,first,screen=base.m,base.first,base.screen


def position(z,t,j,k,params):
    q,i,r,h=params[0]
    a,b,c,s,omit,large,p=base.position(z,t,j,k,((q,i),*params[1:]))
    active=int(r%4==2*(t%2) and r%3==z)
    return a,b,c,s,omit,large,p+active,int(z and h==4)


@cache
def cell(z,caps,a,b,c,s,omit,large,p,rectangle):
    if not z and not p:return m.cell(z,caps,a,b,c,s,omit,large)
    assert a<=640 and not omit and b<=4 and c+z<=10 and not large
    assert not z or 7*(1000-caps[1])>=2000
    assert not s or (not z and a==600 and s==40)
    credit=m.cell(z,caps,a,b,c,s,omit,large)[3]
    data=mark.cell(z,caps,a,b,c,0,False,0,(p,None),shorten=False,rectangle=rectangle)
    if not rectangle and p<2:
        assert data[:3]==base.cell(z,caps,a,b,c,s,omit,large,p)[:3]
    return (*data[:3],credit)


def combine(tag,source,cert,bounds):
    code=m.code_for(tag)
    joint={}
    start=None
    for q,i,r in product((0,2),range(0,8,2),(0,4,10)):
        if i==code[-4]:continue
        for location,addresses in ((0,(0,5)),(4,(4,))):
            local=(*code[:14],(q,i,r,location),*code[14:])
            data=base.row(local,source,cert,bounds,start is None)
            if start is None:start=data["gain"]
            assert data["gain"]==start
            for h in addresses:
                joint[f"{q}{i}/{r}/{h}"]=data["base"]+sum(start[str(n)][str(v)]
                         for n,v in zip((280,336,420,462),(2*q,2*i,r,h)))
    joint=dict(sorted(joint.items(),key=lambda x:tuple(map(int,x[0].split("/")))))
    low=min(joint.values())
    values={k:v for k,v in start.items() if k not in ("280","336","420","462")}
    values["quarter280-eighth336/420/462"]={k:v-low for k,v in joint.items()}
    return dict(source=source,base=low,gain=values)


def process(tag):
    bounds,original,other=base.setup()
    m.six.positions=position
    m.six.cell=cell
    key=tag.replace("C","B")
    inputs=(("placements",original[tag]),("p",other["p"][key]),("q",other["q"][key]))
    result=[combine(tag,source,cert,bounds) for source,cert in inputs]
    exact=screen.matrix(result)
    small=list(screen.narrow(exact))
    assert list(screen.bitsets(exact))==list(screen.bitsets(small))
    print(tag,[r["base"] for r in result],file=sys.stderr,flush=True)
    return tag,result


def run():
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    assert len(sys.argv) in (4,5) and sys.argv[3] in ("--signed","--fast")
    workers=int(sys.argv[4]) if len(sys.argv)==5 else 1
    assert 1<=workers<=len(first.tags)
    if workers==1:
        out=dict(map(process,first.tags))
    else:
        with ProcessPoolExecutor(workers,mp_context=get_context("spawn")) as pool:
            out=dict(pool.map(process,first.tags))
    print(json.dumps(out,indent=1))


if __name__=="__main__":
    run()
