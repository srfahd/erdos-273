"""A gain from preserving the overlap of 270 and 126 in the zero rank of 5."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from common0Q import check as prev
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
cell,price,request=prev.cell,prev.price,prev.request
install,allowed,code_for,position=prev.install,prev.allowed,prev.code_for,prev.position
cases=tuple(tag+'90' for tag in prev.prev.cases if tag[:3]=='0BL' and tag[4:7]=='131')
assert len(cases)==4


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:yield k,data[k]


@cache
def pair(b,c,e,f):
    v=Q(1000,7*(1000-e))
    w=Q(1000,11*(1000-f))
    A=v*(b-Q(7*e,1000))
    D=w*(c-Q(11*f,1000))
    return max(y*A+x*D+min(x,v)*min(y,w)
               for x in (Q(),v,Q(1)) for y in (Q(),w,Q(1)))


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
    n,val,credit,delta,old=prev.compare(tag,cert,bounds)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    total=sum(v for k,v in keys)
    extra=sum(v*gain(tag,l,u,d,e,f) for (_,z,l,u,d,e,f,order),v in keys if z==1)
    amount=extra*10**15//total
    assert amount>=0
    return n,val,credit,delta,amount,old+amount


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
