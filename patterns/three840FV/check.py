"""Two mixed slots and one or two directly priced classes modulo 840."""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement,permutations,product
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fiveFV import check as m
Q=m.Q
labels=(280,420)
addresses=tuple(product(range(2),range(4)))


@cache
def compatible(z,l,u):
    assert z>=2 or l>=2
    return tuple((r,h) for r,h in addresses if z==r and (h-u)%2**(min(l,3)-1)==0)


def verify(tag,cert,bounds):
    code=m.code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={m.request(k,code,m.cut) for k,v in keys}
    jobs={r:m.price(r) for r in req}
    total=sum(v for k,v in keys)
    credit=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    base=[]
    def report(rows,W,gap):
        assert W==total
        for n in labels:
            assert all(m.allowed(n,r,code,None,m.cut) for r in range(24))
        base.append(gap+Q(sum(max(rows[n].values()) for n in labels),m.core.S)+credit)
    count,_=m.core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    assert count==len(keys) and len(base)==1
    gross=base[0]
    table=[defaultdict(Q) for i in range(3)]
    for k,v in keys:
        _,z,l,u,d,e,f,order=k
        fees=jobs[m.request(k,code,m.cut)]
        for addr in compatible(z,l,u):
            for i,n in enumerate(labels):
                table[i][addr]+=Q(fees[n]*v,m.core.S)
            table[2][addr]+=Q(v*1000**2,3*2**max(l,3)*35*(1000-d)*(1000-e))
    def triple(traces):
        return min(sum(T[i] for T,i in zip(table,p)) for p in permutations(traces))
    worst=max(triple(t) for t in combinations_with_replacement(addresses,3))
    # Put the two traces of 280 at the same quarter in opposite regions.
    common=max(table[0][0,q]+table[1][1,q] for q in range(4))
    # The other label is in region 0, on the odd quarters and the row of 150.
    direct=Q(3,5)*(table[2][0,1]+table[2][0,3])
    basic=(gross-worst)*10**15//total
    half=(gross-common-direct)*10**15//total
    print(tag,count,basic,half,flush=True)
    assert basic>0 and half>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    m.install()
    assert m.core.mixed[420]==(2,1,1,1,0) and m.core.mixed[280]==(3,0,1,1,0)
    for n in labels:m.core.mixed[n]=(3,1,1,1,0)
    print("case tests triple half")
    for tag,cert in m.weights().items():verify(tag,cert,bounds)
