"""Close the branch with 270 by 42 and distinct digits of 70 and 210."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterDistinctV import check as prev
Q,core,six,cut=prev.Q,prev.core,prev.t.prev,prev.cut
cases=('D','R','Li','Lo','Fi0','Fi2','Fi4','Fo')

def code_for(tag):
    assert tag[0] in 'BC' and tag[1:] in cases
    code=prev.code_for(tag[0]+'30')
    return (*code[:-1],tag[1:],code[-1])

def allowed(m,r,code,u,c):
    case=code[-2]
    if m==352 and 'i' in case:return r%16==6
    if m==352 and 'o' in case:return r%8!=6
    if m==336 and len(case)==3:
        return r%16==2*int(case[-1]) and r%6==4
    return prev.allowed(m,r,code,u,c)

def position(z,t,j,k,params):
    case= params[-2]
    a,b,c=prev.position(z,t,j,k,params)
    c+=int('i' in case and t==3)
    if z==0:return a,b,c,0,5*(t%2==0)
    if len(case)==3:b+=int(t%8==int(case[-1]))
    y=j==int(params[-1][3]=='C')
    debit=0
    if y and case=='D' and t%4==1:debit=200
    if y and case[0]=='L' and t%2:debit=40
    lifts=10-5*int(case=='R' and y)-int(case[0]=='F' and t%2)
    return a-debit,b,c,debit,lifts

@cache
def cell(z,caps,a,b,c,debit,lifts):
    d,e,f=caps
    assert (z==0 and d<=448<=a) or (z==1 and d==208<=a)
    assert a<=888 and b<=5 and c<=4 and 0<=lifts<=10
    v=Q(200,1000-d)
    alpha=[1-Q(1000,p*(1000-t)) for p,t in zip((5,7,11),caps)]
    H=Q(min(a,800)-d,1000-d)
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    T=min(1-H,v*lifts/5)
    J=T*(Q(max(0,1000*(b+1)-7*e),7*(1000-e))-B)
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=((1-H)*(1-B)-J)*(1-C)
    if a>800:
        assert a==888 and lifts==0
        pure*=Q(112,200)
    assert 0<=pure<=1
    return H,tuple(high(*k) for k in six.bits3),pure,Q(debit,1000-d)

@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            data=position(1,q,j,0,code)
            U=1-cell(1,caps,*data)[0]
            T=min(U,v*data[-1]/5)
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
    return {t+s:data[s] for s in cases for t in 'BC'}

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
