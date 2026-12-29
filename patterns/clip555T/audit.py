"""Check the hypotheses against the two 557-class realizations."""
import json
from pathlib import Path
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
print("word classes q112 class removed_by remaining_lifts")
for s in (0, 1):
    word = "010" + str(s) + "100"
    path = here.parent / "lift555T" / (word + ".json")
    rows = json.loads(path.read_text())
    a = {m: r for m, r, *_ in rows}
    assert len(rows) == len(a) == 557
    assert [a[m] for m in (4, 6, 12, 16, 18, 36, 72)] == [0, 1, 2, 2, 0, 10, 6]
    assert [a[m] for m in (96, 192, 256, 108, 162, 486)] == [42, 90, 58, 22, 58, 94]
    assert all(a[m] % 2 for m in (10, 22, 28, 40, 70, 88, 100, 112, 250))
    assert all(a[m] % 6 == 5 for m in (30, 150, 270))
    assert all(a[m] % 6 == 3 for m in (42, 66, 126, 198, 210, 330))
    assert a[60] % 6 == (5, 3)[s]
    q = lambda m: (1 + (a[m] - a[40]) // 2) % 4
    assert q(28) % 2 == 0 and q(40) == 1
    assert q(60) % 2 == q(100) % 2 == 1 and q(112) == 3
    m, n = ((150, 60), (100, 40))[s]
    assert a[m] % gcd(m, n) == a[n] % gcd(m, n)
    assert lcm(m, n) == 2 * m
    lifts = [a[m], a[m] + m]
    remaining = [x for x in lifts if x % n != a[n]]
    assert len(remaining) == 1
    assert (1 + (remaining[0] - a[40]) // 2) % (2 + 2 * s) == 3 * s
    print(word, len(rows), q(112), m, n, len(remaining))
print("PASS")
