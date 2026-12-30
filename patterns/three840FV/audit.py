"""Recompute the margins with separate signed names at modulus 840."""
from collections import Counter
from itertools import product
from math import lcm
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as trial
else:
    import check as trial
m,Q=trial.m,trial.Q
slots={280:840,420:-840}
addresses=[i for i in range(0,24,2) if i%3!=2]


def verify(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    charges=Counter()
    for k,v in tests:
        _,z,l,u,d,e,f,order=k
        k[-1]=[slots.get(n,n) for n in order]
        if z>=2:continue
        period=lcm(840,2**l)
        for x in addresses:
            n=sum(i%3==z and i%2**l==2*u for i in range(x,period,840))
            charges[x]+=Q(v*n*10**6,period*(1000-d)*(1000-e))
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    result=[]
    saved=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
              for (_,z,l,u,d,e,f,o),v in tests)
    def report(rows,W,gap):
        assert W==sum(v for k,v in tests)
        gross=gap+saved+Q(sum(max(rows[i].values()) for i in slots.values()),m.core.S)
        def pair(x,y):
            return Q(rows[840][x]+rows[-840][y],m.core.S)
        def triple(x,y,w):
            return pair(x,y)+charges[w]
        optimum={}
        for x,y,w in product(addresses,repeat=3):
            key=tuple(sorted((x,y,w)))
            val=triple(x,y,w)
            optimum[key]=min(optimum.get(key,val),val)
        assert len(optimum)==120
        use1=gross-max(optimum.values())
        whole=max(pair(x,(x+16)%24) for x in addresses if x%3==0)
        use2=gross-whole-Q(15,25)*(charges[6]+charges[18])
        result.extend(t*10**15//W for t in (use1,use2))
    n,_=m.core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    return n,*result


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    m.install()
    for n,r in slots.items():
        assert m.core.mixed.pop(n)[2:]==(1,1,0) and r not in m.core.mixed
        m.core.mixed[r]=(3,1,1,1,0)
    expected={t:tuple(map(int,v)) for t,*v in (line.split() for line in
              (trial.here/"signed.txt").read_text().splitlines()[1:])}
    result={tag:verify(tag,cert,bounds) for tag,cert in m.weights().items()}
    assert result==expected
    print("cases",len(result),"tests",sum(n for n,_,_ in result.values()))
    print("ordered triples",len(result)*len(addresses)**3)
    print("PASS")
