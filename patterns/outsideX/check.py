"""Place 270 in transformed region 5 and exclude region 3 for 540."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loc198X import check as m
from end3FS0 import check as mixed
core,cut,t,source=m.core,m.cut,m.t,m.source
request,price=m.request,m.price

# Quarter of 88, eighth of 112, half of 396, 180 in or out, mark at 352.
cases=tuple(k+h+d+"x" for k in ("0XL0","0XL2","3XL0") for h in "01"
            for d in "OH" if k+h!="3XL01")+("3XL01NX","3XL01OI","3XL01HI")


def code_for(tag):
    h,y=map(int,(tag[4],tag[-1]))
    assert tag[:-1] in cases and y in (0,1,2)
    mode,slot=tag[5:7]
    code=m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,mode,slot,*code[14:])


def allowed(n,a,code,v,c):
    if n==270:return a%6==3
    if n==540:return a%6 in (0,4,5)
    if n==198:return a%6==4
    if n==396:return a%6==4 and a%4==2*code[16]
    if not m.allowed(n,a,code,v,c):return False
    mode,slot=code[18:20]
    if n==180 and mode!="N":return (a%12==0)==(mode=="H")
    if n==352:
        if slot=="I":return a%16==6
        if slot=="X":return a%8!=6
    return True


def position(z,t,j,k,params):
    q,i,h,y,mode,slot=params[:6]
    assert q==i==9
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[6:])
    assert not s and large
    if z and j%3==y:c+=1+int(t%2==h)
    if mode=="H" and not z and not t%2 and not j%3:a+=200
    if slot=="I":
        if t%16==3:c+=1
    if z and j==0:b=min(4,b+1)
    return a,b,c,omit


@cache
def cell(z,caps,a,b,c,omit):
    if not z:return m.cell(z,caps,a,b,c,omit,0)
    assert not omit and a+8<=448 and b<=4 and c<=6
    return mixed.cell(z,caps,a+8,b,c,0,False,False,0,1)


def install():
    m.install()
    m.six.positions=position
    m.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:
        for y in "012":yield k+y,data[k]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
