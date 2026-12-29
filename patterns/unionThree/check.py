"""Locating three additional labels with distinct digits."""

from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from union198 import check as prev

Q,t,x,core,cut = prev.Q,prev.t,prev.x,prev.core,prev.cut
groups = (330,378,396)
tags = tuple(f"{case}-{m}" for case in prev.tags for m in groups)

def code_for(tag):
    case,m = tag.split("-")
    code = prev.code_for(case)
    return code[:7]+(int(m),)+code[8:]

def allowed(m,r,code,u,c):
    if m == code[7]:return r%6!=4
    if m == 198:return r%6==4
    if m == 280:return r%2==0
    return prev.allowed(m,r,code,u,c)

def install():
    prev.install()
    core.allowed=allowed

def source(tag):
    return here/(tag.replace("C","B")+".gz")

def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(source(tag)))
    req={prev.request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0

if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    assert {source(tag) for tag in tags}==set(here.glob("*.gz"))
    print("case tests margin")
    for tag in tags:run(tag,bounds)
