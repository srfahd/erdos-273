"""Insert the third of 180 and use all three possible thirds of 198."""
from functools import cache
from itertools import product
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch420DV import export as prior
base,m=prior.base,prior.m
Q=m.Q
original=m.t.envelope


def code_for(u,q,i,r):
    head=m.code_for('3FS0')
    assert head[14:]==(0,'small','3F','111')
    return (*head[:14],(q,i,r,4),u,3,*head[14:])


def allowed(n,a,code,v,cut):
    if not base.allowed(n,a,code,v,cut):return False
    q,i,r,h=code[14]
    if n==180:return a%12==0
    if n==198:return a%6==4
    if n==280:return a%8==2*q
    if n==336:return a%16==2*i
    if n==420:return a%12==r
    if n==462:return a%6==h
    return True


def position(z,t,j,k,params):
    quad,u,y=params[:3]
    a,b,c,s,omit,large,p,rect=prior.position(z,t,j,k,(quad,*params[3:]))
    if z:
        assert y in (0,1,2)
        c+=int(j%3==y)
    elif not t%2 and j%3==u:
        assert (a,s)==((600,40) if not j else (440,0))
        assert not omit and not large
        a+=200
    return a,b,c,s,omit,large,p,rect


@cache
def cell(z,caps,a,b,c,s,omit,large,p,rect):
    d,e,f=caps
    assert not large
    if not z:
        if a!=800 or omit:return prior.cell(z,caps,a,b,c,s,omit,large,p,rect)
        # 180 and 270 are both on this fibre. The lift 150 was removed.
        assert s==40 and not rect and b<=2 and c==1 and p<=2
        v=Q(200,1000-d)
        assert v<1
        def rem(n,u,k):return min(Q(1),Q((n-k)*1000,n*(1000-u)))
        Y,Z=rem(7,e,b),rem(11,f,c)
        pure=v*rem(7,e,b+1+p)*Z
        x=Q(1000,7*(1000-e))
        y=Q(1000,11*(1000-f))
        assert x<1 and y<1
        high=tuple(i*(1 if j else (Y-x)/(1-x))*(1 if k else (Z-y)/(1-y))
                   for i,j,k in m.six.bits3)
        return 1-v,high,pure,Q(40,1000-d)
    assert rect and not omit and not s and a<=640 and b+2<=6 and c+1<=10
    H,high,pure,old=prior.cell(z,caps,a,b,c,s,omit,large,p,rect)
    assert not old
    # The mixed intersection bound uses only 70, 210 and 330 as marks.
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    W=Q(200-min(160,max(0,d-a)),1000-d)
    v=Q(200,1000-d)
    assert 0<W<=v<=1-H
    credit=C(0)*((1-H)*B(0)+W*(B(2)-B(0)))+B(0)*v*(C(1)-C(0))
    return H,high,pure,credit


@cache
def envelope(z,l,u,caps,code):
    if z!=1:return original(z,l,u,caps,code)
    assert code[16]==3
    options=[original(z,l,u,caps,(*code[:16],j,*code[17:])) for j in range(3)]
    H=options[0][0]
    assert all(v[0]==H for v in options)
    assert options[1]==options[2]
    def upper(i):
        assert all(v[i].keys()==options[0][i].keys() for v in options)
        return {k:max(v[i][k] for v in options) for k in options[0][i]}
    return H,upper(1),upper(2),min(v[-1] for v in options)


def install():
    bounds,_,extra=base.setup()
    m.core.allowed=allowed
    m.six.positions=position
    m.six.cell=cell
    m.t.envelope=envelope
    return bounds,extra['q']['3FS0']


def compare(code,cert,bounds):
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    n,val=m.core.check(code,m.cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    def credit(region):
        amount=sum(v*envelope(z,l,u,(d,e,f),code)[3]
                   for (_,z,l,u,d,e,f,order),v in tests if z==region)
        return amount*10**15//weight
    a,b=credit(0),credit(1)
    assert a>=0 and b>=0
    return n,val,a,b,val+a+b


def cases():
    return product((0,1),(0,2),(2,4,6),(0,4,10))


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    bounds,cert=install()
    print('third180 quarter280 eighth336 residue420 tests base singleton intersection margin')
    for args in cases():
        result=compare(code_for(*args),cert,bounds)
        print(*args,*result,flush=True)
        assert result[-1]>0
