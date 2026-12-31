"""Reconstruct the loss from a partial omission by summing compatible test prices."""
from collections import Counter
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import private as p
else:
    import private as p
Q,m=p.Q,p.m
core,cut,t=p.core,p.cut,p.t


def run(bounds):
    expected={}
    total=0
    probes=0
    for tag,cert in m.weights():
        code=m.code_for(tag)
        tests=[(k,v) for k,v in cert if k[0]=='p']
        jobs={r:m.price(r) for r in {m.request(k,code,cut) for k,v in tests}}
        total+=len(tests)
        credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
                   for (_,z,l,u,d,e,f,order),v in tests)
        def report(prices,w,gap):
            nonlocal probes
            for n in p.labels:
                g=p.gcd(n,144)
                fee=Counter()
                valid={a for a in range(g) if a%2==0 and (n!=280 or a%4==0)}
                for key,v in tests:
                    _,z,l,u,*rest=key
                    if z not in (0,1):continue
                    value=v*jobs[m.request(key,code,cut)][n]
                    addresses={x%g for x in range(0,144,2) if x%3==z and x%2**l==2*u}
                    for a in addresses&valid:fee[z,a]+=value
                    probes+=1
                for a in valid:assert fee[0,a]+fee[1,a]==prices[n][a]
                top=max(fee[0,a]+fee[1,a] for a in valid)
                assert top==max(prices[n][i] for i in range(g) if m.allowed(n,i,code,None,cut))
                values=[]
                for z in range(2):
                    gain=min(top-fee[1-z,a] for a in valid)
                    values.append((gap+credit+Q(gain,core.S))*10**15//w)
                expected[tag,n]=len(tests),*values
        core.check(code,cut,None,cert,bounds,jobs,report=report)
    for mode in ('fast','signed'):
        data={}
        for line in (p.here/('private-'+mode+'.txt')).read_text().splitlines()[1:]:
            tag,label,count,x,y=line.split()
            assert (tag,int(label)) not in data
            data[tag,int(label)]=int(count),int(x),int(y)
        assert data.keys()==expected.keys()
        if mode=='signed':assert data==expected
        for n in p.labels:
            left,right=[min(v[j] for (tag,k),v in data.items() if k==n) for j in (1,2)]
            assert right>0 and (left>0 or n==880)
            print(mode,n,left,right)
    print('tests',total,'regional prices',probes)
    print('PASS')


if __name__=='__main__':
    assert sys.argv[3:]==['--signed']
    note,update=map(p.Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    run(bounds)
