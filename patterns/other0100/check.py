from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from octQ0 import check as t
from unionR1L import check as x
Q,core,six = t.Q,t.core,t.prev
cut = "555T"
tags = ("000","001","010","011","100","101","110","C","R","X")

def code_for(tag):
    # Select only the overlap correction for R in the legacy checker.
    return (1,int(tag=="R"),1,1,0,0,0,*([0]*7),tag)

def orientation(tag):
    return tuple(map(int,tag[:3] if tag[0].isnumeric() else "111"))

def allowed(m,r,code,u,c):
    if m in (108,162,486,96,192,256):
        return six.prev.nominal(m,r,code[:7],None,c)
    z = r%3+3*(r%2)
    tag = code[-1]
    s,h,p = orientation(tag)
    if m in (10,22,70,88):return r%2==0
    if m==250:return tag not in ("C","R","X") or r%2==int(tag=="C")
    if m==270:
        if tag not in ("R","X"):return True
        return (z==0)==(tag=="R")
    if m==28:return r%4==0
    if m==40:return r%8==2*s
    if m==100:return r%4==2*p
    if m==60:return z==0 and r%4==2*h
    if m in (30,150):return z==0
    if m in (42,66,126,210):return z==1
    return True

def position(z,t,j,k,params):
    q=t%8
    tag = params[-1]
    s,h,p = orientation(tag)
    a = (200+8*(tag in("R","X"))+240*(z==0)+40*(q%2==p)+200*(q%4==s)
         +200*(z==0 and q%2==h)+200*(tag=="R" and z==0 and j==0))
    b = int(q%2==0)+z*(1+(j%3==0))
    c = 1+z
    return a,b,c

@cache
def cell(z,caps,a,b,c):
    d,e,f=caps
    v=Q(200,1000-d)
    alpha = [1-Q(1000,p*(1000-r)) for p,r in zip((5,7,11),caps)]
    H=Q(max(0,min(a,800)-d),1000-d)
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    T=min(1-H,2*v)
    J = T*(Q(max(0,1000*(b+z)-7*e),7*(1000-e))-B)
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=((1-H)*(1-B)-J)*(1-C)
    assert 0<=pure<=1
    return H,tuple(high(*k) for k in six.bits3),pure,Q()

def physical(z,q,j,caps,params):
    return cell(z,caps,*position(z,q,j,0,params))

def correct(mat,l):
    if l<4:return mat
    return tuple(row[:2]+(row[3],)*2 for row in mat)

def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    req = x.request(k,code,cut)
    assert req[1:]==(0,Q())
    extra=None
    if z==1:
        extra = tuple(correct(r,l) for r in x.bands(l,u,(d,e,f),code))
    return z,req,extra

def price(req):
    z,job,extra=req
    vals=dict(x.union((*job,extra)))
    if z==0:vals[70]=0
    return vals

def install():
    t.install()
    x.physical=physical
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    req={request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0

if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    print("case tests margin")
    for tag in tags:run(tag,bounds)
