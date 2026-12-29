"""Both locations of 270 for six orientations under geometry 553T."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from prefix270 import check as t
from residual270 import check as r

core, first, six, Q, prev, d = t.core,t.first,t.six,t.Q,t.prev,t.d
cases = [(t,tuple(k for k in t.tags if k[0]!="C")), (r,r.tags)]
replacements = ("010-Q1","011-H0","011-L0","100-L0","110-L1","110-Q3")
cut = "553T"


def source(mod,tag):
    folder = here if tag in replacements else mod.here
    return folder/(tag+".gz")


def verify(mod,tag,bounds):
    code = prev.code_for(tag)
    assert code[0]!=code[1] and code[4]==0
    cert = json.load(gzip.open(source(mod,tag)))
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [d.request(k,code,cut) for k,v in keys]
    jobs = {k:d.price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    key = tag if mod is t else tag[:3]+"-R"
    extra = t.overlap(key,keys)*10**15//weight
    print(tag,count,sum(g for z,(k,g) in req),val,extra,val+extra,flush=True)
    first.price.cache_clear()
    assert val+extra>0


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert set(replacements)=={p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    print("case tests grouped base credit margin")
    for mod,tags in cases:
        mod.install()
        for tag in tags:
            verify(mod,tag,bounds)
