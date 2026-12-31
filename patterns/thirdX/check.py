"""Exclude a common third for all four labels 126, 378, 198, 396."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from outsideX import check as prev
m=prev.m
core,cut,t,source,Q=m.core,m.cut,m.t,m.source,m.Q
request,price=m.request,m.price

# Quarter of 88, eighth of 112, half of 396, 180, 352, third of 180.
cases=tuple(k+d+"U" for k in ("0XL00","3XL00") for d in "CD")+tuple(
    k+d+"U" for k in ("0XL01","0XL20","0XL21") for d in "DRAEF")+tuple(
    "3XL01"+d for d in ("DN","DI","AN","AI","RU","EU","FU"))


def code_for(tag):
    h,u=map(int,(tag[4],tag[-1]))
    mode,slot=tag[5:7]
    assert tag[:-1] in cases and u in ((0,1,2) if mode in "EF" else (0,))
    code=m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,u,mode,slot,*code[14:])


def allowed(n,a,code,v,c):
    if n==270:return a%6==5
    if n==540:return a%6 in (0,4,5)
    if n==198:return a%6==4
    if n==396:return a%6==4 and a%4==2*code[16]
    if n==336:return a%12==4
    if not m.allowed(n,a,code,v,c):return False
    mode,slot=code[18:20]
    if n==180:
        if mode=="C":return a%12!=0
        return a%12==dict(D=0,R=6,A=11,E=4,F=10)[mode]
    if n==352:
        if slot=="I":return a%16==6
        if slot=="N":return a%8!=6
    return True


def position(z,t,j,k,params):
    q,i,h,u,mode,slot=params[:6]
    assert q==i==9
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[6:])
    assert not s and large
    if z and not j%3:c+=1+int(t%2==h)
    if mode in "DEF" and z==(mode!="D") and t%2==(mode=="F") and j%3==u:
        assert not omit
        a+=200
    if slot=="I" and t%16==3:c+=1
    if z and j==0:b+=1
    return a,b,c,omit


@cache
def cell(z,caps,a,b,c,omit):
    if not z:return m.cell(z,caps,a,b,c,omit,0)
    assert not omit and a+8<=648 and b<=5 and c<=6
    H,high,pure,_=m.mark.cell(z,caps,a+8,b,c,0,False,0,(0,None),shorten=False,rectangle=True)
    d,e,f=caps
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    W=Q(200-min(160,max(0,d-a-8)),1000-d)
    v=Q(200,1000-d)
    assert 0<W<=v<=1-H
    saving=C(0)*((1-H)*B(0)+W*(B(2)-B(0)))+B(0)*v*(C(1)-C(0))
    return H,high,pure,saving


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
        for u in ("012" if k[5] in "EF" else "0"):yield k+u,data[k]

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
