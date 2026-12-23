"""Tramo 101..200000: una muestra que sirve para todas las disposiciones.

La cota de reduction/test/README.md es lineal en los precios:

    C = sum_g beta(g) F(g) + (alpha(g) - beta(g)) A(g),

donde g recorre las 135 capas y F, A no dependen de la disposición. Aquí se
usa el muestreador de reduction/test/test_rows.py con precios constantes
beta = alpha - beta = 1/16 en todas las capas, se anota la capa y el tipo de
cada extracción y se repondera para cada tabla de precios. La puntuación de
cada estado la da reduction/test/score.cpp sin cambios.

La misma muestra sirve para otros multiplicadores en los primos de 11 a 37.
Solo cambian las leyes de sus exponentes, de modo que basta multiplicar cada
extracción por la razón de verosimilitud de los exponentes que contiene.

Es una estimación estadística, no una cota. La puntuación domina al coste
verdadero, así que el sesgo es hacia arriba.
"""

import math
import multiprocessing
import os
import random
import subprocess
import sys
import threading
from fractions import Fraction as F
from math import gcd, prod

from reduction.margin.early import DEFAULT, PRIMES, checked
from reduction.margin.model import ROOT, cache
from reduction.margin.prices import B

sys.path.insert(0, str(ROOT / "reduction/test"))
import test_rows as T  # noqa: E402

UNIT = 10**12
FLAT = 16
TABLE = None


def shells():
    index = {}
    for x in range(B):
        e = gcd(x // 2, 16) * gcd(x // 3, 9) * gcd(x, 25) * gcd(x, 49)
        index[e] = index.get(e, 0) + 1
    return index


def universal(cs):
    """Tabla del muestreador con precios 1/FLAT en ambos tipos y toda capa."""
    path = cache() / "flat-prices.txt"
    if not path.exists():
        path.write_text("".join(f"{g} {d} {d} 0 {d} 0 0 0\n" for g, d in sorted(shells().items())))
    saved = T.wts, T.cs
    T.wts, T.cs = (10000 // FLAT,) * 6, cs
    table = T.Table.__new__(T.Table)
    try:
        table.__init__(path)
    except AssertionError:
        # The final assertion of Table bounds the envelope of one placement.
        assert hasattr(table, "cdf") and table.error * 10**6 < T.S
    finally:
        T.wts, T.cs = saved
    return table


def draw(args):
    seed, count, target = args
    rng = random.Random(seed)
    out = []
    for _ in range(count):
        tape = T.Interval(rng.randbytes(T.WIDTH))
        q, kind, cap, x, y = TABLE.draw(tape)
        factors = [(2, x[0]), (3, 0 if kind else x[1] + 1), (5, x[2]), (7, x[3])] + y
        n = prod(e + 1 for _, e in factors)
        start = 0
        if n > target:
            start = tape.below(n)
            tape.restrict(n, start, start + 1)
        g = gcd(prod(p**e for p, e in zip(T.small, x)), 176400)
        found = dict(y)
        pattern = tuple(found.get(p, 0) for p in PRIMES)
        state = (q, cap, n, start, target, *(h for pair in factors for h in pair))
        out.append(((g, kind, *pattern), " ".join(map(str, state))))
    return out


def scorer():
    target = cache() / "score"
    source = ROOT / "reduction/test/score.cpp"
    if not target.exists() or target.stat().st_mtime < source.stat().st_mtime:
        flags = []
        if os.path.exists("/opt/homebrew/include/gmpxx.h"):
            flags = ["-isystem", "/opt/homebrew/include", "-L/opt/homebrew/lib"]
        compiler = os.environ.get("CXX", "c++")
        subprocess.run(
            [compiler, "-O3", "-std=c++17", "-ftrapv", *flags, str(source), "-lgmpxx", "-lgmp", "-o", str(target)],
            check=True,
        )
    return target


class Sample:
    """Sumas de y e y^2 por capa, tipo y exponentes de los primos de 11 a 37."""

    def __init__(self, count, bound, error, cs, first, second):
        self.count, self.bound, self.error, self.cs = count, bound, error, cs
        self.first, self.second = first, second


def sample(trials=1 << 20, seed=273, target=1536, jobs=None, cs=None):
    global TABLE
    cs = checked(cs)
    tag = "" if cs == DEFAULT else "-" + "-".join(map(str, cs))
    path = cache() / f"draws-{trials}-{seed}-{target}{tag}.txt"
    if not path.exists():
        jobs = jobs or min(10, os.cpu_count() or 1)
        TABLE = universal(cs)
        chunk = trials // (4 * jobs)
        tasks = [(seed * 1000 + i, chunk, target) for i in range(4 * jobs)]
        tasks[-1] = (tasks[-1][0], trials - chunk * (4 * jobs - 1), target)
        with multiprocessing.get_context("fork").Pool(jobs) as pool:
            drawn = [d for part in pool.map(draw, tasks) for d in part]
        binary = scorer()
        size = -(-len(drawn) // jobs)
        results = [None] * jobs

        def run(i):
            text = "".join(s + "\n" for _, s in drawn[i * size : (i + 1) * size])
            done = subprocess.run([binary], input=text, capture_output=True, text=True, check=True)
            results[i] = done.stdout

        threads = [threading.Thread(target=run, args=(i,)) for i in range(jobs)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        scores = [int(row.split()[1]) for out in results for row in out.splitlines()]
        assert len(scores) == len(drawn) == trials
        first, second = {}, {}
        for (key, _), y in zip(drawn, scores):
            assert 0 <= y <= UNIT
            first[key] = first.get(key, 0) + y
            second[key] = second.get(key, 0) + y * y
        rows = [f"{trials} {TABLE.bound} {TABLE.error} {' '.join(map(str, cs))}"]
        rows += [f"{' '.join(map(str, key))} {first[key]} {second[key]}" for key in sorted(first)]
        path.write_text("\n".join(rows) + "\n")
        TABLE = None
    rows = path.read_text().splitlines()
    count, bound, error, *used = map(int, rows[0].split())
    first, second = {}, {}
    for row in rows[1:]:
        *key, a, b = map(int, row.split())
        first[tuple(key)], second[tuple(key)] = a, b
    return Sample(count, bound, error, tuple(used), first, second)


def ratios(table, weights):
    """beta y alpha - beta de cada capa, como test_rows.small_table."""
    out = {}
    for g, (shell, counts) in table.items():
        a = [c * w for c, w in zip(counts, weights)]
        b = max(a)
        top = max(sum(a[::2]), sum(a[1::2]))
        out[g, 0] = F(b, 10000 * shell)
        out[g, 1] = F(top - b, 10000 * shell)
    return out


def likelihood(sample, cs):
    """Razón de verosimilitud de cada patrón de exponentes."""
    absent = [(100 * p - new) / (100 * p - old) for p, new, old in zip(PRIMES, cs, sample.cs)]
    present = [new / old for new, old in zip(cs, sample.cs)]
    memo = {}

    def ratio(pattern):
        if pattern not in memo:
            memo[pattern] = prod(present[i] if t else absent[i] for i, t in enumerate(pattern))
        return memo[pattern]

    return ratio


def estimate(sample, table, weights, cs=None):
    """Estimación de C y su error típico para una tabla de precios."""
    w = ratios(table, weights)
    cs = checked(cs or sample.cs)
    ratio = likelihood(sample, cs)
    mean = square = 0.0
    for key, total in sample.first.items():
        r = float(w[key[:2]] * FLAT) * ratio(key[2:])
        mean += r * total / UNIT
        square += r * r * sample.second[key] / UNIT**2
    mean /= sample.count
    square /= sample.count
    scale = sample.bound / T.S
    spread = math.sqrt(max(0.0, square - mean * mean) / sample.count)
    grown = prod(max(1.0, new / old) for new, old in zip(cs, sample.cs))
    return grown * sample.error / T.S + scale * mean, scale * spread
