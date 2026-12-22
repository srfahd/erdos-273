"""Margen del criterio de reduction/README.md para una disposición.

    margen = R - coste(11..97) - coste(101..200000) - 0.000507,

donde 0.000507 suma el truncamiento 0.000026 y la cola 0.000481 por encima
de 200000 (reduction/tail/phase.md). El tramo medio es una estimación. Con
twelve=True se añade el margen que resulta de pagar las etapas 11..37 con
doce filas (reduction/twelve) en lugar de seis.
"""

from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F

from reduction.margin import early, middle, prices, small

REST = F(507, 10**6)


def evaluate(place, weights, sample, last=97, table=None, twelve=False):
    table = table or prices.table(place)
    bound = small.bound(place, weights)
    rows, first = early.stages(table, weights, last)
    second, spread = middle.estimate(sample, table, weights)
    out = {
        "R": float(bound),
        "early": float(first),
        "middle": second,
        "spread": spread,
        "margin": float(bound - first - REST) - second,
    }
    if twelve:
        six = F(sum(v for q, v in rows if q <= 37), 2**57)
        better = early.twelve(prices.table(place, 12), weights)
        out["gain12"] = float(six - better)
        out["margin12"] = out["margin"] + max(0.0, out["gain12"])
    return out


def batch(jobs, sample, workers=10, last=97, twelve=False):
    """Evalúa en paralelo una lista de (disposición, pesos)."""
    tables = prices.tables([p for p, _ in jobs])
    with ThreadPoolExecutor(workers) as pool:
        work = lambda a: evaluate(a[0][0], a[0][1], sample, last, a[1], twelve)
        return list(pool.map(work, zip(jobs, tables)))
