"""An overlap with 126 on ninth 0 and 378 on ninth 3 in quarter 3."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
cell=prev.pair.cell
from discount126Q.check import pair
from functools import cache
raw=tuple(tag for tag in prev.cases if tag.startswith('3BL0131'))
assert raw==('3BL01310','3BL01311')
suffixes=('909','929','949','099','239','439','213','218','413','418')
cases=(raw[0]+'999',)+tuple(raw[1]+s for s in suffixes)
assert len(cases)==len(set(cases))==11


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:yield k,data[k]


def code_for(tag):
    a=prev.code_for(tag[:8])
    return (*a[:18],*map(int,tag[8:]),*a[18:])


def position(z,t,j,k,params):
    i,r,s=params[4:7]
    a,b,c,d,omit,large=prev.position(z,t,j,k,(*params[:4],*params[7:]))
    if z and t%8==r and a+8<=608:a+=40
    if z and t%8==i:b=min(5,b+1)
    if not z and not t%2 and not j%3:
        assert a==440
        a+=200
    assert b<=5
    if s==3 and t==s:c+=1
    return a,b,c,d,omit,large


def allowed(n,a,code,u,c):
    i,r,s=code[18:21]
    if n==462:return a%6==4
    if n==180:return a%12==0
    if n==280:return a%4==0
    if n==336:return a%12==4 and (i==9 or a%16==2*i)
    if n==400:return a%2==0 and (r==9 or a%16==2*r)
    if n==352 and s!=9:return a%8!=6 if s==8 else a%16==2*s
    return prev.allowed(n,a,(*code[:18],*code[21:]),u,c)


request,price=prev.request,prev.price


def install():
    prev.pair.install()
    six.positions=position
    core.allowed=allowed
    core.request=request


def omitted(tag):
    return (336,)*(tag[8]!='9')+(352,)*(tag[10]=='3')


@cache
def gain(tag,l,u,d,e,f):
    assert tag[1]=='B' and tag[4:7]=='131'
    q,i,k=map(int,(tag[0],tag[3],tag[8]))
    b=1+int(l>=2 and not u%2)+int(l==4 and u==i)+int(l==4 and u==k)
    c=2+int(l>=3 and u%4==q)
    tau=pair(b+1,c,e,f)-pair(b,c,e,f)
    assert tau>=0
    code=code_for(tag)
    def H(t,j):
        a=position(1,t,j,0,code[14:])[0]+8
        assert a<=648
        return Q(max(0,a-d),1000-d)
    return tau*sum(H(t,0)-H(t,1) for t in range(u,16,2**(l-1)))/864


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
    extra=sum(v*gain(tag,l,u,d,e,f) for (_,z,l,u,d,e,f,order),v in keys if z==1)
    amount=extra*10**15//total
    assert amount>=0
    return n,val,credit,sum(delta),amount,val+credit+sum(delta)+amount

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
