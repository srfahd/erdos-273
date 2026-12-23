"""Coste de las etapas 11..97 con reduction/rows/grid.cpp y twelve.cpp.

El programa original lleva escritos los pesos de una disposición y supone
que la fila 1 tiene peso cero. Aquí se compila una copia con cinco
sustituciones textuales: pesos, ruta de la tabla y último primo por la línea
de órdenes, las seis filas, la paridad impar completa en los estados grandes
y sin la comparación final con 0.078231. Con los pesos originales el total
es idéntico al registrado.

twelve.cpp, para las etapas 11..37 con doce filas, solo necesita los pesos
por la línea de órdenes y perder dos comparaciones propias de la disposición
original. Sus propuestas usan coma flotante, así que las últimas cifras del
total entero pueden depender de la máquina. Todo total es una cota válida.

En ambos programas los ocho multiplicadores de 11 a 37, en centésimas, pasan
también a la línea de órdenes. Con los originales nada cambia.
"""

import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path

from reduction.margin.model import ROOT, cache
from reduction.margin.prices import build, dump

PRIMES = (11, 13, 17, 19, 23, 29, 31, 37)
DEFAULT = (148, 149, 152, 147, 161, 159, 157, 160)
COEF = [("int coef(int p) {", "int CS[8] = {148, 149, 152, 147, 161, 159, 157, 160};\nint coef(int p) {")]
COEF += [
    (f"  case {p}:\n    return {c};\n", f"  case {p}:\n    return CS[{i}];\n")
    for i, (p, c) in enumerate(zip(PRIMES, DEFAULT))
]
PATCHES = COEF + [
    ("const int labels[] = {0, 2, 3, 4, 5};", "const int labels[] = {0, 1, 2, 3, 4, 5};"),
    (
        "i64 ma = max(p.row[0] + p.row[2] + p.row[4], p.row[3] + p.row[5]);",
        "i64 ma = max(p.row[0] + p.row[2] + p.row[4], p.row[1] + p.row[3] + p.row[5]);",
    ),
    (
        'int main() {\n  ifstream file("prices");\n  const i64 weights[] = {10000, 0, 8700, 9784, 9570, 8708};',
        "int main(int argc, char **argv) {\n  assert(argc == 17);\n  ifstream file(argv[1]);\n"
        "  i64 weights[6];\n  for (int i = 0; i < 6; i++)\n    weights[i] = atoll(argv[2 + i]);\n"
        "  const int last = atoi(argv[8]);\n  for (int i = 0; i < 8; i++)\n    CS[i] = atoi(argv[9 + i]);",
    ),
    ("    if (q >= 11) {", "    if (q >= 11 && q <= last) {"),
    ("  assert((big)total * 1000000 < 78231 * (big)S);\n", ""),
]


def binary():
    text = (ROOT / "reduction/rows/grid.cpp").read_text()
    for old, new in PATCHES:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    source = cache() / "grid_any.cpp"
    if not source.exists() or source.read_text() != text:
        source.write_text(text)
    return build(source, "-ftrapv")


def checked(cs):
    cs = tuple(cs or DEFAULT)
    assert len(cs) == 8 and all(100 <= c <= 100 * p for c, p in zip(cs, PRIMES))
    return cs


def stages(table, weights, last=97, cs=None):
    """Lista de (q, coste) y total exacto en unidades de 2^-57."""
    assert len(weights) == 6 and all(0 <= w <= 10000 for w in weights)
    cs = checked(cs)
    with tempfile.NamedTemporaryFile("w", dir=cache(), suffix=".prices", delete=False) as f:
        f.write(dump(table))
    try:
        out = subprocess.run(
            [binary(), f.name, *map(str, weights), str(last), *map(str, cs)],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.splitlines()
    finally:
        Path(f.name).unlink()
    rows = [(int(s.split()[0]), int(s.split()[-1])) for s in out[:-1]]
    head, total, slash, scale = out[-1].split()
    assert head == "total" and int(scale) == 2**57 and int(total) == sum(v for _, v in rows)
    return rows, F(int(total), 2**57)


def cost(table, weights, last=97, cs=None):
    return stages(table, weights, last, cs)[1]


TWELVE = COEF + [
    (
        "int main() {\n  const i64 weights[] = {10000, 0, 8700, 9784, 9570, 8708};",
        "int main(int argc, char **argv) {\n  assert(argc == 15);\n  i64 weights[6];\n"
        "  for (int i = 0; i < 6; i++)\n    weights[i] = atoll(argv[1 + i]);\n"
        "  for (int i = 0; i < 8; i++)\n    CS[i] = atoi(argv[7 + i]);",
    ),
    ("  assert(labels.size() == 6 && prices.size() == 108);", "  assert(prices.size() == 108);"),
    ("  assert((big)total * 1000000 < (big)S * 59833);\n", ""),
]


def twelve(table, weights, cs=None):
    """Coste de las etapas 11..37 con doce filas, en unidades de 2^-57."""
    cs = checked(cs)
    text = (ROOT / "reduction/twelve/twelve.cpp").read_text()
    for old, new in TWELVE:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    source = cache() / "twelve_any.cpp"
    if not source.exists() or source.read_text() != text:
        source.write_text(text)
    out = subprocess.run(
        [build(source, "-ftrapv"), *map(str, weights), *map(str, cs)],
        input=dump(table),
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    head, total, slash, scale = out[-1].split()
    assert head == "total" and int(scale) == 2**57
    return F(int(total), 2**57)
