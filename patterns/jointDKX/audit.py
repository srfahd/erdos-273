"""Direct deletion of both mixed labels. Check all local exception types."""
from fractions import Fraction as Q
from math import gcd,lcm,ceil
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
m,core,P=check.m,check.core,check.P


def local(U,V,D,W):
    # For pure cells charge at most the incidence count minus one half
    # per incidence that fails to give its class a private point.
    count=0
    for p in range(9):
        for x,y,both in product((False,True),repeat=3):
            # x,y,both denote a covered-by-1008-only, 270-only, or
            # jointly covered exception after ignoring the p pure labels.
            if p==0:
                cost=U+V-D if x and y else U if x else V if y else D if both else 0
                paid=U*int(x or y)+(V-U)*y+(U-D)*int((x and y) or both)
                assert cost<=paid
                count+=1
                continue
            for other in (False,True):
                single=p==1 and other
                cost=W if other else U+V
                assert 2*cost<=(p+int(single))*W
                count+=1
    return count


def audit(tag,cert,bounds):
    code=m.code_for(tag)
    jobs={}
    weight=0
    reg={3:0,5:0}
    u={3:Q(),5:Q()}
    V=D=credit=Q()
    for key,v in cert:
        if key[0]!='p':continue
        weight+=v
        _,z,l,t,d,e,f,order=key
        req=m.request(key,code,m.cut)
        if req not in jobs:jobs[req]={**m.price(req),270:0,1008:0}
        credit+=v*m.t.envelope(z,l,t,(d,e,f),code)[3]
        if z in reg:
            reg[z]+=v
            u[z]+=Q(v*1000*P,(1000-e)*lcm(P,1008))
            if z==5:
                V+=Q(v*1000*P,(1000-d)*lcm(P,270))
                D+=Q(v*1000**2*P,(1000-d)*(1000-e)*lcm(P,270,1008))
    U=max(u.values())
    result={}
    def report(prices,w,g):
        assert weight==w and not any(prices[270].values()) and not any(prices[1008].values())
        # No enumeration of flags. Each non-small member of J saves
        # at least U per foregone pure incidence.
        due=(g+credit)*P
        for n in check.J:
            full=prices[n]
            R=[x for x in range(144) if m.allowed(n,x,code,None,m.cut)]
            top=max(full[x] for x in R)
            for x in R:
                if x%6 in (3,5):assert n*full[x]>=reg[x%6]*core.S
                elif n in check.J[5:]:assert (top-full[x])*n>=core.S*U
            if n in check.J[5:]:assert top*n>=core.S*U
        reduced=due-47*9*(V-U)-(P//lcm(144,54))*(U-D)
        result[tag]=sum(P//n for n in check.J)+ceil(reduced/U)
    core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    return result[tag],sum(local(U,V,D,w) for w in reg.values())


def run(bounds):
    tot=0
    results={}
    for tag,cert in check.weights():
        k,n=audit(tag,cert,bounds)
        results[tag]=k
        tot+=n
    for mode in ('fast','signed'):
        lines=(check.here/(mode+'.txt')).read_text().splitlines()[1:15]
        assert results=={line.split()[0]:int(line.split()[-1]) for line in lines}
    print('cases',len(results),'local checks',tot,'least',min(results.values()))
    print('PASS')


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    run(bounds)
