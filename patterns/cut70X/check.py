"""The class at 240 on H with the digit of 60."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from digitX import check as prev
Q,gr,core,t,cut,source=prev.Q,prev.gr,prev.core,prev.t,prev.cut,prev.source
price=prev.price
cases=tuple(k+e+i for k in prev.prev.cases for e in "0246"
            for i in ("0246" if k[:5]=="3XL01" and e!="0" else "9"))


def allowed(n,a,code,v,c):
    if n==336 and code[21]!=9:return a%12==4 and a%16==2*code[21]
    return prev.allowed(n,a,code,v,c)


def code_for(tag):
    assert tag in cases
    code=prev.code_for(tag[:-1]+"F")
    return (*code[:21],int(tag[-1]),*code[22:])


def position(z,t,j,k,params):
    a,b,c,omit,s=prev.position(z,t,j,k,params)
    assert not s
    if z and t%8==params[7]:b=min(5,b+1)
    if not z and t%8==params[6]:
        assert not omit and a in (640,840)
        omit=True
    return a,b,c,omit


@cache
def cell(z,caps,a,b,c,omit):
    if z or a!=840:return prev.cell(z,caps,a,b,c,omit)
    assert omit and caps[0]<800
    H,high,pure,_=gr.cell(z,caps,800,b,c,True)
    return H,high,pure*Q(152,200),Q()


def request(k,code,cut):
    w,fixed,(z,depths,job)=prev.request(k,code,cut)
    _,_,l,u=k[:4]
    e=code[20]
    if not z and u%2==0:
        assert not w
        if l in (1,2):depths=(2,3)
        elif l==3 and u==e%4:depths=(4,)
        elif l==4 and u==e:
            depths=()
            shape,caps,order,bands=job
            job=shape,caps,tuple(n for n in order if n!=70)+(70,),bands
    return w,fixed,(z,depths,job)


def install():
    prev.install()
    prev.prev.prev.prev.m.six.positions=position
    prev.prev.prev.prev.m.six.cell=cell
    core.request=request
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    old={k[:-1]+"9":c for k,c in prev.weights() if k[-1]=="F" and k[:-1]+"9" in cases}
    assert set(cases)==set(old)|set(data) and set(data)<=set(cases)
    assert len(data)==52 and len(cases)==66
    for tag in cases:yield tag,(data if tag in data else old)[tag]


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
