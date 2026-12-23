"""Disposiciones de las clases pequeñas del criterio de reduction/README.md.

Una disposición fija las 16 clases del núcleo, algunas de las ocho clases
base (módulos que dividen a 5040) y algunas de las cuatro anclas 96, 108,
100 y 196. El residuo de un ancla se da módulo mcd(m, 5040) y su dígito
adicional es cero, como en reduction/rows/table.py.

Puede fijar además otras clases cuyo módulo divide al periodo 1058400, con
su residuo completo. Cada una usa el dígito adicional de uno o más primos.
"""

import os
import random
import tempfile
from dataclasses import dataclass
from math import gcd
from pathlib import Path

CORE = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)
Q = 5040
BASE = (180, 210, 240, 280, 336, 420, 630, 1008)
ANCHORS = (96, 108, 100, 196)
B = 1058400
PLACE = {2: 16, 3: 9, 5: 5, 7: 7}
# Next admissible moduli dividing the period, by decreasing density.
MORE = (150, 270, 378, 400, 432, 490, 540, 600, 672, 700)
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent


@dataclass(frozen=True)
class Placement:
    core: tuple
    base: tuple = ()
    anchors: tuple = ()
    more: tuple = ()

    def __post_init__(self):
        assert len(self.core) == len(CORE)
        assert all(0 <= r < m for m, r in zip(CORE, self.core))
        assert all(m in BASE and 0 <= r < m for m, r in self.base)
        assert all(m in ANCHORS and 0 <= r < gcd(m, Q) for m, r in self.anchors)
        for m, r in self.more:
            assert B % m == 0 and Q % m and m not in ANCHORS and 0 <= r < m
        assert len(dict(self.base)) == len(self.base)
        assert len(dict(self.anchors)) == len(self.anchors)
        assert len(dict(self.more)) == len(self.more)

    def with_class(self, m, r):
        """La misma disposición con la clase de módulo m fijada en r."""
        if m in BASE:
            rest = tuple(x for x in self.base if x[0] != m)
            return Placement(self.core, tuple(sorted(rest + ((m, r),))), self.anchors, self.more)
        if m in ANCHORS:
            rest = tuple(x for x in self.anchors if x[0] != m)
            order = sorted(rest + ((m, r),), key=lambda x: ANCHORS.index(x[0]))
            return Placement(self.core, self.base, tuple(order), self.more)
        rest = tuple(x for x in self.more if x[0] != m)
        return Placement(self.core, self.base, self.anchors, tuple(sorted(rest + ((m, r),))))

    def without(self, m):
        return Placement(
            self.core,
            tuple(x for x in self.base if x[0] != m),
            tuple(x for x in self.anchors if x[0] != m),
            tuple(x for x in self.more if x[0] != m),
        )

    def extras(self):
        """Clases con dígitos adicionales: módulo, proyección y sus dígitos."""
        for m, r in self.anchors:
            yield m, r, tuple((p, 0) for p in PLACE if m % (p * PLACE[p]) == 0)
        for m, r in self.more:
            cond = tuple((p, r // PLACE[p] % p) for p in PLACE if m % (p * PLACE[p]) == 0)
            yield m, r % gcd(m, Q), cond

    def full(self):
        """Todas las clases fijadas con su residuo completo módulo m."""
        out = list(zip(CORE, self.core)) + list(self.base)
        for m, r in self.anchors:
            g = gcd(m, Q)
            p = m // g
            out.append((m, next(j for j in range(r, m, g) if j // PLACE[p] % p == 0)))
        return out + list(self.more)

    def key(self):
        parts = [" ".join(map(str, self.core))]
        parts += [f"{m}:{r}" for m, r in self.base + self.anchors + self.more]
        return " | ".join(parts)


# reduction/rows/small_exact.py
BASELINE = Placement(
    (0, 1, 1, 9, 2, 5, 15, 11, 14, 27, 26, 18, 10, 65, 78, 53),
    ((180, 123), (210, 192), (240, 22), (280, 230), (336, 330), (420, 318), (630, 503), (1008, 954)),
    ((96, 10), (108, 17), (100, 19), (196, 14)),
)
BASELINE_WEIGHTS = (10000, 0, 8700, 9784, 9570, 8708)


def roots():
    """Prefijos difíciles de las búsquedas por corte: núcleo, 180 y 210.

    Las 21 filas de cut/next/phases.txt, que fallaron en 127, y los dos
    diagnósticos anteriores de branches/README.md y weights/example.cpp.
    """
    out = []
    lines = (ROOT / "cut/next/phases.txt").read_text().splitlines()
    for k, line in enumerate(lines):
        v = tuple(map(int, line.split()))
        out.append((f"127-{k + 1:02d}", Placement(v[:16], ((180, v[16]), (210, v[17])))))
    probe = (0, 1, 1, 6, 2, 3, 5, 2, 17, 47, 1, 21, 23, 14, 101, 81)
    out.append(("97", Placement(probe, ((180, 15), (210, 53)))))
    probe = (0, 1, 1, 6, 2, 5, 15, 10, 17, 27, 1, 35, 23, 22, 10, 11)
    base = ((180, 155), (210, 3), (240, 14), (280, 13))
    out.append(("109", Placement(probe, base)))
    return out


def random_placement(seed):
    rng = random.Random(seed)
    return Placement(
        tuple(rng.randrange(m) for m in CORE),
        tuple((m, rng.randrange(m)) for m in BASE),
        tuple((m, rng.randrange(gcd(m, Q))) for m in ANCHORS),
    )


def cache():
    path = Path(os.environ.get("EP273_CACHE", Path(tempfile.gettempdir()) / "ep273-margin"))
    path.mkdir(parents=True, exist_ok=True)
    return path
