"""Replay four certificate lists over all twelve even280T positions."""
from pathlib import Path
from itertools import product
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from even280T import check as m
from even280T.audit import project, physical

base = m.base
groups = {
    "0-00": ("0-00", "0-01", "0-10"),
    "0-11": ("0-11",),
    "1-00": tuple("1-" + x for x in ("00", "01", "10", "11")),
    "3-00": tuple("3-" + x for x in ("00", "01", "10", "11")),
}


def run():
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    note, update = map(Path, sys.argv[1:3])
    base.core.tables(note)
    m.install()
    bounds = base.core.revised(note, update)
    weights = base.certificates(m.here, m.tags)
    assert tuple(t for scope in groups.values() for t in scope) == m.tags
    assert set(m.tags) == {f"{0 if q==2 else q}-{z}{h}"
                           for q,z,h in product(range(4), range(2), range(2))}
    original = sum(len({m.prev.request(k,m.code_for(tag),m.cut)
                        for k,w in weights[tag] if k[0] == "p"})
                   for tag in m.tags)
    charged = occurrences = source_tests = 0
    margins = []
    print("source target tests grouped base credit margin")
    for seed, scope in groups.items():
        cert = weights[seed]
        tests = [(k,w) for k,w in cert if k[0] == "p"]
        weight = sum(w for _,w in tests)
        source_tests += len(tests)
        reqs = [m.prev.request(k, m.code_for(seed), m.cut) for k,_ in tests]
        jobs = {req:base.price(req) for req in set(reqs)}
        charged += len(jobs)
        grouped = sum(210 not in missing and base.paired(job[1][1])
                      for missing,depths,job in reqs)
        for tag in scope:
            code = m.code_for(tag)
            assert project(tag) > 0
            for z,t,j in product(range(2), range(16), range(9)):
                assert m.position(z,t,j,9,code[7:]) == physical(tag,z,t,j,9)
            assert reqs == [m.prev.request(k,code,m.cut) for k,_ in tests]
            base.core.allowed = lambda a,r,x,u,c: m.allowed(tag,a,r,x,u,c)
            n, floor = base.core.check(code,m.cut,None,cert,bounds,jobs)
            assert n == len(tests)
            credit = sum(w*m.prev.b.envelope(z,l,u,(d,e,f),code)[3]
                         for (_,z,l,u,d,e,f,order),w in tests)
            extra = credit*10**15//weight
            assert floor+extra > 0
            print(seed,tag,n,grouped,floor,extra,floor+extra)
            occurrences += n
            margins.append((floor+extra,tag))
    print("sources",len(groups),"positions",len(margins))
    print("source tests", source_tests, "test occurrences", occurrences)
    print("mixed requests summed over sources",charged,"original",original)
    print("minimum",*min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
