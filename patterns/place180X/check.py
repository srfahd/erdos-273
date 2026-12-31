"""The remaining placements of 180 when 270 has even residue."""
from pathlib import Path
from itertools import product
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from thirdX import check as prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
allowed,cell,request,price=prev.allowed,prev.cell,prev.request,prev.price
cases=tuple(k+h+d+s for k,h,d in product(("0XL0","0XL2","3XL0"),"01","REF")
            for s in ("NI" if k+h+d=="3XL01F" else "U"))


def code_for(tag):
    h,u=map(int,(tag[4],tag[-1]))
    mode,slot=tag[5:7]
    assert tag[:-1] in cases and u in ((0,1,2) if mode in "EF" else (0,))
    code=prev.m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,u,mode,slot,*code[14:])


def position(z,t,j,k,params):
    a,b,c,omit=prev.position(z,t,j,k,params)
    if z:
        # Move the counts at 198 and 396 from third 0 to third 1 together.
        c+=((j%3==1)-(j%3==0))*(1+(t%2==params[2]))
    return a,b,c,omit


def install():
    prev.install()
    prev.m.six.positions=position


def weights():
    with gzip.open(prev.here/"weights.gz") as stream:old=json.load(stream)
    with gzip.open(here/"weights.gz") as stream:new=json.load(stream)
    reused={k:k if k in old else k[:5]+"CU" for k in cases if k not in new}
    assert set(new)==(set(cases)-set(reused))|{"3XL01FN1","3XL01FI1"}
    assert len(new)==10 and set(reused.values())<=set(old)
    for k in cases:
        cert=new[k] if k in new else old[reused[k]]
        for u in ("012" if k[5] in "EF" else "0"):
            yield k+u,new.get(k+u,cert)

def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
