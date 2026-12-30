"""Testing parity with a half of 150 and a full trace of 210."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourTwo import group
from together.price import price,paired

prev=group.check
core,six=group.core,group.six
cut=prev.cut
labels=(112,240,280,336,420,462)
tags=tuple("even"+str(m) for m in labels)


def code_for(tag):
    return prev.code_for("101-02-0123")


def allowed(tag,m,r,code,u,c):
    if m==int(tag[4:]):
        return r%2==1
    return prev.allowed(m,r,code,u,c)


def certificates(directory,tags):
    orders,weights=json.load(gzip.open(directory/"weights.gz"))
    assert set(weights)==set(tags)
    for cert in weights.values():
        for k,w in cert:
            if k[0]=="p":
                assert type(k[-1])==int and 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
    return weights


def install():
    prev.install()
    six.positions=prev.position
    six.cell=group.cell
    prev.b.envelope=group.envelope
    core.factors=lambda z,l,u,caps,code:prev.b.envelope(z,l,u,caps,code)[:3]


def run(tag,cert,bounds,code,rule):
    core.allowed=lambda m,r,x,u,c:rule(tag,m,r,x,u,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[prev.request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    grouped=sum(210 not in missing and paired(job[1][1]) for missing,depth,job in req)
    prev.prev.price.cache_clear()
    price.cache_clear()
    return tag,count,grouped,val,extra,val+extra


def verify(directory,tags,setup,code_for,rule):
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    setup()
    bounds=core.revised(note,update)
    weights=certificates(directory,tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,weights[tag],bounds,code_for(tag),rule)
        print(*row,flush=True)
        assert row[-1]>0


if __name__=="__main__":
    verify(here,tags,install,code_for,allowed)
