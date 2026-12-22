"""Tabla de precios de reduction/rows/table.py para cualquier disposición.

En el periodo 1058400 se marca el complemento de las clases fijadas, se
comprime dentro de cada fila módulo 6 y se cuentan los supervivientes de
cada fila en cada una de las 135 capas. table() usa prices.cpp; slow_table()
es una segunda implementación en Python puro para contrastarla.
"""

import os
import subprocess
from math import gcd

from reduction.margin.model import CORE, HERE, Q, cache

B = 1058400
STEPS = [(2, 2, 32), (2, 4, 32), (2, 8, 32), (3, 3, 27), (5, 1, 25), (7, 1, 49), (2, 16, 32), (3, 9, 27), (5, 5, 25), (7, 7, 49)]


def build(source, *flags):
    """Compila un programa de este directorio en la caché y devuelve su ruta."""
    target = cache() / (source.stem + "".join(flags).replace("/", "_"))
    if not target.exists() or target.stat().st_mtime < source.stat().st_mtime:
        compiler = os.environ.get("CXX", "c++")
        subprocess.run([compiler, "-O3", "-std=c++17", *flags, str(source), "-o", str(target)], check=True)
    return target


def line(place):
    parts = list(place.core)
    for m, r in place.base + place.anchors:
        parts += [m, r]
    return " ".join(map(str, parts))


def tables(places, rows=6):
    """Tablas de varias disposiciones en una sola ejecución."""
    text = "".join(line(p) + "\n" for p in places)
    command = [build(HERE / "prices.cpp"), str(rows)]
    out = subprocess.run(command, input=text, capture_output=True, text=True, check=True)
    blocks = out.stdout.split("\n\n")[: len(places)]
    result = []
    for block in blocks:
        table = {}
        for row in block.strip().splitlines():
            e, shell, *counts = map(int, row.split())
            table[e] = (shell, tuple(counts))
        assert len(table) == (135 if rows == 6 else 108)
        result.append(table)
    return result


def table(place, rows=6):
    return tables([place], rows)[0]


def dump(table):
    return "".join(f"{e} {shell} {' '.join(map(str, c))}\n" for e, (shell, c) in sorted(table.items()))


def slow_table(place):
    alive = bytearray([1]) * B
    for m, r in list(zip(CORE, place.core)) + list(place.base):
        alive[r::m] = bytes(len(range(r, B, m)))
    for m, r in place.anchors:
        g = gcd(m, Q)
        p = m // g
        b = 1
        while Q % (b * p) == 0:
            b *= p
        for x in range(r, B, g):
            if x // b % p == 0:
                alive[x] = 0
    for p, place_value, full in STEPS:
        stride = next(i for i in range(0, B, B // full) if i % full == place_value)
        for x in range(B):
            if x // place_value % p:
                continue
            cells = [(x + k * stride) % B for k in range(p)]
            count = sum(alive[c] for c in cells)
            for k, c in enumerate(cells):
                alive[c] = k < count
    table = {}
    for x in range(B):
        e = gcd(x // 2, 16) * gcd(x // 3, 9) * gcd(x, 25) * gcd(x, 49)
        shell, counts = table.get(e, (0, [0] * 6))
        counts[x % 6] += alive[x]
        table[e] = (shell + 1, counts)
    return {e: (shell, tuple(c)) for e, (shell, c) in table.items()}
