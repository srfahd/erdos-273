"""Tramo 101..200000: una muestra que sirve para todas las disposiciones.

La cota de reduction/test/README.md es lineal en los precios:

    C = sum_g beta(g) F(g) + (alpha(g) - beta(g)) A(g),

donde g recorre las 135 capas y F, A no dependen de la disposición. Aquí se
usa el muestreador de reduction/test/test_rows.py con precios constantes
beta = alpha - beta = 1/16 en todas las capas, se anota la capa y el tipo de
cada extracción y se repondera para cada tabla de precios. La puntuación de
cada estado la da reduction/test/score.cpp sin cambios.

Es una estimación estadística, no una cota. La puntuación domina al coste
verdadero, así que el sesgo es hacia arriba.
"""

import math
import multiprocessing
import os
import random
import subprocess
import sys
from fractions import Fraction as F
from math import gcd, prod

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


def universal():
    """Tabla del muestreador con precios 1/FLAT en ambos tipos y toda capa."""
    path = cache() / "flat-prices.txt"
    if not path.exists():
        path.write_text("".join(f"{g} {d} {d} 0 {d} 0 0 0\n" for g, d in sorted(shells().items())))
    saved = T.wts
    T.wts = (10000 // FLAT,) * 6
    table = T.Table.__new__(T.Table)
    try:
        table.__init__(path)
    except AssertionError:
        # The final assertion of Table bounds the envelope of one placement.
        assert hasattr(table, "cdf") and table.error * 10**6 < T.S
    finally:
        T.wts = saved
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
        state = (q, cap, n, start, target, *(h for pair in factors for h in pair))
        out.append((kind, g, " ".join(map(str, state))))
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
    """Sumas de y e y^2 por capa y tipo, con la envolvente y el resto."""

    def __init__(self, count, bound, error, first, second):
        self.count, self.bound, self.error = count, bound, error
        self.first, self.second = first, second


def sample(trials=1 << 20, seed=273, target=1536, jobs=None):
    global TABLE
    path = cache() / f"sample-{trials}-{seed}-{target}.txt"
    if not path.exists():
        jobs = jobs or min(10, os.cpu_count() or 1)
        TABLE = universal()
        chunk = trials // (4 * jobs)
        tasks = [(seed * 1000 + i, chunk, target) for i in range(4 * jobs)]
        tasks[-1] = (tasks[-1][0], trials - chunk * (4 * jobs - 1), target)
        with multiprocessing.get_context("fork").Pool(jobs) as pool:
            drawn = [d for part in pool.map(draw, tasks) for d in part]
        binary = scorer()
        size = -(-len(drawn) // jobs)
        procs = []
        for i in range(jobs):
            text = "".join(s + "\n" for _, _, s in drawn[i * size : (i + 1) * size])
            proc = subprocess.Popen([binary], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            procs.append((proc, text))
        scores = []
        import threading

        results = [None] * jobs

        def run(i):
            proc, text = procs[i]
            results[i] = proc.communicate(text)[0]

        threads = [threading.Thread(target=run, args=(i,)) for i in range(jobs)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        for out in results:
            scores += [int(row.split()[1]) for row in out.splitlines()]
        assert len(scores) == len(drawn) == trials
        first, second = {}, {}
        for (kind, g, _), y in zip(drawn, scores):
            assert 0 <= y <= UNIT
            first[g, kind] = first.get((g, kind), 0) + y
            second[g, kind] = second.get((g, kind), 0) + y * y
        rows = [f"{trials} {TABLE.bound} {TABLE.error}"]
        rows += [f"{g} {kind} {first[g, kind]} {second[g, kind]}" for g, kind in sorted(first)]
        path.write_text("\n".join(rows) + "\n")
        TABLE = None
    rows = path.read_text().splitlines()
    count, bound, error = map(int, rows[0].split())
    first, second = {}, {}
    for row in rows[1:]:
        g, kind, a, b = map(int, row.split())
        first[g, kind], second[g, kind] = a, b
    return Sample(count, bound, error, first, second)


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


def estimate(sample, table, weights):
    """Estimación de C y su error típico para una tabla de precios."""
    w = ratios(table, weights)
    mean = square = 0.0
    for cell, total in sample.first.items():
        r = float(w[cell] * FLAT)
        mean += r * total / UNIT
        square += r * r * sample.second[cell] / UNIT**2
    mean /= sample.count
    square /= sample.count
    scale = sample.bound / T.S
    spread = math.sqrt(max(0.0, square - mean * mean) / sample.count)
    return sample.error / T.S + scale * mean, scale * spread
