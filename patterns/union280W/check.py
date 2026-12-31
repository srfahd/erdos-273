"""A variable column at seven when 280 uses the digit of 150."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from narrow240W import check as m
from spot240.four import split
core,cut,Q,t=m.core,m.cut,m.Q,m.t
cell=m.cell
tags=("30","32")


def code_for(tag):
    assert tag in tags
    code=m.m.first.code_for("L309")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    e,q=map(int,code[-3])
    if n==240:return r%6==0 and r%16==2*e
    if n==280:return r%8==2*q
    return m.m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    e,q=map(int,params[-3])
    a,b,c=m.m.first.position(z,t,j,k,params)
    inside=not z and t%4==q
    if not z and t%8==e:a+=200
    return a,b+int(inside),c,0,200*int(not inside and j!=0)


def request(key,code,cut):
    _,z,l,u,*rest=key
    req=m.m.prev.request(key,code,cut)
    if z:return "-",req
    q=int(code[-3][1])
    if (u-q)%2**min(2,l-1):return 0,req
    return min(l,3),req


def fast(job):
    shape,caps,order,bands=job
    p=split(shape)
    delta=dict(zip((5,7,11),caps))
    gross=p.prices(None,delta,0,order)
    perm=sorted(order,key=lambda n:core.mixed[n][2]!=0)
    for r,line in enumerate(bands):
        for j,d in enumerate(line):
            if not d:continue
            val=p.prices((r,j),delta,0,perm)
            for n in order:
                if core.mixed[n][2]==0:
                    gross[n]-=max(0,val[n]-1)*d.numerator//d.denominator
                    assert gross[n]>=0
    return gross


@cache
def price(row):
    how,data=row
    if how=="-":return m.m.prev.price(data)
    z,(job,flag,delta),extra=data
    assert z==0 and not flag and not delta and extra is None
    shape,caps,order,bands=job
    old,second=core.mixed[70],core.mixed[280]
    assert old==(1,0,1,1,0) and second==(3,0,1,1,0)
    terms=[]
    try:
        core.mixed[280]=(3,0,0,1,0)
        if how==3:
            perm=tuple(x for x in order if x!=70)+(70,)
            return core.task((shape,caps,perm,bands))|{70:0}
        binary=(((1,2),), ((1,1),(2,1)), ((3,2),))[how]
        for i,k in binary:
            for j,q in ((1,5),(2,1)):
                core.mixed[70]=(i,j,1,1,0)
                terms.append((k*q,core.task(job)))
    finally:
        core.mixed[70],core.mixed[280]=old,second
    assert sum(w for w,row in terms)==12
    return {n:(sum(w*row[n] for w,row in terms)+11)//12 for n in order}


def install():
    m.install()
    t.prev.positions=position
    core.allowed=allowed
    core.request=request
    if "--fast" in sys.argv:core.task=fast


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return data



def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
