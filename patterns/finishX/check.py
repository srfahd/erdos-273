"""Common digit comparisons on the untrimmed LSX grid."""

import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from common555D import check as prev

core = prev.core
original = core.allowed
names = [f"{i:03b}" for i in range(8)]
cut = "LSX"


def code_for(tag):
    return (1,0,1,1,0,0,0,*map(int,tag),0,tag,0)


def allowed(m,r,code,u,c):
    assert c == cut
    if m in (108,162,486,96,192,256):
        return original(m,r,code[:7],None,c)
    return prev.allowed(m,r,code,None,c)


def install():
    prev.install()
    core.allowed = allowed


def run(tag,B):
    code = code_for(tag)
    with gzip.open(here/(tag+".gz")) as stream:
        cert = json.load(stream)
    keys = [prev.request(k,code,cut) for k,v in cert if k[0]=="p"]
    jobs = {k:prev.price(k) for k in set(keys)}
    tests,margin = core.check(code,cut,None,cert,B,jobs)
    print(tag,tests,sum(g for k,g in keys),margin,flush=True)
    assert margin>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    B = core.revised(note,update)
    install()
    print("case tests grouped margin")
    for tag in names:
        run(tag,B)
