"""Reprice the new certificates and validate the parent-level implications."""
from itertools import combinations
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
sys.path.insert(1,str(here.parent/"batch111"))
from eight import score, compact
from frontier import count


def load():
    original = json.loads((here.parent/"batch111/cuts.json").read_text())
    extra = json.loads((here/"extra.json").read_text())
    assert set(extra)==set(original)=={f"111-{a}-{q}" for a in ("012","013")
                                      for q in "0123" if a!="012" or q!="2"}
    return original,extra


def verify(original,extra):
    domains={t:original[t]+extra[t] for t in original}
    special = (240,330,1)
    def gap(f,r):
        if f == special:
            return score((240,),r)+min(r["gain"]["330"][v] for v in ("0","*"))
        return score(f,r)
    omit={(240,600),(336,600),(378,600)}
    tests=[(330,),special]+[s for s in combinations(compact,2) if s not in omit]
    assert len(tests)==27
    print("conditions"," ".join(domains))
    minimum=None
    for f in tests:
        values = [max(gap(f,r) for r in rows) for rows in domains.values()]
        assert min(values)>0
        print("240*+330x" if f==special else "+".join(map(str,f)), *values)
        minimum=min(values) if minimum is None else min(minimum,*values)
    print("strict",len(tests)*len(domains),"minimum",minimum)
    tallies = [count(rows) for rows in domains.values()]
    labels=set().union(*tallies)
    for f in labels:
        assert 330 not in f and (len(f)<=1 or f in omit)
    print("remaining patterns",len(labels))
    for f in sorted(labels,key=lambda x:(len(x),x)):
        print("+".join(map(str,f)) or "-",*(d[f] for d in tallies))
    print("remaining tuples",sum(sum(d.values()) for d in tallies))
    print("PASS")


def regenerate(original,extra):
    from batch111 import export as e
    note,update=map(Path,sys.argv[1:3])
    mode=sys.argv[3]
    assert mode in ("--signed","--fast")
    e.core.tables(note)
    e.trial.install()
    bounds=e.core.revised(note,update)
    saved={line.split()[0]:int(line.split()[-1])
           for line in (e.trial.here/(mode[2:]+".txt")).read_text().splitlines()[1:]}
    orig=e.base.certificates(e.trial.here,e.trial.tags)
    other=e.base.certificates(e.bank.here,e.bank.tags)
    names={r["source"] for block in extra.values() for r in block}
    assert names.isdisjoint(orig) and names.isdisjoint(other)
    weights=orig|other|e.base.certificates(here,names)
    for t in original:
        for table in (original,extra):
            for i,record in enumerate(table[t]):
                name=record["source"]
                row=e.generate(t,name,weights[name],bounds,saved[t])
                if mode=="--signed":
                    assert row==record
                table[t][i]=row
        print(t,len(original[t]),len(extra[t]),file=sys.stderr,flush=True)
        e.base.prev.prev.price.cache_clear()
        e.base.price.cache_clear()


if __name__=="__main__":
    original,extra=load()
    if len(sys.argv)>1:
        assert len(sys.argv)==4
        regenerate(original,extra)
    verify(original,extra)
