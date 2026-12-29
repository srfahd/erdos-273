"""The common digit and local omission of 70 in 00, 01 and 551O."""

from pathlib import Path
import gzip,json,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from twoWeak import check as prev

core,d=prev.core,prev.d
cuts=("00","01","551O")
tags=prev.tags

def install():
    prev.install(False)
    d.six.cell=d.cell
    core.request=d.request

def manifest():
    rows={(cut,tag):here/(cut+"-"+tag+".gz") for cut in cuts for tag in tags}
    assert set(rows.values())==set(here.glob("*.gz"))
    return rows

def verify(cut,tag,cert,bounds):
    code=prev.code_for(cut,tag)
    req=[d.request(k,code,cut) for k,v in cert if k[0]=="p"]
    jobs={r:d.price(r) for r in set(req)}
    count,base=core.check(code,cut,None,cert,bounds,jobs)
    d.first.price.cache_clear()
    return count,sum(g for z,(k,g) in req),base

def run():
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(d.first)
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("cut case tests grouped margin")
    for (cut,tag),path in manifest().items():
        if "--minimum" in sys.argv[4:] and (cut,tag)!=minimum:
            continue
        with gzip.open(path) as stream:
            cert=json.load(stream)
        counts=verify(cut,tag,cert,bounds)
        print(cut,tag,*counts,flush=True)
        assert counts[-1]>0

minimum=("01","101")
if __name__=="__main__":
    run()
