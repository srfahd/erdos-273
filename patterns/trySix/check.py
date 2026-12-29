"""Two selected comparisons at three plus three, without a positivity requirement."""
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from sixQuarters import check as prev, audit

tags=("101-012-012","111-012-012")


def allowed(m,r,code,u,c):
    if m==126:return r%6==4
    if m==280:return r%8==0
    if m==420:return r%12==4
    return prev.allowed(m,r,code,u,c)


def verify():
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    prev.here=here
    prev.core.tables(note)
    prev.install()
    prev.core.allowed=allowed
    bounds=prev.core.revised(note,update)
    print("case tests averages base credit margin")
    for tag in tags:
        code=prev.code_for(tag)
        for m,g,res in ((126,18,{4,10,16}),(280,8,{0}),(420,12,{4})):
            assert {r for r in range(g) if allowed(m,r,code,None,prev.cut)}==res
        cert=json.load(gzip.open(here/(tag+".gz")))
        for key,w in cert:
            if key[0]!="p":continue
            _,z,l,u,a,b,c,order=key
            audit.compare(z,l,u,(a,b,c),tag)
            absent,depths,job=prev.request(key,code,prev.cut)
            if z>=2:continue
            n=2**(4-l)
            count=sum(q%4!=3 for q in range(u,8,2**(l-1)))
            assert ((150,210)[z] in absent)==(count==0)
            if count:
                assert sum(min(n,2**(4-d)) for d in depths)==count*len(depths)
        print(*prev.test(tag,bounds),flush=True)


if __name__=="__main__":
    verify()
