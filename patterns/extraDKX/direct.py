"""Literal addresses modulo 864 and positive-part checks for all five increments."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from mark400DKX import check as m
core=m.core
names=(490,630,660,1050,1470)


def transport(k,r,e):
    y=list(k)
    def swap(x):
        if r==6 and x%4==2:return x^4
        if e==5 and x%4==1:return x^4
        return x
    if y[1] in (0,1):
        if y[0]=='p' and y[2]==4:y[3]=swap(y[3])
        if y[0]=='D' and core.cells[y[3]][0]==4:y[2]=swap(y[2])
    return y


@cache
def verify(a,b,c,d,e,f):
    def B(x):return max(0,(1000*x-e)/(1000-e))
    def C(x):return max(0,(1000*x-f)/(1000-f))
    s,t=Q(b,7),Q(c,11)
    v=Q(200,1000-d)
    w=v-min(Q(160,1000-d),max(0,Q(d-a,1000-d)))
    assert v/5<=w<=v<=min(1,Q(1000-a,1000-d))
    assert 2*1000<=7*(1000-e)
    # Use only w/5 of the v/5 interval of 1050, and charge
    # zero whenever the initial positive part is still flat.
    A=(w*C(t)*Q(1000,1000-e) if 1000*(s+Q(2,7))>=e else Q())
    H=(v*B(s)*Q(1000,1000-f) if 1000*(t+Q(1,11))>=f else Q())
    lower=A/49,A/7,H/11,A/35,A/49
    for flags in product((False,True),repeat=4):
        # 490 is always active. Vary 630, 660, 1050, 1470.
        x=s+Q(2,7)
        y=t+Q(1,11)
        extra=Q(1+flags[3],49)+Q(flags[0],7)
        short=Q(flags[2],7)
        gain=w*C(t)*(B(x+extra)-B(x))
        gain+=w/5*C(t)*(B(x+extra+short)-B(x+extra))
        gain+=v*B(s)*(C(y+Q(flags[1],11))-C(y))
        assert gain>=sum(amount for active,amount in zip((True,*flags),lower) if active)
    return lower


def cost(r,h,cert,bounds):
    tag='3XL017'+str(r)+str(h)
    code=m.code_for(tag)
    jobs={}
    credit=Q()
    losses=Counter()
    cells=0
    for k,w in cert:
        if k[0]!='p':continue
        req=m.request(k,code,m.cut)
        if req not in jobs:jobs[req]=m.price(req)
        _,z,l,s,d,e,f,order=k
        credit+=w*m.t.envelope(z,l,s,(d,e,f),code)[3]
        if z!=1:continue
        for x in range(4,864,6):
            if x%2**l!=2*s:continue
            a=208+40*(x%4==2)+200*(x%8==2)+40*(x%16==2*h)
            b=1+(x%4==0)+(x%16==0)+(x%16==2*r)+(x%9==1)+(x%27==1)
            c=2+(x%8==6)+(x%32==14)+(x%9==4)*(1+(x%4==2))
            assert (a-8,b,c,False)==m.position(1,x//2%16,(x-1)//3%9,0,code[14:])
            cells+=1
            for n,gain in zip(names,verify(a,b,c,d,e,f)):
                assert gcd(n,144)==gcd(n,864)
                losses[n,x%gcd(n,144)]+=w*gain/864
    floors=[]
    def report(prices,w,gap):
        floors.append((gap+credit)*10**15//w)
        for n in names:
            R=[x for x in range(gcd(n,144)) if m.allowed(n,x,code,None,m.cut)]
            p={x:Q(prices[n][x],core.S) for x in R}
            original=max(p.values())
            gain=min([original]+[original-p[x]+losses[n,x] for x in R])
            floors.append(gain*10**15//w)
    count,_=core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    expected=next(s.split() for s in (here/'signed.txt').read_text().splitlines() if s.startswith(tag))
    assert [count,*floors,sum(floors)]==list(map(int,expected[1:]))
    print(tag,cells,*floors,sum(floors),flush=True)


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    archive=json.load(gzip.open(here/'weights.gz'))
    print("case cells base",*names,"margin")
    for r,h in product((2,4,6),(1,5)):
        cert=archive['4' if r==4 else '2']
        cost(r,h,[(transport(k,r,h),w) for k,w in cert],bounds)
    print("local patterns",16*verify.cache_info().currsize)
    print("PASS")
