"""Restricting 420 in R1 in quarter 3 with 396 on the half of 60 and 270 in R1."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price=prev.request,prev.price
raw=('3CL01011','3CL02021')
both=('09','90','92','94','41','43','47')
variants={'0':both+('21','23','27'),'1':both+('29',)}
cases=tuple(tag+h+s for tag in raw for h in '01' if h=='1' or tag[4]=='1' for s in variants[h])
assert len(cases)==len(set(cases))==26


def source(tag):
    return tag[8:]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    assert tag[:8] in raw
    a=prev.code_for(tag[:8])
    return (*a[:18],tag[8:],*a[18:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    if not z and not t%2 and not j%3 and a+8<=448:a+=200
    h,i,f=map(int,params[4])
    if z and t%8==i:b=min(5,b+1)
    if z and t%8==f and a+8<=608:a+=40
    if t==3:c+=1
    return a,b,c,s,omit,large,int(z and t%2==h)


@cache
def cell(z,caps,a,b,c,s,omit,large,extra):
    H,high,pure,saving=prev.pair.cell(z,caps,a,b,c,s,omit,large)
    if not extra:return H,high,pure,saving
    assert z==1
    H2,high,pure,_=prev.pair.m.mark.cell(z,caps,a+8,b,c,0,False,0,(extra,None),shorten=False,rectangle=bool(z))
    assert H==H2
    return H,high,pure,saving


def allowed(n,a,code,u,c):
    h,i,f=map(int,code[18])
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4 and (i==9 or a%16==2*i)
    if n==180:return a%12==0
    if n==400:return a%2==0 and (f==9 or a%16==2*f)
    if n==240:return a%6==0
    if n==352:return a%16==6
    if n==420:return a%12==4+6*h
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def omitted(tag):
    return (352,)+(336,)*(tag[9]!='9')


def install():
    prev.pair.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


from discount126Q.check import pair


@cache
def overlap(tag,z,l,u,d,e,f):
    if z!=1 or tag[1]!="C" or tag[4]!="1":return Q()
    b=1+int(l>=2 and not u%2)+int(l==4 and not u)+int(l==4 and u==int(tag[9]))
    c=2+int(l>=3 and u%4==3)
    n=1+int(l>=2 and u%2==int(tag[7]))
    tau=pair(b,c+n,e,f)-pair(b,c,e,f)
    assert tau>=0
    code=code_for(tag)
    def H(t,j):
        a=position(1,t,j,0,code[14:])[0]+8
        assert a<=648
        return Q(max(0,a-d),1000-d)
    return tau*sum(H(t,1)-H(t,0) for t in range(u,16,2**(l-1)))/864


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,allowed,position,omit=omitted(tag)))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    gain=sum(v*overlap(tag,z,l,u,d,e,f) for (_,z,l,u,d,e,f,order),v in keys)
    inc=gain*10**15//total
    return n,val,credit,sum(delta),inc,val+credit+sum(delta)+inc


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit increments overlap margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
