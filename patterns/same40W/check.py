"""Grouping 70 and 210 on the digit of 40 in orientation 101."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price=m.price
tags=tuple(q+c for q in "013" for c in ("XBCL" if q=="1" else "XBCEDSF"))


def code_for(tag):
    assert tag in tags
    return (*m.prev.code_for("101")[:-1],tag,"101")


def allowed(n,r,code,u,c):
    if n==270 and code[-2][1] in "ELDSF":return r%6==0
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    q,path=params[-2]
    a,b,c,omit=m.position(z,t,j,k,params)
    saving=0
    if not z and path=="E" and t%2==0:omit=True
    if path in "ELDSF" and not z and not j:
        a+=200
        if path=="D" and t%4==1:saving=200
        if path=="S" and t%2==0:saving=200
        if path=="F":saving=40
    return a-saving,b,c,omit,saving


@cache
def cell(z,caps,a,b,c,omit,s):
    H,h,p,_=m.cell(z,caps,min(a,800),b,c,omit)
    if a>800:
        assert not z and a<=880
        p*=Q(1000-a,200)
    d=caps[0]
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    return H,h,p,credit


def request(k,code,cut):
    _,z,l,u,*rest=k
    if z or code[-2][1]!="E":return m.request(k,code,cut)
    job,strip,delta=m.prev.x.request(k,code,cut)
    assert not strip and not delta
    if any(t%4==3 for t in range(u,8,2**(l-1))):
        return 0,(3,),job
    assert job[2][-1]==70
    return 0,(),job


def install():
    m.install()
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
    assert set(data)=={k.replace("C","B") for k in tags}
    return {k:data[k.replace("C","B")] for k in tags}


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
