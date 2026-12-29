"""Replay the second omission by swapping the two targets only in region 1."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from twins555T import check as t
from math import gcd
import gzip, json
from collections import Counter

note, up = map(Path, sys.argv[1:3])
core = t.core
n = t.n
core.tables(note)
B = core.revised(note, up)
n.physical = t.physical
core.allowed = t.allowed
core.factors = t.u.factors
swap = {70: 210, 210: 70}
tally = Counter()
expected = {
    x: (int(n), int(m))
    for x, n, m in [
        r.split()
        for r in (t.here / (sys.argv[3][2:] + ".txt")).read_text().splitlines()[1:]
    ]
}
for name in t.names:
    code = (1, 0, 1, 1, 0, 0, 0, *map(int, name))
    cert = json.load(gzip.open(t.here / (name + ".gz")))

    def key(k, code, cut):
        _, z, l, u, *rest = k
        return (z, l, u, t.u.request(k, code, cut))

    jobs = {}
    for k, v in cert:
        if k[0] != "p":
            continue
        _, z, l, u, *rest = k
        omit = z == 1 and l >= 2 and u % 2 == code[-1]
        old = t.u.request(k, code, "555T")
        oldfe = core.evaluate(old)
        if z == 1:
            for m in (70, 210):
                g = gcd(m, 144)
                assert set(core.residues(z, l, u, g)) == {
                    r for r in range(g) if t.allowed(m, r, code, None, None)
                }
            tally["R1 tests"] += 1
            k[-1] = [swap.get(m, m) for m in k[-1]]
            new = t.u.request(k, code, "555T")
            assert new[0][2] != old[0][2]
            newfe = core.evaluate(new)
            assert all(newfe[m] == oldfe[swap.get(m, m)] for m in oldfe)
            if omit:
                tally["R1 omitted"] += 1
                newfe = dict(newfe)
                newfe[210] = 0
        else:
            newfe = oldfe
        jobs[key(k, code, "555T")] = newfe
    core.request = key
    told = core.check(code, "555T", None, cert, B, jobs)
    assert told == expected[name], (name, told, expected[name])
    print(name, *told, flush=True)
    core.request = t.u.request
print("PASS", tally)
