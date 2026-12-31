"""Force 240 onto the digit of 40 through two different overlaps."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from lift270W import check as joint

first=joint.first
Q,t,prev,core,cut=first.Q,first.t,first.prev,first.core,first.cut


tags=tuple(p+q+r for p in "FC" for q in "01234" for r in "GJ")


def code_for(tag):
    assert tag in tags
    code=first.code_for("L309")
    return (*code[:-2],tag,*code[-2:])


def allowed(m,r,code,u,c):
    tag=code[-3]
    if m==240:return r%6==0 and r%16==2*int(tag[1])
    if m==600:return True
    return first.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=first.position(z,t,j,k,params)
    digit,e,kind=tag
    s=0
    if z:
        r=int(digit=="F" and t%2)
    else:
        r=1+int(digit=="F" and t%2)
        if digit=="C" and j==0 and t%2:s=40
        if t%8==int(e):
            if j:
                a+=200
                if kind=="G":s=40
            elif kind=="J":
                # Delete 240 only. The credit for 100 is not used here.
                a+=200
                s=200
    return a-s,b,c,s,r


@cache
def cell(z,caps,a,b,c,s,r):
    if z:
        return joint.cell(z,caps,a,b,c,s,r)
    d,e,f=caps
    assert d<=448<=a<=888
    H=Q(min(a,800)-d,1000-d)
    B,C=(Q(max(0,1000*n-p*k),p*(1000-k)) for n,p,k in ((b,7,e),(c,11,f)))
    J=Q(200-40*r,1000-d)*(Q(max(0,1000*(b+1)-7*e),7*(1000-e))-B)
    alpha=[1-Q(1000,p*(1000-k)) for p,k in zip((5,7,11),caps)]
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=((1-H)*(1-B)-J)*(1-C)
    assert 0<=pure<=1
    return H,tuple(high(*k) for k in t.prev.bits3),pure,Q(s,1000-d)


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    pairs=[]
    for q in range(u,8,2**(l-1)):
        entry=position(1,q,0,0,code)
        U=1-cell(1,caps,*entry)[0]
        T=min(U,(10-entry[-1])*v/5)
        assert v<=T<=U
        pairs.append((1-T,U-T))
    def matrix(k):
        ordered=sorted((x[k] for x in pairs),reverse=bool(k))
        row=tuple(core.band(ordered,a) for a in range(1,5))
        return prev.prev.correct((row,row),l)
    return matrix(0),matrix(1)


def request(key,code,cut):
    _,z,l,u=key[:4]
    tag=code[-3]
    r=0 if z else 1+int(tag[0]=="F" and l>=2 and u%2)
    return r,prev.request(key,code,cut)


@cache
def price(req):
    r,data=req
    if not r:return prev.price(data)
    z,(job,flag,delta),extra=data
    assert z==0 and not flag and not delta and extra is None
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    full=core.task(job)
    try:
        core.mixed[70]=(1,0,2,1,0)
        other=core.task(job)
    finally:
        core.mixed[70]=old
    return {m:((4-r)*full[m]+r*other[m]+3)//4 for m in full}



def install():
    first.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    t.prev.positions=position
    t.prev.cell=cell
    prev.strips=strips
    core.allowed=allowed
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in tests}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:cert=json.load(stream)
    return {tag:cert for tag in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
