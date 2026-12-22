"""Margen del criterio en los prefijos difíciles de las búsquedas por corte.

    python3 -B -m reduction.margin.hard screen
    python3 -B -m reduction.margin.hard full NOMBRE...
    python3 -B -m reduction.margin.hard twelve REGISTRO

`screen` evalúa cada prefijo con solo sus clases fijadas y pesos unidad. El
criterio con menos clases fijadas sigue siendo una prueba válida, ahora para
toda compleción del prefijo. `full` completa el prefijo de forma adversa,
evalúa con pesos unidad, ajusta los pesos y evalúa de nuevo, siempre con las
etapas 11..97 en seis filas. `twelve` relee las disposiciones de un registro
de `full`, añade la del repositorio y da también el margen con doce filas en
las etapas 11..37.
"""

import sys
import time

from reduction.margin import early, middle, model, run, search, small

UNIT = (10000,) * 6


def prefixes():
    base = model.BASELINE
    items = [("base", model.Placement(base.core, base.base[:2]))] + model.roots()
    probe = dict(items)["109"]
    items.append(("109-18", model.Placement(probe.core, probe.base[:2])))
    return items


def show(name, place, weights, r):
    print(
        f"{name:8s} R {r['R']:.6f} etapas {r['early']:.6f} medio {r['middle']:.6f}"
        f" ±{r['spread']:.6f} margen {r['margin']:+.6f} pesos {weights}",
        flush=True,
    )
    print(f"         {place.key()}", flush=True)


def screen(sample):
    items = prefixes()
    results = run.batch([(p, UNIT) for _, p in items], sample)
    for (name, place), r in sorted(zip(items, results), key=lambda x: x[1]["margin"]):
        show(name, place, UNIT, r)


def full(sample, names, last=19):
    items = dict(prefixes())
    for name in names:
        start = time.time()
        prefix = items[name]
        fixed = tuple(m for m, _ in prefix.base)
        place = search.complete(prefix, UNIT, sample, last)
        place, value = search.refine(place, UNIT, sample, last, keep=fixed, passes=2)
        print(f"{name}: compleción en {time.time() - start:.0f} s", flush=True)
        show(name + " unidad", place, UNIT, run.evaluate(place, UNIT, sample))
        weights, value = search.tune(place, sample, last)
        if weights != UNIT:
            show(name, place, weights, run.evaluate(place, weights, sample))
        print(f"{name}: total {time.time() - start:.0f} s", flush=True)


def parse(path):
    """Disposiciones y pesos impresos por show en un registro."""
    lines = open(path).read().splitlines()
    for i, row in enumerate(lines):
        if " pesos " not in row:
            continue
        name = row.split(" R ")[0].strip()
        weights = tuple(int(x) for x in row.split(" pesos ")[1].strip("()").split(","))
        key = lines[i + 1].strip().split(" | ")
        pairs = [tuple(map(int, k.split(":"))) for k in key[1:]]
        place = model.Placement(
            tuple(map(int, key[0].split())),
            tuple(x for x in pairs if x[0] in model.BASE),
            tuple(x for x in pairs if x[0] in model.ANCHORS),
        )
        yield name, place, weights


def twelve(sample, path):
    jobs = list(parse(path))
    jobs.append(("repo unidad", model.BASELINE, UNIT))
    jobs.append(("repo", model.BASELINE, model.BASELINE_WEIGHTS))
    results = run.batch([(p, w) for _, p, w in jobs], sample, twelve=True)
    print("nombre           margen 6 filas  ganancia 12  mejor margen  pesos")
    for (name, place, weights), r in zip(jobs, results):
        print(
            f"{name:16s} {r['margin']:+.6f}       {r['gain12']:+.6f}    {r['margin12']:+.6f}"
            f"     {weights}",
            flush=True,
        )


def main():
    sample = middle.sample()
    small.catalogue()
    early.binary()
    if sys.argv[1] == "screen":
        screen(sample)
    elif sys.argv[1] == "twelve":
        twelve(sample, sys.argv[2])
    else:
        full(sample, sys.argv[2:])


if __name__ == "__main__":
    main()
