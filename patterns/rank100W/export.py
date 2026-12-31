"""Build the two exploratory integer tables at q=3, s=0, h=0, y=1."""
from math import gcd
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from spare100W import check as m
from place100W import check as place

axes=(112,180,240,280,336,352,396,420)
scale=10**15
core,t,cut=m.core,m.t,m.cut
tags={"UWU":"30G10","FWF":"30U10"}


def position(z,t,j,k,params):
    q,path,d,p,s=params[-2]
    assert q+path+p+s=="3010" and d in "GU"
    a,b,c,lost=m.m.position(z,t,j,k,(q+path+s,params[-1]))
    if z and j%3==1:
        c+=1
    r=0
    if not z and t%4!=0:
        if d=="U":
            # 150 and, on odd quarters, 100 use two different lifts.
            lost+=1
        elif not j:
            # 270 covers 100 when present. Retain one lift for the event.
            r=40*lost
            lost=4
    return a-r,b,c,lost,r,z,0


def compare(tag,cert,bounds,label):
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,code,cut) for k,v in tests}}
    total=sum(v for k,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*scale//total
    data={}

    def report(prices,w,gap):
        assert w==total
        gain={}
        for n in axes:
            d=gcd(n,48)
            f=prices[n]
            R=[x for x in range(gcd(n,144)) if m.allowed(n,x,code,None,cut)]
            top=max(f[x] for x in R)
            assert all(f[x]>=0 for x in R)
            column={}
            for u in sorted({x%d for x in R}):
                best=max(f[x] for x in R if x%d==u)
                raw=(top-best)*scale
                delta=raw//(core.S*w)
                assert delta*core.S*w<=raw<(delta+1)*core.S*w
                column[str(u)]=delta
            gain[str(n)]=column
        data.update(source=label,tests=len(tests),base=gap*scale//w+credit,gain=gain)
    count,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert count==len(tests) and val+credit==data["base"]
    return data


def run(bounds):
    with gzip.open(here/"weights.gz") as stream:
        weights=json.load(stream)
    assert set(weights)==set(tags)
    more=m.m.weights()
    weights.update(spare=m.weights()["30F10"],place=place.weights()["30X90"],
                   group=more["3A0"],left=more["300"])
    return {key:[compare(tag,weights[name],bounds,name) for name in
                 (key,"UWU" if key=="FWF" else "FWF","spare","place","group","left")]
            for key,tag in tags.items()}


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    m.six.positions=position
    print(json.dumps(run(bounds),indent=1))
