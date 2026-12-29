"""Check the two old and two new systems against the address hypotheses."""

from math import gcd, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
print("word data classes points q112 first_gap")
for s, word in enumerate(("0100100", "0101100")):
    original = json.loads((here.parent / "lift555T" / (word + ".json")).read_text())
    old = {m: r for m, r, *_ in original}
    changed = json.loads((here / (word + ".json")).read_text())
    for tag, raw in (("old", original), ("new", changed)):
        A = {m: r for m, r, *_ in raw}
        M = {m: xs for m, r, *xs in raw}
        assert len(A) == len(raw) == 557 and A.keys() == old.keys()
        assert all((A[m] - old[m]) % gcd(6, m) == 0 for m in old)
        assert all(
            A[m] == old[m]
            for m in (4, 6, 12, 16, 18, 36, 72, 96, 108, 162, 192, 256, 486)
        )
        assert all(
            0 <= r < m and all((m + 1) % k for k in range(2, isqrt(m + 1) + 1))
            for m, r in A.items()
        )
        for m, xx in M.items():
            assert xx and all(
                [t for t, r in A.items() if x % t == r] == [m] for x in xx
            )
        assert all(A[m] % 2 for m in (10, 22, 28, 40, 70, 88, 100, 112, 250))
        assert all(A[m] % 6 == 5 for m in (30, 150, 270))
        assert all(A[m] % 6 == 3 for m in (42, 66, 126, 198, 210, 330))
        assert A[60] % 6 == (5, 3)[s]

        def q(m):
            return (1 + (A[m] - A[40]) // 2) % 8

        assert q(28) % 2 == 0 and q(40) % 4 == 1 and q(60) % 2 == q(100) % 2 == 1
        assert q(88) % 4 == (3, 0)[s]
        assert all(A[m] % 2 and q(m) % 4 == 1 for m in ((336, 448), (352,))[s])
        quarter = q(112) % 4
        if tag == "new":
            assert quarter == 0
            assert {(x % 6, x % 8) for x in M[100]} == {
                (a, b) for a in (3, 5) for b in (1, 5)
            }
            if not s:
                for m in (150, 270):
                    assert {x % 4 for x in M[m]} == {1, 3}
        else:
            assert quarter == 3
        gap = next(i for i in range(1000) if all(i % m != r for m, r in A.items()))
        print(word, tag, len(A), sum(map(len, M.values())), quarter, gap)
print("PASS")
