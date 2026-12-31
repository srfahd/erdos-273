"""Five placements with disjoint thirds for 198 and 396."""
from itertools import permutations
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterX import check as base
core,cut,t,source=base.core,base.cut,base.t,base.source
allowed,position,cell=base.allowed,base.position,base.cell
request,price,install=base.request,base.price,base.install
pairs=("0XL00","0XL01","0XL20","0XL21","3XL00")
tags=tuple(p+y+w for p in pairs for y,w in permutations("012",2))


def code_for(tag):
    h,y,w=map(int,tag[4:])
    assert tag in tags and y!=w
    code=base.m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,w,*code[14:])


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(pairs)
    for tag in tags:yield tag,data[tag[:5]]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests combined base intersection margin")
    for tag,cert in weights():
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
        print(tag,n,sum(int(k) for k,r in req),val,credit,val+credit,flush=True)
        assert val+credit>0
