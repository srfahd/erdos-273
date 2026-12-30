"""The location of 420 relative to 88 forced by the quarter support of 150 and 210."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from sixQuarters import check as prev

core,b,cut=prev.core,prev.b,prev.cut
from itertools import combinations


def cases():
    for x in map(''.join,combinations('0123',3)):
        for y in map(''.join,combinations('0123',3)):
            if (x,y)==('012','012'):continue
            flip=lambda s:''.join(sorted(s.translate(str.maketrans('02','20'))))
            if (x,y)<=(flip(x),flip(y)):yield x,y


from joint378 import check as ref
from functools import cache
cell,six,Q=ref.cell,ref.six,ref.Q


def suffixes(bits,x,y):
    yield "199"
    if bits=="111" and x+"-"+y in ("013-013","013-123","023-012","023-013"):
        yield "009"
        if x+"-"+y=="023-013":
            yield from ("010","011")
        else:
            yield "019"
    else:
        yield "099"


tags=tuple(f"{bits}-{x}-{y}-{m}" for bits in ("101","111") for x,y in cases()
           for m in suffixes(bits,x,y))


def code_for(tag):
    name,m=tag.rsplit("-",1)
    code=prev.code_for(name)
    return code[:-2]+tuple(map(int,m))+code[-2:]


def allowed(m,r,code,u,c):
    half,p,w=code[-5:-2]
    if m in (126,198,330,336,378,462):return r%6==4
    if m in (112,250,280):return r%2==0
    if m==270:return r%6==0
    if m==240:return r%6 in (0,4)
    if m==420:return r%6==0 and r%4==2*half
    if m==88:return r%(2 if half else 4)==0
    if m==396:return r%6==4 and (w==9 or r%4==2*w)
    return prev.allowed(m,r,code[:-5]+code[-2:],u,c)


def position(z,t,j,k,params):
    half,p,w=params[3:-2]
    L,h,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    L+=8+200*(z==0 and j==0)
    h+=(z==1 and j%3==0)+(z==1 and j==k)
    c+=z==1 and j%3==p
    n=1+e+(z==0 and t%2==half)
    return L,h,c,n


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    b.envelope=envelope
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:envelope(z,l,u,caps,code)[:3]


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,1,2)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    assert all(r[0]==rows[0][0] for r in rows)
    bands=rows[0][0]
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def test(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[prev.request(k,code,cut) for k,v in keys]
    jobs={k:prev.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    prev.price.cache_clear()
    return tag,count,sum(len(depths)==2 for _,depths,_ in req),val,extra,val+extra


def certificates():
    orders,weights=json.load(gzip.open(here/"weights.gz"))
    assert set(weights)==set(tags)
    for tag in tags:
        cert=weights[tag]
        for k,w in cert:
            if k[0]=="p":
                assert 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
        yield tag,cert


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    print("case tests averages base credit margin")
    for tag,cert in certificates():
        row=test(tag,bounds,cert)
        print(*row,flush=True)
        assert row[-1]>0
