"""Common-digit comparisons for the four full B geometries."""

from functools import cache
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from finish555D import check as end
from common555D import check as first

core, n = first.core, first.n
original = core.allowed
cuts = {3: ("333B","335B"), 5: ("553B","555B")}
names = ["a"+s for s in first.names if s!="R"] + ["b"+s for s in end.names]


@cache
def setup():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    return core.revised(note,update)


def test(job):
    case, first_digit = job
    B = setup()
    tag = case[1:]
    final = case[0]=="b"
    part = end if final else first

    def allowed(m,r,code,u,cut):
        if m in (108,162,486,96,192,256):
            return original(m,r,code[:7],None,cut)
        return part.allowed(m,r,code,u,cut)

    part.install()
    core.allowed = allowed
    core.factors.cache_clear()
    first.price.cache_clear()
    with gzip.open(here / (str(first_digit)+case+".gz")) as stream:
        cert = json.load(stream)
    codes = []
    if final:
        codes.append((1,0,1,1,0,0,0,1,1,1,4,"R",0,tag))
    else:
        for branch in ((4,5) if len(tag)==1 else (" ABC".index(tag[3:] or " "),)):
            for y in (range(3) if tag=="L" else (0,)):
                bits = "111" if len(tag)==1 else tag[:3]
                codes.append((1,0,1,1,0,0,0,*map(int,bits),branch,tag,y))
    lines = []
    for cut in cuts[first_digit]:
        assert all(core.domain(cut)[z][0]==core.domain("555D")[z][0] for z in (0,1))
        for code in codes:
            keys = [first.request(k,code,cut) for k,v in cert if k[0]=="p"]
            jobs = {k:first.price(k) for k in set(keys)}
            tests,margin = core.check(code,cut,None,cert,B,jobs)
            lines.append((case,cut,code[10],code[12],tests,margin))
            assert margin > 0, lines[-1]
    return lines


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    jobs = [(case, digit) for digit in (3,5) for case in names]
    assert {str(d)+t for t,d in jobs}=={p.stem for p in here.glob("*.gz")}
    print("case geometry branch ninth tests margin", flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for result in pool.map(test,jobs):
            for line in result:
                print(*line,flush=True)
