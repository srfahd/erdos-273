"""Force witnesses for 150 in all four quarters without restricting those of 210."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from unionMasks import check as prev

core,b,cut,Q=prev.core,prev.b,prev.cut,prev.Q
tags=tuple(f"{bits}-{i}{s}" for bits in ("101","111") for i in "013"
           for s in (("L0","L1","L3") if bits=="111" and i=="1" else ("L",))+("B","C"))


def code_for(tag):
    bits,m=tag.split("-")
    code=prev.code_for(bits+"-"+m[0]+"9")
    return code[:-2]+(m[1],int(m[2]) if len(m)==3 else 4)+code[-2:]


def allowed(m,r,code,u,c):
    if m==270:return r%6==(0 if code[-4]=="L" else 4)
    if m==88 and code[-3]!=4:return r%8==2*code[-3]
    return prev.allowed(m,r,code[:-4]+code[-2:],u,c)


def position(z,t,j,k,params):
    s,h,p,branch,slot,left,right=params
    a,b,(c,e,g)=prev.position(z,t,j,k,(s,h,p,left,right,z==1))
    add=(z,j)=={"L":(0,0),"B":(1,0),"C":(1,1)}[branch]
    return a+200*add,b,(c+int(t%4==slot),e,g)


@cache
def cell(z,caps,a,h,k):
    return (*prev.cell(z,caps,a,h,k)[:3],Q(max(0,a-1000),1000-caps[0]))


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            U=1-cell(1,caps,*position(1,q,j,0,code[7:]))[0]
            T=min(U,2*v)
            assert v<=T<=U
            row.append((1-T,U-T))
        rows.append(row)
    def matrix(k):
        columns=[]
        for a in range(1,5):
            r=[core.band(sorted((v[k] for v in row),reverse=bool(k)),a) for row in rows]
            r.sort(reverse=bool(k))
            assert r[0]==r[2]
            columns.append((r[0],sum(r[3:],Q())/6))
        return prev.ux.correct(tuple(zip(*columns)),l)
    return matrix(0),matrix(1)


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    H=b.envelope(z,l,u,caps,code)[0]
    job=(core.geometry(z,l,u,c)[0],caps,tuple(order),H)
    if z==1:
        return True,(job,0,Q(),strips(l,u,caps,code))
    return False,prev.prev.request(key,code,c)


def install():
    prev.prev.install()
    b.positions=position
    b.prev.prev.cell=cell
    core.allowed=allowed
    core.request=request


def source(tag):
    return here/(tag.replace("C","B")+".gz")


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(source(tag)))
    keys=[(k,w) for k,w in cert if k[0]=="p"]
    req=[request(key,code,cut) for key,w in keys]
    jobs={r:prev.price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(w for key,w in keys)
    credit=sum(w*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),w in keys)
    extra=credit*10**15//weight
    prev.prev.price.cache_clear()
    return tag,count,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {source(tag) for tag in tags}==set(here.glob("*.gz"))
    print("case tests base excess margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
