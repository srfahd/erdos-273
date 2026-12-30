"""Simultaneous absences and overlaps of pure moduli in the distinct case."""
from collections import Counter
from itertools import combinations,product
from math import gcd,lcm
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from meetDistinctV import check as t

core=t.core
scale=10**15
physical={10,22,28,30,40,42,60,66,70,88,100}
U=set(core.mixed)-physical
S={112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600}
fixed={112,126,150,198,210,240,250,270,280,330,336,378,396,420,462,600}
pure=set(core.domain("555T")[0][1])
assert len(U)==506 and S<=U and fixed<=U and len(pure)==27
four={432,576,1152,1296}
P=10368
others=(2592,3456,10368)
seven=four|set(others)
assert seven<=pure and all(P%m==0 and m%6==0 for m in seven)


def run(case,bounds):
    # No target. The mixed and pure addresses are those of quarterDistinctV.
    code=t.code_for(case+"-9-3-0")
    cert=t.weights()[case+"-9-3-180"]
    req={core.request(k,code,t.cut) for k,v in cert if k[0]=="p"}
    jobs={r:t.prev.prev.price(r) for r in req}
    output=[]
    n,b=core.check(code,t.cut,None,cert,bounds,jobs,report=lambda *p:output.append(p))
    (p,w,gap),=output
    assert b==gap*scale//w and b<0 and w>0
    assert set(p)==pure|set(core.mixed)
    def norm(x):return int(x*scale//(w*core.S))
    price={}
    for m,row in p.items():
        permitted=[r for r in range(gcd(m,144)) if core.allowed(m,r,code,None,t.cut)]
        assert permitted==[r for r in range(gcd(m,144)) if t.prev.allowed(m,r,code,None,t.cut)]
        if m in pure|U-fixed:
            assert len(permitted)==gcd(m,144)
            assert all(row[r]>=0 for r in permitted)
            price[m]=max(row[r] for r in permitted)
    print(case,"tests",n,"base",b,flush=True)
    for name,A,min_count in (("U",U,344),("S",S,15),("pure",pure,10)):
        costs=sorted(norm(price[m]) for m in A-fixed)
        k=0
        while k<len(costs) and b+sum(costs[:k+1])<=0:k+=1
        assert len(A)-k>=min_count
        print(name,"present",len(A)-k,"margin",b+sum(costs[:k+1]))
    compulsory={m for m,x in price.items() if b+norm(x)>0}
    assert four|{768,2592}<=compulsory
    print("forced",len(compulsory),*sorted(compulsory))
    def cost(m,parity):
        return max(p[m][r] for r in range(parity,gcd(m,144),2))
    def deduction(m,parity):return norm(price[m]-cost(m,parity))
    small={m for m in compulsory if b+deduction(m,0)>0}
    large={m for m in compulsory if b+deduction(m,1)>0}
    assert small==four
    print("small",*sorted(small))
    print("large",*sorted(large))
    weight=Counter()
    for k,v in cert:
        if k[0]=="p":
            z,l,u=k[1:4]
            weight[z,u]+=v
            if z>=3:
                assert l==1 and (z,u) in ((3,0),(3,3),(5,0))
                fees=core.geometry(z,l,u,t.cut)[1]
                for m in seven:assert fees[m]*m>=core.S
    lo=min(weight[3,0]+weight[3,3],weight[5,0])
    def loss(period):return lo*scale//(w*period)
    assert b+loss(2592)>0
    disjoint=sorted((m,d) for m,d in combinations(sorted(four),2) if b+loss(lcm(m,d))>0)
    assert disjoint==[(432,576),(432,1296),(576,1152)]
    print("period 2592",loss(2592),"margin",b+loss(2592))
    # If both remaining edges disjoint from one another occur, their two
    # intersection losses can be counted simultaneously.
    crossed=b+loss(lcm(432,1152))+loss(lcm(576,1296))
    assert crossed>0
    print("crossed margin",crossed)
    family=b+weight[3,3]*scale//(w*2*576)
    assert family>0
    print("column family margin",family)
    charge=loss(P)
    assert charge>0 and -b//charge==3
    print("one residue",charge,"singleton minima",*[P//m-3 for m in sorted(four)])
    print("small flags, remaining budget, total, loss limit, exposed, private")
    for flags in product((0,1),repeat=3):
        outside={m for m,x in zip(others,flags) if not x}
        active=seven-outside
        budget=-b-sum(deduction(m,0) for m in outside)
        key="".join(map(str,flags))
        if budget<0:
            print(key,budget,"excluded")
            continue
        total=sum(P//m for m in active)
        lost=budget//charge
        print(key,budget,total,lost,total-lost,total-2*lost)
        assert any(flags) and total-2*lost>=60
    print("PASS",case,flush=True)


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    t.install()
    for case in "BC":run(case,bounds)
