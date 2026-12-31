"""Independent projections and floor inequalities, including physical profiles."""
from pathlib import Path
from math import gcd
from itertools import product
import sys,json
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import export as p
else:
    import export as p
from restrict70W import audit as previous
from gridDV.grid import live
from octQ0 import audit as octets
from meetDistinctV.reviewMeet import test


def read(tag):
    rows=(p.prior.here/"signed.txt").read_text().splitlines()
    def projection(n,d,r):
        return {x for x in range(gcd(n,144)) if x%d in r}
    common={}
    for line in rows[47:-1]:
        n,lo,d,*r=map(int,line.split())
        common[n]=projection(n,d,r)
    specific={}
    for line in rows[9:45]:
        k,*rest=line.split()
        if k!="L"+tag[1:]+"9":continue
        n,d,*r=map(int,rest)
        specific[n]=projection(n,d,r)
        assert specific[n]<=common[n]
    assert set(specific)==set(p.axes)
    return common|specific


def run(bounds,target):
    core=p.core
    outputs=json.loads(target.read_text())
    octets.geometry=previous.previous.geometry
    octets.check=p.t
    octets.counts=lambda z,t,j,case:previous.counts(z,t,j,code[14:])
    octets.direct=previous.direct
    checked=cells=nt=projected=0
    profiles=set()
    for tag,label,cert in p.weights():
        code=p.code_for(tag)
        previous.previous.directions(code)
        supports=read(tag)
        permitted={}
        for n in set(core.mixed)|set(core.domain(p.cut)[0][1]):
            g=gcd(144,n)
            expected={r for r in range(g) if p.prior.allowed(n,r,code,None,p.cut)}
            if n in supports:
                expected&=supports[n]&{x%g for x in live}
            if n==240:expected&={x%g for x in range(0,144,6)}
            assert expected and expected=={r for r in range(g) if p.allowed(n,r,code,None,p.cut)}
            checked+=g
            permitted[n]=expected
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.previous.strips(key,code)
            assert p.request(key,code,p.cut)[0]==("-" if z else tag[0])
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*previous.counts(z,t,j,code[14:])[:3]))
        nt+=len(keys)
        expected=outputs[tag].pop(0)
        assert expected["source"]==label and expected["tests"]==len(keys)
        jobs={r:p.price(r) for r in {p.request(k,code,p.cut) for k,v in keys}}
        def report(prices,w,g):
            nonlocal projected
            b=expected["base"]
            assert b*w<=g*10**13<(b+1)*w
            assert list(map(int,expected["gain"]))==list(p.axes)
            for n in p.axes:
                target=expected["gain"][str(n)]
                d=gcd(n,48)
                assert {r%d for r in permitted[n]}==set(map(int,target))
                top=max(prices[n][r] for r in permitted[n])
                tight=set()
                for r in permitted[n]:
                    saving=(top-prices[n][r])*10**13
                    lower=target[str(r%d)]*w*core.S
                    assert saving>=lower
                    if saving<lower+w*core.S:tight.add(r%d)
                    projected+=1
                assert len(tight)==len(target)
        core.check(code,p.cut,None,cert,bounds,jobs,report=report)
    assert not any(outputs.values())
    print("tests",nt,"cells",cells,"addresses",checked,"price projections",projected)
    print("profiles",len(profiles),"endpoints",sum(test(*entry)[0] for entry in sorted(profiles)))
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    p.core.tables(note)
    p.install()
    run(p.core.revised(note,update),Path(sys.argv[4]))
