"""Reevaluate the D lists on the digit of 60 alone."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from markSmall60V import check as m

def weights():
    for tag,cert in m.weights():
        if tag[1]=="D":yield tag,cert

def code_for(tag):
    assert tag in ("0DS0","0DS2","1DS0","3DS0")
    return m.code_for(tag.replace("D","6"))

def run(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    n,val=m.core.check(code,m.cut,None,cert,bounds,jobs)
    weight=sum(v for _,v in tests)
    credit=sum(v*m.t.envelope(z,l,h,(d,e,f),code)[3]
               for (_,z,l,h,d,e,f,order),v in tests)
    add=credit*10**15//weight
    print(tag,n,val,add,val+add,flush=True)
    assert n==len(tests) and val+add>0

if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    m.install()
    assert {tag for tag,c in weights()}=={"0DS0","0DS2","1DS0","3DS0"}
    print("case tests base credit margin")
    for tag,cert in weights():run(tag,cert,bounds)
