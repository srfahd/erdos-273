"""Both private points at 70, or equality at 5, in 0100100."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from demand270 import check as d
from lostBO import check as lost

prev=d.prev
core=d.core
tags=prev.tags

def code_for(cut,tag):
    code=prev.code_for(tag)
    losses=tuple(81-len(core.domain(cut)[z][0][0]) for z in range(2))
    assert min(losses)>=0 and sum(losses)<=4
    return (*code[:5],*losses,*code[7:])

@cache
def cell(z,caps,a,b,c):
    if not z:return prev.cell(z,caps,a,b,c)
    assert z==1
    # Two separate events, each with a single digit condition at 7.
    return d.marked(0,caps,a,b,c,1,0)

def request(k,code,cut):
    job=prev.x.request(k,code,cut)
    assert job[1:]==(0,0)
    return k[1],job

@cache
def price(req):
    z,job=req
    costs=core.evaluate(job)
    if z==0:return costs | {70:0}
    return costs

def install(union):
    lost.positions=prev.position
    lost.envelope.cache_clear()
    d.six.cell=prev.cell if union else cell
    prev.x.physical=prev.physical
    core.geometry=lost.geometry
    core.factors=lambda z,l,u,caps,code: lost.envelope(z,l,u,caps,code)[:3]
    core.allowed=prev.allowed
    core.request=prev.request if union else request

cached_union=cache(prev.price)

def verify(cut,tag,cert,bounds,union):
    code=code_for(cut,tag)
    req={core.request(k,code,cut) for k,v in cert if k[0]=="p"}
    fun=cached_union if union else price
    jobs={r:fun(r) for r in req}
    return core.check(code,cut,None,cert,bounds,jobs)

def verify_full(cut,tag,cert,bounds,union):
    count,base=verify(cut,tag,cert,bounds,union)
    code=code_for(cut,tag)
    # Mixed credit only in region 1 with two ordinary targets.
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    savings=sum(v*lost.envelope(z,l,u,(a,b,c),code)[3]
                for (_,z,l,u,a,b,c,order),v in keys if z==1)
    if union: assert not savings
    extra=savings*10**15//sum(v for k,v in keys)
    return count,base,extra,base+extra

def manifest():
    rows=[line.split() for line in (here/"weights.txt").read_text().splitlines()]
    assert all(len(r)==4 and r[0] in ("both","union") for r in rows)
    files={(kind,c,t):here/(name+".gz") for kind,c,t,name in rows}
    assert sorted(set(files.values()))==sorted(here.glob("*.gz"))
    assert len(files)==len(rows)
    cuts={c:kind for kind,c,t in files}
    assert set(files)=={(kind,c,t) for c,kind in cuts.items() for t in tags}
    return files

def run():
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    active=None
    print("kind cut case tests base credit margin")
    for (kind,cut,tag),path in manifest().items():
        union=kind=="union"
        if union!=active:
            install(union)
            active=union
        with gzip.open(path) as stream:
            cert=json.load(stream)
        counts=verify_full(cut,tag,cert,bounds,union)
        print(kind,cut,tag,*counts,flush=True)
        assert counts[-1]>0

if __name__=="__main__":
    run()
