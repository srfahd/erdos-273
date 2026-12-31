"""Private cells of 1008 in either small region, by direct exception rates."""
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportDKX import check as m
core,cut,t=m.core,m.cut,m.t
code_for,request,price,install=m.code_for,m.request,m.price,m.install
P=256*243


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"0XL009","0XL209","0XL219","3XL017"}
    for tag,cert in m.weights():
        yield tag,data.get(tag,cert)


def run(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    def report(prices,w,gap):
        assert w==sum(v for k,v in tests)
        cost=max(y for x,y in prices[1008].items() if m.allowed(1008,x,code,None,cut))
        due=gap+credit+Q(cost,core.S)
        assert due>0
        direct=[]
        for z0 in (3,5):
            direct.append(sum(v*Q(1000,7*(1000-e)*P)
                for (_,z,l,u,d,e,f,order),v in tests if z==z0))
        assert min(direct)>0
        cells=[ceil(due/v) for v in direct]
        floor=(due-324*max(direct))*10**15//w
        print(tag,len(tests),*cells,floor,flush=True)
        assert floor>0 and min(cells)>324
    core.check(code,cut,None,cert,bounds,jobs,report=report)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert 1008 not in m.skip and core.mixed[1008]==(4,2,0,1,0)
    print("case tests cells3 cells5 margin324")
    for tag,cert in weights():run(tag,cert,bounds)
    print("PASS")
