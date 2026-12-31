"""Simultaneous marks at 280 and 420 with 88 in quarter zero."""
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
raw=tuple(tag for tag in prev.cases if tag[0]=='0' and tag[1] in 'DF'
          and tag[4]==tag[6]!='0' and tag[5] in '03')


def split(tag):
    eighths='012346'
    if tag[3]=='0':
        if tag[7]=='0':return ('9099','9299','9499')
        coarse=('0909','2909','0049','0249','0449','2049','2449')
        return coarse+tuple('224'+f for f in eighths)
    if tag[7]=='0':
        coarse=('9009','9209','0409','2409')
        return coarse+tuple(p+'60'+f for p in '02' for f in eighths)
    coarse=('0009','0209','0409','0609','2209')
    return coarse+tuple('2'+k+'0'+f for k in '046' for f in eighths)


cases=tuple(tag+j for tag in raw for j in split(tag))
assert len(raw)==8 and len(cases)==len(set(cases))==110


def weights():
    with gzip.open(here/'weights.gz') as stream:index,lists=json.load(stream)
    assert set(index)=={tag.replace("F","D") for tag in cases}
    assert set(index.values())==set(range(len(lists)))
    for tag in cases:yield tag,lists[index[tag.replace("F","D")]]


def code_for(tag):
    assert tag[:8] in raw
    a=prev.code_for(tag[:8])
    return (*a[:18],tag[8:],*a[18:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    if not z and not t%2 and not j%3 and a+8<=448:a+=200
    h,i,r,f=map(int,params[4])
    if z and t%8==i:b=min(5,b+1)
    if z and t%8==f:a+=40
    if r!=9 and t==r:c+=1
    return a,b,c,s,omit,large,int(t%4==h)+int(not z and not t%2)


@cache
def cell(z,caps,a,b,c,s,omit,large,extra):
    H,high,pure,saving=prev.pair.cell(z,caps,a,b,c,s,omit,large)
    if not extra:return H,high,pure,saving
    assert not omit and a+8<=648
    H2,high,pure,_=prev.pair.m.mark.cell(z,caps,a+8,b,c,0,False,0,(extra,None),shorten=False,rectangle=bool(z))
    assert H==H2
    return H,high,pure,saving


def allowed(n,a,code,u,c):
    h,i,r,f=map(int,code[18])
    if n==462:return a%6==4
    if n==280:return a%4==0 and (h==9 or a%8==2*h)
    if n==336:return a%12==4 and (i==9 or a%16==2*i)
    if n==180:return a%12==0
    if n==400:return a%2==0 and (f==9 or a%16==2*f)
    if n==240:return a%6==0
    if n==352:return a%8==0 and (r==9 or a%16==2*r)
    if n==420:return a%12==0
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


def omitted(tag):
    return (336,)*(tag[9]!='9')+(352,)*(tag[10]!='9')


def install():
    prev.pair.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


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
    return n,val,credit,sum(delta),val+credit+sum(delta)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit increments margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
