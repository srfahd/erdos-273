"""Place 352 in the quarter of 88 if 396 lies on the half of 60."""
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

# First four symbols identify 88 and 112. Then half of 396,
# 180, 352, eighth of 336, quarter of 280 and third of 180.
cases=("0XL01CN","0XL01DN","0XL21CN","0XL21DN",
       "3XL01CE","3XL01DE","3XL01CO","3XL01DO",
       "3XL01DS","3XL01RS","3XL01ES","3XL01FS","3XL01AS")


def tags():
    for k in cases:
        choices=("09","20","22","40","42","60","62") if k[5]=="A" else (
                ("09","29","49","69") if k=="0XL21CN" else ("99",))
        for iq in choices:
            for u in ("012" if k[5] in "EF" else "0"):
                yield k+iq+u


def code_for(tag):
    h,i,q,u=map(int,(tag[4],*tag[7:]))
    mode,slot=tag[5:7]
    assert tag in set(tags()) and h==1
    code=m.m.code_for(tag[:4])
    return (*code[:14],q,i,h,u,mode,slot,*code[14:])


def allowed(n,a,code,v,c):
    if n==270:return a%6==5
    if n==540:return a%6 in (0,4,5)
    if n==198:return a%6==4
    if n==396:return a%12==10
    q,i=code[14:16]
    if n==336:return a%12==4 and (i==9 or a%16==2*i)
    if not m.allowed(n,a,code,v,c):return False
    mode,slot=code[18:20]
    if n==180:
        if mode=="C":return a%12!=0
        return a%12==dict(D=0,R=6,A=11,E=4,F=10)[mode]
    if n==352:
        return dict(N=a%8!=0,E=a%4==0,O=a%8==2,S=a%2==1)[slot]
    return True


def position(z,t,j,k,params):
    q,i,h,u,mode,slot=params[:6]
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[6:])
    assert not s and large
    if z and j%3==1:c+=1+int(t%2==h)
    if mode in "DEF" and z==(mode!="D") and t%2==(mode=="F") and j%3==u:
        assert not omit
        a+=200
    if z:b=min(4,b+int(j==0)+int(t%8==i))
    return a,b,c,omit,int(t%4==q)


@cache
def cell(z,caps,a,b,c,omit,p):
    if not z:return m.cell(z,caps,a,b,c,omit,p)
    assert not omit and a+8<=648 and b<=4 and c<=5
    H,high,pure,_=m.mark.cell(z,caps,a+8,b,c,0,False,0,(p,None),shorten=False,rectangle=True)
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
    keys={k[:9] if k[5]=="A" else k[:7] for k in tags()}
    assert set(data)==keys
    for k in tags():yield k,data[k[:9] if k[5]=="A" else k[:7]]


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
