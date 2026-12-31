"""Two simultaneous unions in the remaining distinct-third case of 3XL0."""
from functools import cache
from pathlib import Path
from itertools import permutations
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterX import check as prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
m,cell,accel=prev.m,prev.cell,prev.accel
tags=tuple("3XL01"+y+w+s for y,w in permutations("012",2)
           for s in ("XN" if "0" in (y,w) else "XHO"))


def code_for(tag):
    h,y,w=map(int,tag[4:7])
    assert tag in tags
    code=m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,w,tag[7],*code[14:])


def allowed(n,a,code,v,c):
    if not prev.allowed(n,a,code,v,c):return False
    if n==180 and code[19] in "HO":return (a%12==0)==(code[19]=="H")
    return True


def position(z,t,j,k,params):
    q,i,h,y,w,s=params[:6]
    assert q==i==9 and y!=w and h==1
    a,b,c,omit=prev.position(z,t,j,k,(*params[:5],*params[6:]))
    if s!="X" and z and j==0:b=min(4,b+1)
    if s=="H" and not z and not t%2 and not j%3:
        assert a==440 and not omit
        a+=200
    return a,b,c,omit


def request(key,code,cut):
    _,z,l,u=key[:4]
    # Bit 0 combines 198 with 396. Bit 1 combines 126 with 378.
    flag=(int(z==1 and l>=2 and u%2==1)+2*int(z==1 and code[19]=="X"))
    return flag,m.request(key,code,cut)


@cache
def price(req):
    flag,original=req
    if not flag:return m.price(original)
    width,fixed,(z,depths,job)=original
    shape,caps,order,bands=job
    assert bands[0]==bands[1] and not width and not fixed and z==1 and depths==(1,)
    missing=(396,)*(flag&1)+(378,)*(flag>>1)
    order=tuple(n for n in order if n not in missing)+missing
    assert accel.mixed[198]==(1,2,0,0,1) and accel.mixed[396]==(2,2,0,0,1)
    assert accel.mixed[126]==(1,2,0,1,0) and accel.mixed[378]==(1,3,0,1,0)
    def trial(a,b):
        old=accel.mixed[198],accel.mixed[126]
        try:
            accel.mixed[198]=(1,a,0,0,1)
            accel.mixed[126]=(1,b,0,1,0)
            return accel.task((shape,caps,order,bands))
        finally:
            accel.mixed[198],accel.mixed[126]=old
    choices={1:((3,2,2),(3,1,2)),
             2:((5,2,2),(1,2,1)),
             3:((3,2,2),(2,1,2),(1,1,1))}
    rows=[(d,trial(a,b)) for d,a,b in choices[flag]]
    return {n:0 if n in missing else (sum(d*f[n] for d,f in rows)+5)//6 for n in order}


def install():
    prev.install()
    m.six.positions=position
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("XNHO")
    for tag in tags:yield tag,data[tag[-1]]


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
    return n,sum(k!=0 for k,r in req),sum(k==3 for k,r in req),val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests combined double base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
