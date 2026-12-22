"""Test seven reduced stage calculations by direct enumeration of truncated laws."""

import os
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory
from collections import defaultdict
from math import gcd, lcm, prod
from itertools import product, combinations
from fractions import Fraction as F
from functools import lru_cache


def generate():
    stage = Path(__file__).with_name("stages.cpp").read_text()
    assert stage.count("N = 1000000000,") == 1
    code = (
        stage.split("int main(")[0].replace("N = 1000000000,", "N = 1200,")
        + r"""
int main() {
  for (int i = 2; i * i < (int)isp.size(); i++)
    if (isp[i])
      for (int j = i * i; j < (int)isp.size(); j += i)
        isp[j] = false;
  setup();
  for (auto q : {17, 53, 71, 131, 709}) {
    vector<int> prev;
    for (auto p : {11, 13, 37, 67, 691})
      if (p < q)
        prev.push_back(p);
    for (auto m : {0, 1, 2})
      if ((q <= 53) == (m > 0)) {
        costs.clear();
        mode = m;
        stage(q, prev);
        for (auto [b, n] : costs)
          printf("%d %d %d %lld\n", q, m, b, n);
      }
  }
}
"""
    )
    with TemporaryDirectory() as td:
        src = Path(td) / "test.cpp"
        exe = Path(td) / "test"
        src.write_text(code)
        sp.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O3",
                "-ftrapv",
                src,
                "-o",
                exe,
            ],
            check=True,
        )
        return sp.check_output([exe], text=True)


N = 1200
A = {
    11: 157,
    13: 162,
    17: 170,
    37: 212,
    53: 230,
    67: 239,
    71: 239,
    131: 200,
    691: 200,
    709: 200,
}


def mp(p):
    z = 1
    while z * p <= 10**6:
        z *= p
    return z


def law(p):
    a = F(A[p], 100)
    b = a if p <= 53 else 1
    j = 1
    v = []
    while j <= 10**6:
        v.append(j)
        j *= p
    tail = [F(1), a / p] + [a * b / x for x in v[2:]] + [0]
    return [[(p, t) for t in v[1 : k + 1]] for k in range(len(v))], [
        x - y for x, y in zip(tail, tail[1:])
    ]


def joint(q):
    ps = [p for p in (11, 13, 37, 67, 691) if p < q]
    fac = list(map(law, ps))
    dist = defaultdict(F)
    for ks in product(*(range(len(a)) for a, w in fac)):
        tags = sum([a[k] for (a, w), k in zip(fac, ks)], [])
        wt = prod(w[k] for (a, w), k in zip(fac, ks))
        s = len(tags)
        if s <= 1:
            dist[s, tuple(tags)] += wt
        else:
            for a, b in combinations(tags, 2):
                dist[s, (a, b)] += wt / (s * (s - 1) // 2)
    assert sum(dist.values()) == 1
    den = lcm(*(x.denominator for x in dist.values()))
    return [(s, k, int(den * w)) for (s, k), w in dist.items()], den


def smooth(n):
    for p in (2, 3, 5, 7):
        while n % p == 0:
            n //= p
    return n == 1


def prime(p):
    return p >= 2 and all(p % d for d in range(2, int(p**0.5) + 1))


ps = [p for p in range(3, 98, 2) if prime(p)]


def maybe(x):
    if x <= 50000001:
        return prime(x)
    return all(x % p for p in ps) and (x > 50000000000 or pow(2, x - 1, x) == 1)


def exact(q, m):
    mass, den = joint(q)
    R = mp(q) * (q - 1)

    @lru_cache(None)
    def score(d, r, is_pair):
        if is_pair and d % 3 == 0:
            return 0
        if is_pair and q > 127 and d * r * q > 10**10:
            return (R // q if (d * r * q + 1) % 3 else 0) + R // q // (q - 1)
        w = 0
        if m != 2:
            w += R // q * maybe(d * r * q + 1)
        if m != 1:
            h = q * q
            while h <= 10**6:
                w += (R // h if m == 0 else q * R // h) * maybe(d * r * h + 1)
                h *= q
            w += R // (h // q) // (q - 1) * (q if m == 2 else 1)
        return w

    result = defaultdict(F)
    for n in range(2, N + 1, 2):
        if not smooth(n):
            continue

        @lru_cache(None)
        def val(r, b=False):
            return sum(score(d, r, b) for d in range(2, n + 1, 2) if n % d == 0)

        num = 0
        for s, k, w in mass:
            X = val(1) * 2
            if s == 1:
                X += 2 * val(k[0][1])
            if s > 1:
                (p, a), (r, b) = k
                X += s * (val(a) + val(b))
                if p != r:
                    X += s * (s - 1) * val(a * b, True)
            num += max(0, A[q] * X - (A[q] - 100) * 2 * R) * w
        z = F(8 * num, 35 * n * 2 * R * 100 * den)
        if m == 2:
            z *= F(A[q], q * 100)
        result[gcd(n, 5040)] += z
    return result


cpp = {}
for line in generate().splitlines():
    q, m, b, n = map(int, line.split())
    cpp[q, m, b] = F(n, 10**15)
assert len(cpp) == 308
for q, m in sorted(set((q, m) for q, m, k in cpp)):
    result = exact(q, m)
    err = [cpp[q, m, k] - v for k, v in result.items()]
    print(q, m, float(min(err)), float(sum(err)), len(err), flush=True)
    assert min(err) >= 0 and sum(err) < F(1, 10**10)
