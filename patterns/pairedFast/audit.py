"""Differential replay against the reference Python integers, including cap boundaries."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
import gzip
import json

import accel
from group420 import bundle
from octQ0 import check as prev

if not __debug__:
    raise RuntimeError("Enable assertions")


def archived():
    prev.install()
    picked = Counter()
    for tag in prev.profiles:
        code = prev.code_for(tag)
        cert = json.load(gzip.open(prev.here/(tag+".gz")))
        for key,w in cert:
            if key[0]!="p" or key[1]!=1:
                continue
            original,grouped = prev.first.request(key,code,"333T")
            if not grouped:
                continue
            shape,caps,order,bands = original
            key = key[2],any(x for row in bands for x in row)
            if picked[key]<2:
                picked[key] += 1
                yield original
    assert {k for k,b in picked}=={2,3,4}
    assert {b for k,b in picked}=={False,True}


def shuffled():
    rng = Random(273)
    seq = sorted(accel.mixed)
    for i,caps in enumerate(product((0,160,368,799,800),(0,714),(0,909))):
        rng.shuffle(seq)
        l = i%4+1
        shape = ((256>>l,)*(81-(i%3)),5)
        bound = accel.losses(caps[0])[4]
        bands = tuple(tuple(Q(rng.randrange(int(1000*bound)+1),1000)
                            for _ in range(4)) for _ in range(2))
        yield shape,caps,tuple(seq),bands


def run():
    base = prev.first.price
    accel.install(prev.first)
    cases = Counter()
    seen = set()
    for family in (archived,shuffled):
        for req in family():
            shape,caps,order,bands = req
            seen.add(bands[0]!=bands[1])
            expected = bundle.special(req,(70,210))
            assert expected==prev.first.price((req,True))
            if not cases[family.__name__]:
                # Ordinary dispatch stays untouched.
                assert base((req,False))==prev.first.price((req,False))
            assert len(expected)==517
            cases[family.__name__] += 1
            prev.first.price.cache_clear()
    assert seen=={False,True}
    print("requests",sorted(cases.items()))
    print("grouped prices",517*sum(cases.values()))
    print("PASS")


if __name__=="__main__":
    run()
