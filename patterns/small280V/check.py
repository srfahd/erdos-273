"""Small 280. Clip residual width in quarter 1 of region 0."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even420V import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six


def allowed(m,r,code,u,c):
    if m==420:return True
    if m==112 and code[-4]!=8:
        return r%2==1 if code[-4]==9 else r%16==2*code[-4]
    if m==280:return r%2==1
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,params)
    b+=int(t%8==params[-4])
    assert b+(0 if omit else 1+z)<=6
    return a,b,c,s,omit,large


@cache
def cell(z,caps,a,b,c,s,omit,large):
    if not large or a in (440,640,680,880) or z:
        return prev.cell(z,caps,a,b,c,s,omit,large)
    assert a in (600,800,1080)
    d,e,f=caps
    a+=8
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if a>=1000:
        assert omit
        return Q(max(0,800-d),1000-d),(Q(),)*8,Q(),credit
    H,h,p,_=prev.prev.prev.cell(z,caps,a,b,c,omit)
    return H,h,p,credit


def width(z,l,u,code):
    return 80+8*(code[-3]=="large") if not z and l>=3 and u%4==1 else 0


def request(k,code,cut):
    w=width(*k[1:4],code)
    fixed=(10,30,40,60,100,150)+(250,)*(code[-3]=="large")+(270,)*(code[-2][1] in "DF6")
    return w,fixed if w else (),prev.request(k,code,cut)


@cache
def price(req):
    w,fixed,original=req
    if not w:return prev.price(original)
    z,depths,(shape,caps,order,bands)=original
    assert z==0 and not depths and order[-1]==70
    rank=fixed+tuple(m for m in order if m not in fixed)
    task=shape,caps,rank,((Q(),)*4,)*2
    old=core.mixed.copy()
    rows=[]
    try:
        for h,n in ((1,160-w),(2,w)):
            for label,(a,b,c,d,e) in old.items():
                if label not in fixed:core.mixed[label]=a,b,max(c,h),d,e
            rows.append((n,core.task(task)))
    finally:
        core.mixed.update(old)
    return {i:(sum(n*r[i] for n,r in rows)+159)//160 for i in rank}|{70:0}


@cache
def factors(z,l,u,caps,code):
    bands,high,pure,_=t.envelope(z,l,u,caps,code)
    w=width(z,l,u,code)
    if not w:return bands,high,pure
    d,e,f=caps
    assert d<800
    for i in range(u,16,2**(l-1)):
        for j in range(9):
            a,b,c,s,omit,large=position(0,i,j,0,code[14:])
            assert omit
            expected=800+w+200*int(not j and code[-2][1]=="F")
            assert a+8*large==expected
    weights={}
    for (bits,k,outer),v in high.items():
        i,j,h=bits
        if not i:assert v==0
        val=high[(1,j,h),k,outer]
        weights[bits,k,outer]=val if i else -val*Q(w,800-d)
    return bands,weights,pure


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request
    core.factors=factors


def code_for(tag):
    a=prev.code_for(tag[:2])
    return (*a[:-3],int(tag[3:]) if len(tag)>3 else 8,
            {"L":"large","S":"small"}[tag[2]],*a[-2:])


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("0B 0F 0X 1B 1D 1F 1X 3B 3D 3F 3X 0D0 0D2 0D9 0DS".split())
    for q in "013":
        for path in "XBCDF":
            case=q+path
            if case=="0D":
                yield case+"S",data["0DS"]
                for i in "01239":
                    yield case+"L"+i,data["0D"+{"1":"0","3":"9"}.get(i,i)]
            else:
                for size in "SL":yield case+size,data[case.replace("C","B")]


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights():run(tag,bounds,cert)
