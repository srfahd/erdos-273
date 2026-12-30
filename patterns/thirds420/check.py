"""Testing 420 in the region of 42 in the remaining pairs of triples."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from joint378 import check as ref

core,b,cut=ref.core,ref.b,ref.cut
prev,six,Q=ref.prev,ref.six,ref.Q
from thirds33.check import cases


def certificates():
    orders,weights=json.load(gzip.open(here/"weights.gz"))
    for cert in weights.values():
        for k,w in cert:
            if k[0]=="p":
                assert 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
    return weights


def cases396(ori,x,y,rid):
    if (ori,x,y) in (("111","023","012"),("111","023","013")) and rid in ('302', '311'):
        return [f"{h}{j}" for h in range(2) for j in range(2+int(rid[1]))]
    return ["88"]


def validate(tags):
    assert set(tags)=={f"{ori}-{x}-{y}-{rid}{suffix}" for ori in ("101","111")
                       for x,y in cases() if x!="012" or y!="012"
                       for rid in ('032', '132', '232', '302', '310', '311') for suffix in cases396(ori,x,y,rid)}


def code_for(tag):
    name,v=tag.rsplit("-",1)
    code=prev.code_for(name)
    return code[:-2]+tuple(map(int,v))+code[-2:]


def allowed(m,r,code,u,c):
    if m==88:return r%8==2*code[-7]
    if m in (112,250,280):return r%2==0
    if m==240:return r%6 in (0,4)
    if m==270:return r%6==0
    if m==420:return r%6==4 and (code[-5]==2 or r%4==2*code[-5])
    if m==396:return r%6==4 and (code[-4]==8 or r%4==2*code[-4])
    if m in (126,198,330,336,378,462):return r%6==4
    return prev.allowed(m,r,code[:-7]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,0,params[:3]+params[-2:])
    a=L+8+200*(z==0 and j==0)
    b=h+int(z==1 and j%3==0)+int(z==1 and j==k)
    c+=int(t%4==params[3])+int(z==1 and j%3==params[4])
    c+=int(z==1 and (t%2,j%3)==params[6:8])
    n=1+e+(z==1 and t%2==params[5])
    return a,b,c,min(n,6-b)


def install():
    ref.here=here
    ref.position=position
    ref.allowed=allowed
    ref.code_for=code_for
    ref.envelope=envelope
    ref.install()


cell=ref.cell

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

def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req=[prev.request(k,code,cut) for k,v in keys]
    jobs={r:prev.price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    prev.price.cache_clear()
    return tag,count,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    weights=certificates()
    validate(weights)
    print("case tests base credit margin")
    for tag,cert in weights.items():
        row=run(tag,bounds,cert)
        print(*row,flush=True)
        assert row[-1]>0
