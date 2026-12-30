"""Rebuild physical lengths and order deletions for the last comparisons."""
from functools import cache
from math import gcd
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import finish
else:
    import finish
from even210 import audit as base
from row270.sieve import task as direct

check,core=finish.check,finish.core


def lengths(side):
    @cache
    def physical(tag,z,q):
        s,h,p=map(int,tag)
        points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
                60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),150:(0,side)}
        active={m for m,(x,y) in points.items()
                if (2*q-x)%gcd(m,16)==0 and (z-y)%gcd(m,3)==0}
        assert 70 in active
        low=[gcd(m,385**3) for m in active-{70}]
        row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
        assert row==check.t.prev.positions(z,q,(s,h,p))
        return row
    return physical


def run():
    assert core.task is not direct
    total=spot=0
    weights=check.t.overrides()
    for cut,tag,group in finish.limits.residual(finish.limits.read("signed")):
        cert=check.t.certs(cut,weights)[tag]
        keys=[key for key,w in cert if key[0]=="p"]
        code=check.t.prev.code_for(tag)
        for side in (0,1):
            finish.install(side,set(group))
            base.physical=lengths(side)
            base.compare.cache_clear()
            for m in core.mixed:
                g=gcd(m,144)
                expect={4*side} if m==150 else {i for i in range(g) if check.t.allowed(m,i,code,None,cut)}
                assert expect=={i for i in range(g) if core.allowed(m,i,code,None,cut)}
            for k in keys:
                _,z,l,u,a,b,c,order=k
                base.compare(z,l,u,(a,b,c),tag)
                job=core.request(k,code,cut)
                shape,caps,perm,bands=job
                sub=tuple(m for m in order if m not in group)
                assert len(sub)==508 and sub==perm[:-9]
                assert set(group)==set(perm[-9:])
                total+=1
            shape,caps,perm,bands=job=core.request(keys[spot%len(keys)],code,cut)
            short=direct((shape,caps,perm[:-9],bands))
            assert short|dict.fromkeys(group,0)==core.task(job)|dict.fromkeys(group,0)
            spot+=1
    print("tests",total,"direct sublists",spot,"prices",508*spot)
    print("PASS")


if __name__=="__main__":
    assert sys.argv[1:]==["--signed"]
    run()
