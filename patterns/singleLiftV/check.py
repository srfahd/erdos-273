"""The final digit of 210 opposite the shared digit of 40 and 270."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterDistinctV import check as prev
from leftDigitsV import check as left
Q,core,six,cut=prev.Q,prev.core,prev.t.prev,prev.cut
cases=('3003','3023','3043','309X')

def code_for(tag):
    assert tag in cases
    code=prev.code_for("L"+tag[:2])
    return (1,0,*code[2:-1],tag,code[-1])

def allowed(m,r,code,u,c):
    case=code[-2]
    if m==352:
        if case[3]=='X':return r%8!=2*int(case[0])
        return r%16==2*int(case[3])
    if m==336 and case[2]!='9':
        return r%16==2*int(case[2]) and r%6==4
    return prev.allowed(m,r,code,u,c)

def position(z,t,j,k,params):
    case=params[-2]
    a,b,c=prev.position(z,t,j,k,params)
    c+=int(case[3]!='X' and t==int(case[3]))
    b+=int(z==1 and t%8==int(case[2]))
    debit=200*int(z==0 and j==0 and t%4==1)
    return a-debit,b,c,debit,t%2

def length(U,v,odd):
    return min(U,9*v/5 if odd else 2*v)

@cache
def cell(z,caps,a,b,c,debit,odd):
    if z==0:return left.cell(z,caps,a,b,c,debit,odd)
    assert z==1 and not debit and caps[0]<=a<=800 and b<=5 and c<=9
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=length(U,r,odd)
    def B(i):
        return max(0,b+i-Q(7*e,1000))*v
    def C(i):
        return max(0,c+i-Q(11*f,1000))*w
    def k(i,j):
        return v*w*max(0,1-max(0,Q(7*e,1000)-b-i)-max(0,Q(11*f,1000)-c-j))
    V,W=B(0),C(0)
    D,F=B(1)-V,C(1)-W
    assert 0<=D<=1-v-V and 0<=F<=1-w-W and r<=T<=U
    k0=k(0,0)
    kL=k(0,1)-k0
    kE=k(1,0)-k0
    budget=(1-V-D)*(1-W-F)
    assert 0<=k0<=k0+kL<=k0+kL+kE<=v*w<=budget
    slack=budget-k0-kL
    cross=min(D*F,slack)
    kE=min(kE,slack-cross)
    assert k0+kL+kE+cross<=budget
    def joint(X,Y,Z):
        return max(Q(),(Y*Z-k0)*X-(Z*D+kE)*T-(Y*F+kL-D*F+cross)*r)
    def high(i,j,l):
        normal=1-r,1-v,1-w
        widths=tuple(p-(0 if bit else loss) for p,bit,loss in zip(normal,(i,j,l),(H,V,W)))
        X,Y,Z=widths
        if not all(normal):return core.prod(x/y if y else 1 for x,y in zip(widths,normal))
        if not j and not l:
            if i:return max(Q(),Y*Z-k0)/((1-v)*(1-w))
            return joint(X,Y,Z)/core.prod(normal)
        mass=X*Y*Z
        if not i and not j:mass-=T*D*Z
        if not i and not l:mass-=r*F*Y
        return max(Q(),mass)/core.prod(normal)
    coeff=tuple(high(*bits) for bits in six.bits3)
    pure=joint(U,1-V,1-W)
    credit=Q()
    assert 0<=pure<=1 and all(0<=x<=1 for x in coeff)
    return H,coeff,pure,credit


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            data=position(1,q,j,0,code)
            U=1-cell(1,caps,*data)[0]
            T=length(U,v,data[-1])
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
        return prev.prev.prev.correct(tuple(zip(*columns)),l)
    return matrix(0),matrix(1)

def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    req=prev.x.request(k,code,cut)
    assert req[1:]==(0,Q())
    omit=z==0 and u%2==1
    if z==0:assert l>=2
    if omit:assert order[-1]==70
    return omit,(z,req,strips(l,u,(d,e,f),code) if z==1 else None)

def price(req):
    omit,data=req
    base=prev.prev.price(data)
    if omit:base[70]=0
    return base

def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)==set(cases)
    return {tag:data[tag] for tag in cases}

def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*prev.t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0

if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
