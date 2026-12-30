"""Private cells on the two small regions. Reuse all eight support comparisons."""
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportX60V import check as m

def run(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    result=[]
    assert all(m.t.envelope(z,l,u,(d,e,f),code)[3]==0
               for (_,z,l,u,d,e,f,order),v in tests)
    def report(prices,w,gap):
        assert gap<0 and w==sum(v for k,v in tests)
        for p,index,ns,rows in ((5,4,(270,540),9),(11,6,(198,396),27),(5,4,(180,),27)):
            costs={}
            for n in ns:
                f=prices[n]
                M=max(f[r] for r in range(gcd(n,144)) if m.allowed(n,r,code,None,m.cut))
                costs[n]=Q(M,m.core.S)
                assert m.core.mixed[n][2:]==((1,0,0) if p==5 else (0,0,1))
            table={(z,u):sum(v*Q(1000,62208*p*(1000-k[index]))
                             for k,v in tests if k[1]==z and k[3]==u)
                    for z,u in ((3,0),(3,3),(5,0))}
            assert all((k[1],k[3]) in table and k[2]==1
                       for k,v in tests if k[1] in (3,5))
            narrow=rows*(3*table[3,0]+8*table[3,3])
            for n in ns:
                free=gap+costs[n]
                excess=(free-narrow)*10**15//w
                assert excess>0
                result.append((n,excess,-(-free//(table[3,0]+table[3,3])),
                               -(-free//table[5,0])))
    count,value=m.core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    assert count==len(tests) and value<0 and len(result)==5
    return result

if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    m.core.tables(note)
    bounds=m.core.revised(note,update)
    m.install()
    records=[]
    print('case label narrow-margin cells3 cells5')
    for tag,cert in m.weights():
        for row in run(tag,cert,bounds):
            print(tag,*row,flush=True)
            records.append(row)
    assert len(records)==40
    for n in (270,540,198,396,180):
        data=[r[1:] for r in records if r[0]==n]
        print('min',n,*map(min,zip(*data)))
