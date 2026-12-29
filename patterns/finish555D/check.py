"""Seven address comparisons for the surviving R0 branch of 555D."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from common555D import check as prev

core, n, Q = prev.core, prev.n, prev.Q
names = ("S", "H1", "H3", "Q0", "Q1", "Q2", "Q3")


def allowed(m, r, code, unused, cut):
    tag = code[-1]
    if m == 112:
        if tag == "S":
            return r % 2 == 1
        return r % 16 == (2*int(tag[1]) if tag.startswith("H") else 0)
    if m == 88 and tag.startswith("Q"):
        return r % 8 == 2*int(tag[1])
    return prev.allowed(m, r, code, None, cut)


@cache
def physical(z, q, j, caps, params):
    tag = params[-1]
    d, e, f = caps
    H = prev.physical(z, q, j, caps, params[:-1])[0]
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0))
    c = 1 + z
    if tag.startswith("H"):
        b += int(q == int(tag[1]))
    if tag.startswith("Q"):
        b += int(q == 0)
        c += int(q % 4 == int(tag[1]))
    assert b + 1 + z <= 6

    def W(i):
        return Q(max(0, 1000*(b+i)-7*e), 7*(1000-e))

    U = W(0)
    V = Q(max(0, 1000*c-11*f), 11*(1000-f))
    v = Q(200, 1000-d)
    joint = max(Q(), 1-H-(2+z)*v)*(W(1+z)-U)
    assert 0 <= joint <= (1-H-v)*(1-U-Q(1000,7*(1000-e)))
    return H, U, V, joint, Q()


def install():
    prev.install()
    core.allowed = allowed
    n.physical = physical


def run(tag, B):
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    code = (1,0,1,1,0,0,0,1,1,1,4,"R",0,tag)
    keys = [prev.request(k, code, "555D") for k,v in cert if k[0] == "p"]
    jobs = {k:prev.price(k) for k in set(keys)}
    tests, margin = core.check(code, "555D", None, cert, B, jobs)
    print(tag, tests, sum(g for k,g in keys), margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path,sys.argv[1:3])
    core.tables(note)
    B = core.revised(note,update)
    install()
    print("case tests grouped margin")
    for tag in names:
        run(tag,B)
