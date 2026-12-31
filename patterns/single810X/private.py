"""Necessity of regional traces in each of the two large progressions."""
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportDKX import check as m
core,cut,t=m.core,m.cut,m.t
labels=(280,400,490,640,700,880)


def compare(tag,cert,bounds):
    code=m.code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.price(r) for r in {m.request(k,code,cut) for k,v in keys}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    def report(prices,w,gap):
        assert w==sum(v for k,v in keys)
        for n in labels:
            assert n in core.mixed and n%3 and all(n not in req[1] for req in jobs)
            A={a for a in range(gcd(n,144)) if m.allowed(n,a,code,None,cut)}
            M=max(prices[n][r] for r in A)
            fees={(z,i):sum(v*jobs[m.request(k,code,cut)][n] for k,v in keys
                        if k[1]==z and (2*i-2*k[3])%gcd(n,2**k[2])==0)
                  for z in range(2) for i in range(8)}
            allowed={i for i in range(8) if 2*i%gcd(n,144) in A}
            assert all(fees[0,i]+fees[1,i]==prices[n][2*i%gcd(n,144)] for i in allowed)
            due=gap+credit+Q(M,core.S)
            margins=[(due-Q(max(fees[1-z,i] for i in allowed),core.S))*10**15//w for z in range(2)]
            assert margins[1]>0 and (margins[0]>0 or n==880)
            print(tag,n,len(keys),*margins,flush=True)
    core.check(code,cut,None,cert,bounds,jobs,report=report)


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    print('case label tests no-R0 no-R1')
    for tag,cert in m.weights():compare(tag,cert,bounds)
