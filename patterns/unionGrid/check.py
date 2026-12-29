"""Extending the two-distinct-digits contradiction to different geometries."""
from concurrent.futures import ProcessPoolExecutor
from functools import cache,lru_cache
from pathlib import Path
import gzip,json,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from unionR0 import check as t
from halve70 import check as g

core,base=g.core,g.b
cuts=g.all_cuts[1:]
tags=t.tags

def install():
    t.install()
    base.positions=t.position
    core.geometry=base.geometry
    core.factors=lambda z,l,u,caps,code:base.envelope(z,l,u,caps,code)[:3]

@cache
def setup():
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    return core.revised(note,update)

def source(cut):
    path=here/(cut+".gz")
    if not path.is_file():
        return {}
    with gzip.open(path) as f:
        data=json.load(f)
    assert set(data)<=set(tags)
    return data


def certificate(data,tag):
    if tag in data:
        return data[tag]
    with gzip.open(t.here/(tag+".gz")) as f:
        return json.load(f)


price=lru_cache(maxsize=1024)(t.price)


def verify(cut,tag,cert):
    bounds=setup()
    code=g.code_for(cut,tag)
    req={core.request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return cut,tag,count,val


def replay(task):
    cut,bits=task
    data=source(cut)
    return [verify(cut,tag,certificate(data,tag)) for tag in bits]


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    tasks=[(cut,tags) for cut in cuts]
    if "--minimum" in sys.argv[5:]:
        data=(here/(sys.argv[3][2:]+".txt")).read_text().splitlines()[1:]
        cut,tag=min(data,key=lambda x:int(x.split()[-1])).split()[:2]
        tasks=[(cut,(tag,))]
    print("geometry case tests margin")
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for rows in pool.map(replay,tasks):
            for row in rows:
                print(*row,flush=True)
                assert row[-1]>0
