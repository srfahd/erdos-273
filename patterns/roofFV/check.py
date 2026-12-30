"""An alternative certificate for trial F, using the original integer list."""
from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from pilotLeftFV import check as trial

Q,t,core,cut=trial.Q,trial.t,trial.core,trial.cut
code=trial.code_for("F")
scale=10**15


def compulsory(z,l,u):
    if z or l<3:
        return ()
    if u%4==1:
        row=40
    elif l==4 and u==3:
        row=240
    else:
        return ()
    return 10,30,row,60,100,150,250,270


def request(k,params,geometry):
    assert params==code and geometry==cut
    _,z,l,u,*rest=k
    return compulsory(z,l,u),trial.request(k,params,geometry)


@cache
def price(req):
    fixed,original=req
    if not fixed:
        return trial.price(original)
    z,_,(shape,caps,order,bands)=original
    assert z==0
    # The mandatory prefix exceeds the cap on every point of the test.
    # The last mandatory label, 270, comes after this prefix.
    rank=fixed+tuple(m for m in order if m not in fixed)
    task=shape,caps,rank,((Q(),)*4,)*2
    old=core.mixed.copy()
    rows=[]
    try:
        for j,t3 in ((1,5),(2,1)):
            for h,t5 in ((1,9),(2,11)):
                for label,(a,b,c,d,e) in old.items():
                    if label not in fixed:
                        core.mixed[label]=a,max(b,j),max(c,h),d,e
                rows.append((t3*t5,core.task(task)))
    finally:
        core.mixed.update(old)
    return {i:(sum(v*r[i] for v,r in rows)+119)//120 for i in rank}


@cache
def factors(z,l,u,caps,params):
    bands,high,pure,_=t.envelope(z,l,u,caps,params)
    fixed=compulsory(z,l,u)
    if not fixed:
        return bands,high,pure
    d,e,f=caps
    assert d<800 and 7*e<6000
    for i in range(u,16,2**(l-1)):
        for j in range(9):
            a,b,c,s,omit,_,_=trial.position(0,i,j,0,params[14:])
            assert (a,b,s,omit)==((1008,0,80,True) if j==0 else (888,0,0,False))
    # Positive-rank weights use the additional column from 70 on the
    # entire selected mass. The difference is taken *after* sorting.
    weights={}
    for (bits,k,outer),v in high.items():
        i,j,h=bits
        if not i:
            assert v==0
        ratio=1-Q(max(0,1000-7*e),6000-7*e) if not j else 1
        w=high[(1,j,h),k,outer]*ratio
        weights[bits,k,outer]=w if i else -w*Q(88,800-d)
    return bands,weights,pure


def install():
    trial.install()
    core.request=request
    core.factors=factors


def verify(bounds):
    cert=trial.weights()["F"]
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*scale//sum(v for k,v in keys)
    print("case tests base credit margin")
    print("F",count,val,add,val+add)
    assert count==len(keys) and val+add>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    verify(bounds)
