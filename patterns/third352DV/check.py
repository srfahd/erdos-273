"""Locating 352 in the quarter of 88 in case 30."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all296DV import check as prev
m,core,t,cut,types=prev.m,prev.core,prev.t,prev.cut,prev.types
request,price,cell=prev.request,prev.price,prev.cell
raw=tuple(tag for tag in m.cases if tag[0]=='3' and tag[1]!='B' and tag[4]==tag[6]!='0' and not int(tag[5])%3)
assert len(raw)==8


def split(tag):
    if tag[7]=="0":return ("999",)
    if tag[1] in "DF":return ("909","920","921","949","099","210","211","239","410","411","439")
    return ("909","929","949","099","219","239","410","411","439")


cases=tuple(tag+s[:2]+j+s[2] for tag in raw for s in split(tag) for j in ('01' if tag[1] in 'DF' else '0'))
assert len(cases)==len(set(cases))==68


def source(tag):
    return m.m.source(tag[1])+tag[7:10]+tag[11]


def code_for(tag):
    code=m.code_for(tag[:8])
    return (*code[:18],tag[8:],*code[18:])


def position(z,t,j,k,params):
    a,b,c,s,drop,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    r,f,y,digit=params[4]
    if not z and not t%2 and j%3==int(y) and a==440:a+=200
    if z and str(t%8)==r:b=min(5,b+1)
    if z and str(t%8)==f and a+8<=608:a+=40
    assert b<=5 and c<=5
    return a,b,c,s,drop,large


def allowed(n,a,code,u,c):
    r,f,y,s=code[18]
    if n==336:return a%12==4 and (r=='9' or a%16==2*int(r))
    if n==240:return a%6==0
    if n==180:return a%12==0
    if n==400:return a%2==0 and (f=='9' or a%16==2*int(f))
    if n==352:return a%8!=6 and (s=="9" or a%2==int(s))
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def install():
    prev.install()
    m.six.positions=position
    core.allowed=allowed


from discount126Q.check import pair
from functools import cache
Q=prev.Q


@cache
def overlap(tag,z,l,u,d,e,f):
    if z!=1 or tag[1]!="C" or tag[4]!="1":return Q()
    b=1+int(l>=2 and not u%2)+int(l==4 and not u)+int(l==4 and u==int(tag[8]))
    c=2+int(l>=3 and u%4==3)
    tau=pair(b,c+1,e,f)-pair(b,c,e,f)
    assert tau>=0
    code=code_for(tag)
    def H(t,j):
        a=position(1,t,j,0,code[14:])[0]+8
        assert a<=648
        return Q(max(0,a-d),1000-d)
    return tau*sum(H(t,1)-H(t,0) for t in range(u,16,2**(l-1)))/864


def compare(tag,cert,bounds):
    code=code_for(tag)
    omit=(336,) if tag[8]!="9" else ()
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(prev.gains(keys,code,prices,w,allowed,position,omit))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    gain=sum(v*overlap(tag,z,l,u,d,e,f) for (_,z,l,u,d,e,f,order),v in keys)
    inc=gain*10**15//total
    return n,val,credit,sum(delta),inc,val+credit+sum(delta)+inc



def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(data)==22 and set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit gains overlap margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
