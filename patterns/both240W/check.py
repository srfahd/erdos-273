"""Use the common cut by 240 and 270 on the support of 70 in orientation 101."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
from ninth150W import check as prev
from functools import cache
cell=prev.cell
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
tags=tuple(q+h for q in "01" for h in "13")+tuple("3"+h+r for h in "13" for r in "XYKD")


def code_for(tag):
    assert tag[:-1] in tags
    code=m.code_for(tag[0]+"L")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    tag=code[-3][:-1]
    if n==240:return r%6==0 and r%16==2*int(tag[1])
    if n==336:return r%48==16 if tag.endswith("D") else r%12==4
    if n==112:
        if tag.endswith("K"):return r%4==2
        if tag.endswith("D"):return r%16==0
        return r%2==0
    if tag.endswith("X") and n==462:return r%6!=4
    if tag.endswith("Y") and n==600:return r%2==1
    if tag[-1] in "KD":
        if n==462:return r%6==4
        if n==600:return r%2==0
    if n in (378,396):return r%6==4
    return prev.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3][:-1]
    h=int(params[-3][-1])
    a,b,c,n,s=prev.position(z,t,j,k,params)
    if not z and t%8==int(tag[1]):
        if not j:s+=200
        else:a+=200
        n=0
    if z and j==h:b+=1
    if tag.endswith("D") and t%8==0:b=min(4,b+1+z)
    return a,b,c,n,s


def request(k,code,cut):
    _,z,l,u,*rest=k
    z0,depths,job=prev.request(k,code,cut)
    assert z0==z
    h=int(code[-3][1])
    return z,(l if not z and h in range(u,8,2**(l-1)) else 0),job


@cache
def price(row):
    z,how,job=row
    if z or how==0:return prev.price((z,(1 if z else 2,),job))
    shape,caps,order,bands=job
    if how==4:
        assert order[-1]==70
        return core.task(job)|{70:0}
    assert how in (1,2,3)
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    terms=[]
    try:
        split=2**(how-1)
        for i,k in ((how,4-split),(how+1,split)):
            if not k:continue
            for j,w in ((1,5),(2,1)):
                core.mixed[70]=(i,j,1,1,0)
                terms.append((k*w,core.task(job)))
    finally:
        core.mixed[70]=old
    assert sum(w for w,row in terms)==24
    return {n:(sum(w*r[n] for w,r in terms)+23)//24 for n in order}


def install():
    m.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {k+h:data[k] for k in tags for h in '01'}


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
