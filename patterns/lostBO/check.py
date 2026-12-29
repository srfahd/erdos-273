"""All four B/O geometries in 0101100 missing a row of region 1."""

from pathlib import Path
from functools import cache
from math import gcd,lcm
from fractions import Fraction as Q
import sys,gzip,json

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from octQ0 import check as prev

cuts=("331B","551B","331O","551O")
tags=("000","001","010","011","100","101","110","111A","111B","111C",
      "S","L0","L1","L2","bS","bH1","bH3","bQ0","bQ1","bQ2","bQ3")

def source(cut,tag):
    assert cut in cuts and tag in tags
    key=tag if tag.startswith("b") else "a"+tag
    if key.startswith("aL"):
        key="aL"
    if cut[-1]=="B":
        return here.parent/"fourB"/(cut[0]+key+".gz")
    if cut=="331O" and tag in ("111C","bQ0","bQ2"):
        return here/(cut+"-"+tag+".gz")
    prefix=cut[0]*2+"3O"
    if cut=="551O" and tag in ("bS","bQ0","bQ2"):
        prefix="555O"
    return here.parent/"fourO"/(prefix+"-"+key+".gz")

prev.install()
core,first = prev.core,prev.first

@cache
def geometry(z,l,u,cut):
    if l<=3:
        return prev.ordinary(z,l,u,cut)
    assert l==4 and z in (0,1) and 0<=u<8
    shape,mods = core.domain(cut)[z]
    n = len(shape[0])
    assert shape == ((128,)*n,5)
    fees={}
    for m in mods:
        count=min(n,243//gcd(243,m))*min(16,256//gcd(256,m))
        fees[m]=core.up(Q(count,lcm(m,256*243)))
    return ((16,)*n,5),fees

def allowed(m,r,code,u,c):
    if m in (108,162,486,96,192,256):
        return prev.prev.prev.nominal(m,r,code[:7],None,c)
    if code[11]=="R" and code[13]!="-":
        return prev.end.allowed(m,r,code[:14],u,c)
    return first.allowed(m,r,code[:13],u,c)

def positions(z,t,j,k,params):
    s,h,p,branch,mode,y,tag = params
    q=t%8
    L = (200 + 240*(z==0) + 8*(branch>=2) + 40*(q%2==p)
         + 200*(q%4==s) + 200*z*(q%2==h)
         + 200*(j==y and (z,mode) in ((0,"R"),(1,"L"))))
    q112 = 0 if tag.startswith("Q") else (int(tag[1]) if tag.startswith('H') else 8)
    q88 = int(tag[1]) if tag.startswith("Q") else 4
    b = int(q%2==0) + z*(1+(branch>=3 and j%3==0)) + int(q==q112)
    c = 1+z+int(q%4==q88)
    return L,b,c,0,0

def code_for(cut,tag):
    loss=tuple(81-len(core.domain(cut)[z][0][0]) for z in range(2))
    assert min(loss)>=0 and 1<=sum(loss)<=4
    if cut in cuts:
        assert loss==(0,1)
    if tag.startswith("b"):
        bits,branch,mode,y,spec = "111",4,"R",0,tag[1:]
        assert spec in prev.end.names
    elif tag in ("S","R","L0","L1","L2"):
        bits,branch,mode,y,spec = "111",4,tag[0],int(tag[1]) if len(tag)==2 else 0,"-"
    else:
        bits,branch,mode,y,spec = tag[:3]," ABCD".index(tag[3:] or " "),tag,0,"-"
    assert bits=="111" or not branch
    return (1,0,1,1,0,*loss,*map(int,bits),branch,mode,y,spec)

@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    d=code[5+z]
    ts=range(u,16,2**(l-1))
    rows=[[prev.prev.cell(z,caps,*positions(z,t,j,0,code[7:])) for t in ts] for j in range(9)]
    H=[]
    for a in range(1,5):
        seq=sorted(core.band(sorted(v[0] for v in row)[::2],a) for row in rows)
        assert seq[0]==seq[2]
        H.append((seq[0],(9*sum(seq[3:],Q())-d*seq[-1])/(54-d)))
    if l==4:
        # Exact binary rank 3 is empty in a single eighth.
        shape=geometry(z,l,u,cuts[0])[0]
        assert all(a>=4 for a,b in core.histogram(shape,core.A,core.J))
        H[2]=H[3]
    W={}
    for i,bits in enumerate(prev.prev.bits3):
        work=[sorted((r[1][i] for r in row),reverse=True) for row in rows]
        for a in range(l,5):
            vals=sorted(prev.prev.band(row,a) for row in work)
            W[bits,a,False]=vals[-1]
            W[bits,a,True]=(9*sum(vals[:6],Q())-d*vals[0])/(54-d)
    pure={}
    for a in range(1,5):
        m=1 if a==4 else 2**(5-max(a,l))
        vals=[sum(sorted((r[2] for r in row),reverse=True)[:m],Q())/m for row in rows]
        pure[a,False]=max(vals)
        pure[a,True]=(9*sum(vals,Q())-d*min(vals))/(81-d)
    credits=[sum((r[3] for r in row),Q()) for row in rows]
    credit=(9*sum(credits)-d*max(credits))/7776
    return tuple(zip(*H)),W,pure,credit

core.geometry=geometry
core.allowed=allowed
core.factors=lambda z,l,u,caps,code: envelope(z,l,u,caps,code)[:3]

def verify(cut,tag,cert,B):
    code = code_for(cut,tag)
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [first.request(k,code,cut) for k,v in keys]
    jobs = {k:first.price(k) for k in set(req)}
    count,old = core.check(code,cut,None,cert,B,jobs)
    weight = sum(v for k,v in keys)
    credit = sum(v*envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    return count,sum(g for k,g in req),old,extra,old+extra

def run():
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    B=core.revised(note,update)
    local={source(c,t) for c in cuts for t in tags if source(c,t).parent==here}
    assert local==set(here.glob("*.gz"))
    print("cut case tests grouped base credit margin")
    for cut in cuts:
        for tag in tags:
            if "--minimum" in sys.argv[4:] and (cut,tag)!=minimum:
                continue
            with gzip.open(source(cut,tag)) as stream:
                cert=json.load(stream)
            counts=verify(cut,tag,cert,B)
            print(cut,tag,*counts,flush=True)
            assert counts[-1]>0
            first.price.cache_clear()

minimum=("331O","110")

if __name__=="__main__":
    run()
