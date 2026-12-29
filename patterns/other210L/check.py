"""Binary tests outside 555T with a common comparison for both regions of 270."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from end270L import check as prev
from agree.confirm import cuts

n = prev.n
core = n.core
Q = n.Q
placement = core.allowed
default_widths = n.widths
default_outside = n.outside_digits
omitted = "48323"
split = {"333T", "333D", "555D", "553T", "335T", "330", "550"}
partial = {"553T", "330", "550"}


def manifest():
    for cut in sorted(cuts() - {"555T"}):
        for bits in product("01", repeat=3):
            s = "".join(bits)
            if s == "111" and cut in split:
                if cut in partial:
                    yield cut + "-0111"
            else:
                yield cut + "-J" + s


def configure(label, cut, suffix=omitted):
    # 2 is a sentinel for both choices, without the extra length of 270.
    assert label[0] in "J0"
    if suffix == omitted:
        prev.configure(label.replace("J", "2"))
        test = n.allowed
    else:
        assert label == "0111"
        n.widths = default_widths
        n.outside_digits = default_outside
        test = prev.original
    n.physical.cache_clear()
    n.envelope.cache_clear()

    def allowed(m, r, code, unused, cut):
        if m in (108, 162, 486, 96, 192, 256):
            return placement(m, r, code[:7], None, cut)
        if m == 270 and label[0] == "J":
            return r % 6 in (0, 4)
        return test(m, r, code, unused, cut)

    def factors(z, level, u, caps, code):
        return envelope(z, level, u, caps, code)[:3]

    @cache
    def envelope(z, level, u, caps, code):
        if z >= 3:
            return ((Q(),) * 4,) * 2, {}, {}, Q()
        choices = [
            n.one(z, level, u, caps, (*code[7:], k), code[5 + z])
            for k in (range(3) if z == 1 else (0,))
        ]
        assert all(t[0] == choices[0][0] for t in choices)

        def largest(i):
            return {key: max(t[i][key] for t in choices) for key in choices[0][i]}

        return choices[0][0], largest(1), largest(2), min(t[3] for t in choices)

    core.allowed = allowed
    core.factors = factors
    lost = tuple(81 - len(core.domain(cut)[z][0][0]) for z in range(2))
    code = (1, 0, 1, 1, 0, *lost, *map(int, suffix))
    return code, envelope


@cache
def inputs():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    return core.revised(note, update)


def verify(name, source=None, suffix=omitted):
    B = inputs()
    cut, label = name.split("-")
    code, envelope = configure(label, cut, suffix)
    with gzip.open(source or here / (name + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, cut) for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    tests, base = core.check(code, cut, None, cert, B, jobs)
    weight = 0
    saving = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, level, u, d, e, f, order = k
            weight += v
            saving += v * envelope(z, level, u, (d, e, f), code)[3]
    credit = saving * 10**15 // weight
    return tests, base, credit, base + credit


if __name__ == "__main__":
    names = list(manifest())
    assert len(set(names)) == len(names) == 268
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    print("case tests base credit total")
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for name, result in zip(names, pool.map(verify, names)):
            print(name, *result, flush=True)
            assert result[-1] > 0, name
