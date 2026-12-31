"""An overlap with 198 and 396 on the third of 270."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
from discount126Q.check import pair
from functools import cache
raw=tuple(tag for tag in prev.cases if tag.startswith('0CL') and tag[4]==tag[6]!='0' and tag[5]=='0')
assert len(raw)==8


def suffixes(tag):
    if tag[3]==tag[7]=='0':return ('99',)
    return tuple(f+('0' if tag[3]+tag[7]=='21' and f in '13' else '9')
                 for f in ('01234' if tag[3]=='0' else '01236'))


cases=tuple(tag+s for tag in raw for s in suffixes(tag))


assert len(cases)==len(set(cases))==32


def source(tag):
    return tag[3]+tag[7:]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(data)==16 and set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    a=prev.code_for(tag[:8])
    return (*a[:18],*map(int,tag[8:]),*a[18:])


def position(z,t,j,k,params):
    r,s=params[4:6]
    a,b,c,d,omit,large=prev.position(z,t,j,k,(*params[:4],*params[6:]))
    if z and t%8==r and a+8<=608:a+=40
    if not z and not t%2 and not j%3:
        assert a==440
        a+=200
    assert b<=5
    if s!=9 and t==s:c+=1
    return a,b,c,d,omit,large,not z and not t%2


@cache
def cell(z,caps,a,b,c,s,omit,large,extra):
    H,high,pure,saving=prev.pair.cell(z,caps,a,b,c,s,omit,large)
    if not extra:return H,high,pure,saving
    assert not z and not omit and a+8<=648
    H2,high,pure,_=prev.pair.m.mark.cell(z,caps,a+8,b,c,0,False,0,(1,None),shorten=False,rectangle=False)
    assert H==H2
    return H,high,pure,saving


def allowed(n,a,code,u,c):
    r,s=code[18:20]
    if n==462:return a%6==4
    if n==180:return a%12==0
    if n==280:return a%4==0
    if n==336:return a%12==4
    if n==400:return a%2==0 and (r==9 or a%16==2*r)
    if n==352:return a%8==0 and (s==9 or a%16==2*s)
    if n==240:return a%6==0
    if n==420:return a%12==0
    return prev.allowed(n,a,(*code[:18],*code[20:]),u,c)


request,price=prev.request,prev.price


def install():
    prev.pair.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def omitted(tag):
    return (352,)*(tag[9]!='9')


@cache
def gain(tag,l,u,d,e,f):
    assert tag[1]=='C'
    if tag[4]!='1':return Q()
    q,i=map(int,(tag[0],tag[3]))
    b=1+int(l>=2 and not u%2)+int(l==4 and u==i)
    c=2+int(l>=3 and u%4==q)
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
