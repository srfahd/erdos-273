"""Reprice fixed witnesses on seven parent domains. Generate integer cuts."""
from pathlib import Path
from math import gcd
from fractions import Fraction
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from full420 import check as trial
from even280T import check as bank

base = trial.base
core = base.core
axes = [112, 180, 198, 240, 250, 270, 280, 330, 336, 378, 396, 420, 462, 600]
scale = 10**15


def bucket(m, r):
    # Transformed addresses. The '*' group collects every remaining address.
    if m == 420:
        assert r % 6 in (0, 4)
        return str(r % 6 // 4) + str(r % 4 // 2)
    if m in (112, 280):
        return "*" if r % 2 else str(r % 8 // 2)
    if m == 250:
        return str(r % 2)
    assert m % 6 == 0
    return {0: "0", 4: "1"}.get(r % 6, "*")


def generate(tag, src, cert, bounds, saved):
    code = trial.code_for(tag)
    def rule(m, r, c, u, cut):
        if m == 420:
            return r % 6 in (0, 4)
        return trial.allowed(tag, m, r, c, u, cut)
    core.allowed = rule
    keys = [(k, v) for k, v in cert if k[0] == "p"]
    req = [base.prev.request(k, code, trial.cut) for k, v in keys]
    jobs = {j: base.price(j) for j in set(req)}
    credit = sum(v * base.prev.b.envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order), v in keys)
    assert not credit
    row = {}
    def report(prices, weight, gap):
        unit = Fraction(scale, weight * core.S)
        row["base"] = int(gap * scale // weight)
        row["source"] = src
        row["gain"] = gains = {}
        for m in axes:
            amounts = prices[m]
            domain = range(gcd(m, 144))
            vals = {r: amounts[r] for r in domain if rule(m,r,code,None,trial.cut)}
            assert vals and min(vals.values()) >= 0
            ceiling = max(vals.values())
            by = {}
            for r, value in vals.items():
                key = bucket(m, r)
                by[key] = max(by.get(key, 0), value)
            gains[str(m)] = {k:int((ceiling - v) * unit // 1) for k,v in sorted(by.items())}
            if m == 420 and src == tag:
                old = max(amounts[r] for r in domain if trial.allowed(tag,m,r,code,None,trial.cut))
                assert (gap * scale + (ceiling - old) * Fraction(scale, core.S)) // weight == saved
    count, value = core.check(code,trial.cut,None,cert,bounds,jobs,report=report)
    assert row["base"] == value and count == len(keys)
    return row


def main():
    note, update = map(Path, sys.argv[1:3])
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    core.tables(note)
    trial.install()
    bounds = core.revised(note,update)
    saved = {line.split()[0]:int(line.split()[-1])
             for line in (trial.here / (sys.argv[3][2:]+".txt")).read_text().splitlines()[1:]}
    orig = base.certificates(trial.here,trial.tags)
    other = base.certificates(bank.here,bank.tags)
    data = {}
    for tag in trial.tags:
        if not tag.startswith("111-"):
            continue
        q = "0" if tag[-1] == "2" else tag[-1]
        seeds = [(tag,orig[tag])] + [(q+"-"+p,other[q+"-"+p]) for p in ("00","10","11")]
        data[tag] = [generate(tag,src,cert,bounds,saved[tag]) for src,cert in seeds]
        base.prev.prev.price.cache_clear()
        base.price.cache_clear()
        print(tag, [r["base"] for r in data[tag]], file=sys.stderr, flush=True)
    print(json.dumps(data, indent=1))


if __name__ == "__main__":
    main()
