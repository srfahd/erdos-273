"""Common digit comparisons with 108 and 162 in opposite small regions."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from common555D import check as first
from finish555D import check as end

core = first.core
original = core.allowed
cuts = ("35X","53X")
names = ["a"+s for s in first.names if s!="R"] + ["b"+s for s in end.names]
jobs = [(cut,case) for case in names for cut in cuts]


@cache
def setup():
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    return core.revised(note,update)


def variants(case):
    tag = case[1:]
    if case[0]=="b":
        yield (1,0,1,1,0,0,0,1,1,1,4,"R",0,tag)
        return
    for branch in ((4,5) if len(tag)==1 else (" ABC".index(tag[3:] or " "),)):
        for y in (range(3) if tag=="L" else (0,)):
            bits = "111" if len(tag)==1 else tag[:3]
            yield (1,0,1,1,0,0,0,*map(int,bits),branch,tag,y)


def install(case):
    part = end if case[0]=="b" else first

    def allowed(m,r,code,u,cut):
        assert cut in cuts
        if m in (108,162,486,96,192,256):
            return original(m,r,code[:7],None,cut)
        return part.allowed(m,r,code,u,cut)

    part.install()
    core.allowed = allowed
    core.factors.cache_clear()
    first.price.cache_clear()


def run(job):
    cut,case = job
    B = setup()
    install(case)
    with gzip.open(here/(cut+"-"+case+".gz")) as stream:
        cert = json.load(stream)
    records = []
    for code in variants(case):
        requests = [first.request(k,code,cut) for k,v in cert if k[0]=="p"]
        prices = {k:first.price(k) for k in set(requests)}
        tests,margin = core.check(code,cut,None,cert,B,prices)
        assert margin>0, (job,code,margin)
        records.append((cut,case,code[10],code[12],tests,sum(g for k,g in requests),margin))
    return records


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed") and len(sys.argv)==5
    assert {q.stem for q in here.glob("*.gz")} == {c+"-"+t for c,t in jobs}
    print("geometry case branch ninth tests grouped margin",flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for records in pool.map(run,jobs):
            for row in records:
                print(*row,flush=True)
