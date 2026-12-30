"""The union at 5 when one digit coincides with the digit of 40."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterDistinctV import check as prev

Q,t,core,cut=prev.Q,prev.t,prev.core,prev.cut
tags=("B30","C30","L00","L02","L30i","L30o")


def code_for(tag):
    assert tag in tags
    code=prev.code_for(tag[:3])
    return (*code[:-1],tag,code[-1])


def allowed(m,r,code,u,c):
    if m==352:
        if code[-2]=="L30i":return r%16==6
        if code[-2]=="L30o":return r%8!=6
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=prev.position(z,t,j,k,params)
    return a,b,c+int(params[-2]=="L30i" and t==3),t%4==1


def cell(z,caps,a,b,c,single):
    if z==1 and single:
        # The one-event formula has T = v for d <= a.
        assert caps[0]<=a
        z=0
    return prev.prev.cell(z,caps,a,b,c)


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            a,b,c,single=position(1,q,j,0,code)
            U=1-cell(1,caps,a,b,c,single)[0]
            T=v if single else min(U,2*v)
            assert v<=T<=U
            row.append((1-T,U-T))
        rows.append(row)
    def matrix(k):
        columns=[]
        for a in range(1,5):
            r=[core.band(sorted((v[k] for v in row),reverse=bool(k)),a) for row in rows]
            r.sort(reverse=bool(k))
            assert r[0]==r[2]
            columns.append((r[0],sum(r[3:],Q())/6))
        return prev.prev.prev.correct(tuple(zip(*columns)),l)
    return matrix(0),matrix(1)


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    req=prev.x.request(k,code,cut)
    assert req[1:]==(0,Q())
    return z,req,strips(l,u,(d,e,f),code) if z==1 else None


def install():
    prev.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)-{"C30"}
    return {t:data[t.replace("C","B")] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    req={request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={r:prev.prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
