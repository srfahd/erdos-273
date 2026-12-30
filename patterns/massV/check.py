"""Recover a single additive bound on missing charges in each orientation."""
from pathlib import Path
import sys
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all180V import check as t

core=t.core
special=(112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600)
physical={10,22,28,30,40,42,60,66,70,88,100}
free=sorted(set(core.mixed)-physical)
assert set(special)<=set(free) and len(free)==506


def request(k,code,cut):
    job,s,d=t.legacy(k,code,cut)
    assert not s and not d
    return job


core.request=request


def verify(cut,tag,cert,bounds):
    code=t.prev.code_for(tag)
    req={request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:core.task(k) for k in req}
    output=[]
    def report(rows,weight,gap):
        assert weight>0
        base=gap*10**15//weight
        gains=[]
        for m in free:
            entry=max(rows[m][r] for r in range(gcd(m,144)) if core.allowed(m,r,code,None,cut))
            assert entry>=0
            gains.append(int(entry*10**15//(weight*core.S)))
        output.append((int(base),gains))
    tests,margin=core.check(code,cut,None,cert,bounds,jobs,report=report)
    (base,gains),=output
    assert margin==base
    return tests,base,gains


def run(note,update):
    core.tables(note)
    bounds=core.revised(note,update)
    weights=t.overrides()
    print("geometry case tests base",*free)
    for cut in t.cuts:
        data=t.certs(cut,weights)
        for tag in t.tags:
            tests,base,gains=verify(cut,tag,data[tag],bounds)
            print(cut,tag,tests,base,*gains,flush=True)


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    run(*map(Path,sys.argv[1:3]))
