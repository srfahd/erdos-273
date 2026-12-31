"""Reintegrate the union on every mixed test of the progression of 42."""
from collections import Counter
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from unionR1L.direct import direct
from meetDistinctV.reviewMeet import test


def run():
    assert sys.argv[3:] in (['--signed'],['--fast'])
    check.install()
    profiles=set()
    jobs=set()
    number=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,w in cert:
            if k[:2]!=['p',1]:continue
            number+=1
            _,_,l,u,d,e,f,order=k
            jobs.add(check.prev.request(k,code,check.cut))
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    a,b,c=check.position(1,t,j,0,code)[:3]
                    profiles.add(((d,e,f),a,b,c))
    counts=Counter()
    for req in jobs:
        nominal=check.prev.price(req)
        exact=direct((*req[1],req[2]))
        assert set(nominal)==set(exact)
        counts.update(nominal[i]-exact[i] for i in exact)
    print('mode',sys.argv[-1],'union tests',number,'distinct',len(jobs))
    print('rates',sum(counts.values()),'rounding',sorted(counts.items()))
    assert min(counts)>=0
    print('profiles',len(profiles),'endpoints',sum(test(*p)[0] for p in sorted(profiles)))
    print('PASS')


if __name__=='__main__':run()
