"""Specialize the two activation programs to 127-15 and two later cutoffs."""

import subprocess as sp
from bisect import bisect_right
from fractions import Fraction as F
from itertools import accumulate
from math import gcd


def replace(s, old, new):
    assert s.count(old) == 1
    return s.replace(old, new)


def tables(pairs, tmp, place, raw, build):
    # Rebuild the direct weights with the actual 28 full residues.
    s = (pairs / "cell.cpp").read_text()
    s = (
        s[: s.index("  for (auto [m, r]")]
        + "  for(int m,r;cin>>m>>r;)for(int j=r;j<B;j+=m)free[j]=0;\n"
        + s[s.index("  int wt[]") :]
    )
    s = weights(s).replace("free = move(set);", "free = std::move(set);")
    (tmp / "cell.cpp").write_text(s)
    build(tmp / "cell.cpp", tmp / "cell")
    res = sp.run(
        [tmp / "cell"],
        input="".join(f"{m} {z}\n" for m, z in place.full()),
        text=True,
        capture_output=True,
        check=True,
    )
    assert res.stderr == raw
    (tmp / "weights").write_text(res.stdout)
    (tmp / "rows").write_text(raw)
    direct = {
        int(g): F(int(v), 10584000000)
        for line in res.stdout.splitlines()
        for g, v in [line.split()]
    }
    assert len(direct) == 180 and max(direct.values()) <= 1

    def V(h):
        return direct[gcd(2 * h, 1058400)]

    C = F(161 * 160 * 159 * 157, 100**4)
    factor = F(20, 13)
    floor = F(1, 10**9)
    u = 2 * 11 * 13 * 17 * 19 * 23 * 227
    assert V(1) <= F(223, 1000)
    assert C * factor**2 / 16_000_000_000 < floor
    assert C * factor**3 / (2 * 29 * u) < floor
    assert C * factor**4 / (31 * 29 * u) < floor
    return res.stdout + raw


def weights(s):
    return replace(
        s, "10000, 0, 8700, 9784, 9570, 8708", "10000, 0, 10000, 9400, 10000, 10000"
    )


def source(pairs, alternate):
    if alternate:
        s = weights((pairs / "activation_alt.cpp").read_text())
        s = replace(s, "9000000000", "16000000000")
        s = replace(s, "200000 + i", "400000 + i")
        s = replace(s, "if (val > 145000000)", "if (val > 100000000)")
        s = replace(s, "excess += val - 145000000", "excess += val - 100000000")
        s = replace(s, "max(97, P)", "max(223, P)")
        s = replace(
            s, "costs.push_back(val);", 'costs.push_back(val);cout<<q<<" "<<val<<"\\n";'
        )
        return s[: s.index("  sort(costs.rbegin()")] + "}\n"
    s = weights((pairs / "activation.cpp").read_text())
    s = replace(s, "9000000000LL", "16000000000LL")
    s = replace(s, "145000000;", "100000000;")
    s = replace(s, "if (q > 97)", "if (q > 223)")
    s = replace(s, "large.push_back(val);", 'cout<<q<<" "<<val<<"\\n";')
    return (
        s[: s.index('  cout << "candidates "')].replace("cout <<", "cerr <<")
        + '  cerr << "candidates " << hits << " excess " << extra << endl;\n}\n'
    )


def verify(root, tmp, place, raw, targets, build, alternate):
    pairs = root / "reduction/pairs"
    records = tables(pairs, tmp, place, raw, build)
    (tmp / "charges.cpp").write_text(source(pairs, alternate))
    build(tmp / "charges.cpp", tmp / "charges")
    out = sp.run(
        [tmp / "charges"],
        input=records,
        cwd=tmp,
        capture_output=True,
        text=True,
        check=True,
    )
    print(out.stderr.strip())
    values = [tuple(map(int, line.split())) for line in out.stdout.splitlines()]
    assert all(q > 223 and val > 100000000 for q, val in values)
    for stop, target in targets.items():
        charges = sorted((val for q, val in values if q > stop), reverse=True)
        prefix = list(accumulate(charges, initial=0))
        n = bisect_right(prefix, target) - 1
        if n == len(charges):
            n += (target - prefix[-1]) // 100000000
        paid = prefix[min(n, len(charges))] + max(0, n - len(charges)) * 100000000
        assert paid <= target and (n >= len(charges) or paid + charges[n] > target)
        assert n < len(charges)
        assert (len(charges), sum(charges) - 100000000 * len(charges), paid, n + 1) == {
            223: (1468087, 302131744971670, 383381643743346, 920085),
            251: (1266634, 238922474109609, 340740934443582, 1036560),
        }[stop]
        print(
            stop,
            "charges",
            len(charges),
            "excess",
            sum(charges) - 100000000 * len(charges),
            "paid",
            paid,
            "required",
            n + 1,
        )
