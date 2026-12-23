"""Completar un prefijo de forma adversa y elegir los pesos a favor.

El criterio debe valer para toda disposición de las 28 clases, y quien
demuestra elige los pesos por filas. Para un prefijo (núcleo, 180, 210) se
busca aquí una compleción que haga pequeño el margen y después los pesos que
lo hacen grande.

* complete: añade las clases restantes una a una. Para cada una calcula R
  con todos sus residuos, retiene los de menor R y elige entre ellos por
  R - coste(11..last) - tramo medio.
* refine: repite la elección de cada clase con las demás fijas.
* tune: ascenso por coordenadas en los pesos con el mismo objetivo.

Es una búsqueda heurística. No garantiza la peor compleción ni los mejores
pesos. Todo margen calculado con pesos concretos es un margen válido de esa
disposición, salvo el error muestral del tramo medio.
"""

import multiprocessing
import os
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from math import gcd

from reduction.margin import early, middle, prices, small
from reduction.margin.model import ANCHORS, BASE, PLACE, Q
from reduction.margin.run import REST, rest

JOBS = int(os.environ.get("EP273_JOBS", "10"))
POOL = None
THREADS = ThreadPoolExecutor(JOBS)


def pool():
    global POOL
    if POOL is None:
        POOL = multiprocessing.get_context("fork").Pool(JOBS)
    return POOL


def bound_of(args):
    return small.bound(*args)


def bounds(jobs):
    return pool().map(bound_of, jobs, chunksize=4)


def scores(places, weights, sample, last, known=None, cs=None):
    """R - coste(11..last) - tramo medio - resto, para varias disposiciones."""
    known = known or bounds([(p, weights) for p in places])
    tables = prices.tables(places)
    costs = list(THREADS.map(lambda t: early.cost(t, weights, last, cs), tables))
    out = []
    for r, c, t in zip(known, costs, tables):
        out.append(float(r - c - rest(cs)) - middle.estimate(sample, t, weights, cs)[0])
    return out


def residues(place, m):
    """Residuos de la clase m, uno por cada elección realmente distinta.

    Un ancla lleva residuo módulo mcd(m, 5040). En las demás clases con
    dígitos adicionales, los dígitos que ninguna clase fijada usa son
    equivalentes entre sí y basta el menor.
    """
    if m in BASE:
        return list(range(m))
    if m in ANCHORS:
        return list(range(gcd(m, Q)))
    used = {}
    for _, _, cond in place.extras():
        for q, d in cond:
            used.setdefault(q, set()).add(d)
    out = []
    for r in range(m):
        for q in PLACE:
            if m % (q * PLACE[q]) == 0:
                d = r // PLACE[q] % q
                spare = [x for x in range(q) if x not in used.get(q, ())]
                if d not in used.get(q, ()) and d != spare[0]:
                    break
        else:
            out.append(r)
    return out


def choose(place, m, weights, sample, last, keep=16, cs=None):
    """Residuo de la clase m que minimiza el objetivo.

    Se calcula R para los residuos que cubren casi tanta masa libre como el
    mejor, se retienen los keep de menor R junto con el residuo actual y se
    evalúa el objetivo completo en ellos. Nunca empeora la elección actual.
    """
    rest_of = place.without(m)
    current = dict(place.base + place.anchors + place.more).get(m)
    gain = small.bound(rest_of, weights, gains=m)
    floor = max(gain) * F(4, 5)
    options = [rest_of.with_class(m, r) for r in residues(rest_of, m) if gain[r] >= floor]
    if current is not None and place not in options:
        options.append(place)
    values = bounds([(p, weights) for p in options])
    order = sorted(range(len(options)), key=lambda i: values[i])
    short, seen = [], {}
    for i in order:
        if seen.get(values[i], 0) < 2:
            seen[values[i]] = seen.get(values[i], 0) + 1
            short.append(i)
        if len(short) == keep:
            break
    if current is not None:
        here = options.index(place)
        if here not in short:
            short.append(here)
    got = scores([options[i] for i in short], weights, sample, last, [values[i] for i in short], cs)
    best = min(range(len(short)), key=lambda k: got[k])
    if current is not None and got[best] > got[short.index(here)] - 1e-9:
        return place, got[short.index(here)]
    return options[short[best]], got[best]


def complete(place, weights, sample, last=23, moduli=BASE + ANCHORS, cs=None):
    fixed = dict(place.base + place.anchors + place.more)
    for m in moduli:
        if m not in fixed:
            place, value = choose(place, m, weights, sample, last, cs=cs)
    return place


def refine(place, weights, sample, last=23, keep=(180, 210), passes=6, moduli=BASE + ANCHORS, cs=None):
    """Descenso por coordenadas sobre las clases no fijadas hasta estabilizar."""
    value = None
    for _ in range(passes):
        changed = False
        for m in moduli:
            if m in keep:
                continue
            new, value = choose(place, m, weights, sample, last, cs=cs)
            changed |= new != place
            place = new
        if not changed:
            break
    return place, value


def alive(table):
    return [any(counts[r] for _, counts in table.values()) for r in range(6)]


def tune(place, sample, last=23, start=None, cs=None):
    """Pesos por filas que maximizan el objetivo, por ascenso coordenado."""
    table = prices.table(place)
    rows = alive(table)
    w = list(start or [10000 if x else 0 for x in rows])

    def value(candidates):
        known = bounds([(place, tuple(c)) for c in candidates])
        costs = list(THREADS.map(lambda c: early.cost(table, tuple(c), last, cs), candidates))
        return [
            float(r - c - REST) - middle.estimate(sample, table, tuple(v), cs)[0]
            for r, c, v in zip(known, costs, candidates)
        ]

    best = value([w])[0]
    for step in (2500, 1000, 400):
        moved, sweeps = True, 0
        while moved and sweeps < 3:
            moved, sweeps = False, sweeps + 1
            for r in range(6):
                if not rows[r]:
                    continue
                trial = []
                for delta in (-2 * step, -step, step, 2 * step):
                    x = min(10000, max(0, w[r] + delta))
                    if x != w[r] and x not in [t[r] for t in trial]:
                        trial.append(w[:r] + [x] + w[r + 1 :])
                if not trial:
                    continue
                got = value(trial)
                k = max(range(len(trial)), key=lambda i: got[i])
                if got[k] > best + 1e-7:
                    best, w, moved = got[k], trial[k], True
    return tuple(w), best


def tune_multipliers(place, weights, sample, start=None, last=37):
    """Multiplicadores de 11 a 37 que maximizan el margen, por coordenadas.

    El objetivo usa las etapas 11..last exactas. Las etapas posteriores solo
    dependen de estos multiplicadores a través de las leyes de las
    valoraciones, igual que el tramo medio, y se escalan con él. El margen
    definitivo se calcula aparte con todas las etapas.
    """
    table = prices.table(place)
    bound = small.bound(place, weights)
    cs = list(start or early.DEFAULT)
    rows, _ = early.stages(table, weights, 97, tuple(cs))
    later = float(F(sum(v for q, v in rows if q > last), 2**57))
    first = middle.estimate(sample, table, weights, tuple(cs))[0]

    def value(candidates):
        costs = list(THREADS.map(lambda c: early.cost(table, weights, last, tuple(c)), candidates))
        out = []
        for c, e in zip(candidates, costs):
            m = middle.estimate(sample, table, weights, tuple(c))[0]
            out.append(float(bound - e - rest(c)) - m - later * m / first)
        return out

    best = value([cs])[0]
    for step in (8, 4, 2):
        moved, sweeps = True, 0
        while moved and sweeps < 3:
            moved, sweeps = False, sweeps + 1
            for i, p in enumerate(early.PRIMES):
                trial = []
                for delta in (-2 * step, -step, step, 2 * step):
                    x = min(100 * p, max(100, cs[i] + delta))
                    if x != cs[i] and x not in [t[i] for t in trial]:
                        trial.append(cs[:i] + [x] + cs[i + 1 :])
                got = value(trial)
                k = max(range(len(trial)), key=lambda j: got[j])
                if got[k] > best + 1e-7:
                    best, cs, moved = got[k], trial[k], True
    return tuple(cs), best
