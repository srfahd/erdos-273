"""Eliminate every permitted address for 180 outside R0 on the half of 28."""
from pathlib import Path
from functools import cache
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from end3FS0 import check as prev
base,m,Q=prev.base,prev.m,prev.Q
unmarked=(9,9,99,4)


def code_for(tag,out,third=9,quad=unmarked,index=3):
    code=m.code_for(tag)
    assert quad==unmarked and index==3 and tag!='3FS0'
    return (*code[:14],quad,out,third,index,*code[14:])



def allowed(n,a,code,v,c):
    if not base.allowed(n,a,code,v,c):return False
    if n==198 or n==462:return a%6==4
    if n==180:
        out=code[15]
        if out=='S':return a%6==5
        if out=='R':return a%6==4
        assert out in ('H','K')
        return a%12==(4 if out=='H' else 10)
    return True




def position(z,t,j,k,params):
    quad,out,third,index=params[:4]
    a,b,c,s,omit,large,p,r=prev.prior.position(z,t,j,k,(quad,*params[4:]))
    if z:
        assert index in (0,1,2)
        c+=int(j%3==index)
        if out in ('H','K') and t%2==(out=='K') and j%3==third:a+=200
    assert not p and r==z
    return a,b,c,s,omit,large,p,r


cell=prev.cell


@cache
def envelope(z,l,u,caps,code):
    if z!=1:return prev.original(z,l,u,caps,code)
    assert code[17]==3
    options=[prev.original(z,l,u,caps,(*code[:17],j,*code[18:])) for j in range(3)]
    H=options[0][0]
    assert all(v[0]==H for v in options)
    def upper(i):
        assert all(v[i].keys()==options[0][i].keys() for v in options)
        return {k:max(v[i][k] for v in options) for k in options[0][i]}
    return H,upper(1),upper(2),min(v[-1] for v in options)



def install():
    bounds,original,extra=base.setup()
    m.core.allowed=allowed
    m.six.positions=position
    m.six.cell=cell
    m.t.envelope=envelope
    return bounds,original,extra



def compare(code,cert,bounds,report=None):
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    n,val=m.core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    def credit(region):
        amount=sum(v*envelope(z,l,u,(d,e,f),code)[3]
                   for (_,z,l,u,d,e,f,order),v in tests if z==region)
        return amount*10**15//weight
    a,b=credit(0),credit(1)
    assert a>=0 and b>=0
    return n,val,a,b,val+a+b

def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    used=set()
    for tag in base.first.tags:
        if tag=="3FS0":continue
        for out in ("SHK" if tag[1]=="D" else "SR"):
            key=tag.replace("CS","BS")+out
            for third in ((0,1) if out in "HK" else (9,)):
                used.add(key)
                yield tag,out,third,data[key]
    assert set(data)==used and len(data)==19


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    bounds,_,_=install()
    print("case location third tests base singleton intersection margin")
    for tag,out,third,cert in weights():
        result=compare(code_for(tag,out,third),cert,bounds)
        print(tag,out,third,*result,flush=True)
        assert result[-1]>0
