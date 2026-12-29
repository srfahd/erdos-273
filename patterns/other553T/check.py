"""Replay the union argument with the 553T diagrams and fees."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from other0100 import check as prev

core,t,tags,install=prev.core,prev.t,prev.tags,prev.install
position,cell,request,allowed,code_for=prev.position,prev.cell,prev.request,prev.allowed,prev.code_for
cut="553T"
local={"010","011","X"}


def source(tag):
    return (here if tag in local else prev.here)/(tag+".gz")


def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(source(tag)))
    req={request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0


if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests margin")
    for tag in tags:run(tag,bounds)
