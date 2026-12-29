"""Reoptimized union comparisons with both large regions full."""

from pathlib import Path
from functools import cache
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from unionR1L import check as prev
from agree.confirm import cuts

core = prev.core
original = core.allowed
price = cache(prev.union)


def source(tag,cut):
    if cut in ("35X","53X","LSX"):
        return cut
    if cut[0]=="5":
        if cut.endswith("B"):
            return "555B"
        if cut.endswith("O") and (tag=="111D" or (tag=="111E" and cut=="553O")):
            return cut
        return "555D"
    if cut.endswith("B") and tag not in ("010","101"):
        return "333B"
    if cut.endswith("O") and tag in ("110","111D"):
        return "333O"
    return "333D"


def allowed(m,r,code,unused,cut):
    if m in (108,162,486,96,192,256):
        return original(m,r,code[:7],None,cut)
    return prev.allowed(m,r,code,None,cut)


def run(tag,cut,B,reuse=False):
    branch = " ABCDE".index(tag[3:] or " ")
    code = (1,0,1,1,0,0,0,*map(int,tag[:3]),branch)
    weights = "555D" if reuse else source(tag,cut)
    with gzip.open(here/(weights+"-"+tag+".gz")) as stream:
        cert = json.load(stream)
    keys = {prev.query(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs = {k:price(k) for k in keys}
    return core.check(code,cut,None,cert,B,jobs)


def install():
    prev.n.physical = prev.physical
    core.factors = prev.factors
    core.allowed = allowed
    core.request = prev.query


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed") and sys.argv[4:] in ([],["--reuse"])
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    B = core.revised(note,update)
    install()
    full = sorted(c for c in cuts() if all(core.domain(c)[z][0]==core.domain("555T")[z][0]
                                             for z in (0,1)))
    assert len(full)==19
    needed = {source(t,c)+"-"+t for t in prev.names for c in full}
    assert needed == {f.stem for f in here.glob("*.gz")}
    if "--reuse" in sys.argv:
        print("case tests",*full,flush=True)
        for tag in prev.names:
            row = [run(tag,cut,B,True) for cut in full]
            tests = row[0][0]
            assert all(n==tests for n,m in row)
            print(tag,tests,*(m for n,m in row),flush=True)
            price.cache_clear()
        sys.exit(0)
    print("case cut weights tests margin",flush=True)
    for tag in prev.names:
        for cut in full:
            n,margin = run(tag,cut,B)
            print(tag,cut,source(tag,cut),n,margin,flush=True)
            assert margin>0
        price.cache_clear()
