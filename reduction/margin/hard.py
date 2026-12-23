"""Margen del criterio en los prefijos difíciles de las búsquedas por corte.

    python3 -B -m reduction.margin.hard screen
    python3 -B -m reduction.margin.hard full NOMBRE...
    python3 -B -m reduction.margin.hard twelve REGISTRO
    python3 -B -m reduction.margin.hard multipliers REGISTRO NOMBRE...
    python3 -B -m reduction.margin.hard shifts REGISTRO NOMBRE
    python3 -B -m reduction.margin.hard stages REGISTRO NOMBRE
    python3 -B -m reduction.margin.hard deeper REGISTRO NOMBRE...
    python3 -B -m reduction.margin.hard harden REGISTRO NOMBRE...

`screen` evalúa cada prefijo con solo sus clases fijadas y pesos unidad. El
criterio con menos clases fijadas sigue siendo una prueba válida, ahora para
toda compleción del prefijo. `full` completa el prefijo de forma adversa,
evalúa con pesos unidad, ajusta los pesos y evalúa de nuevo, siempre con las
etapas 11..97 en seis filas. `twelve` relee las disposiciones de un registro
de `full`, añade la del repositorio y da también el margen con doce filas en
las etapas 11..37. `multipliers` toma disposiciones de ese registro (o `repo`)
y ajusta para cada una los ocho multiplicadores de 11 a 37 y los pesos.
`shifts` evalúa una disposición con los ocho multiplicadores desplazados a la vez
y `stages` la compara término a término con la del repositorio. `deeper` fija
además las diez clases siguientes del periodo 1058400, elegidas una a una
para hacer pequeño el margen, y evalúa el resultado. `harden` parte de un
registro de `deeper` y repite la elección de todas las clases salvo 180 y 210.
"""

import sys
import time

from reduction.margin import early, middle, model, prices, run, search, small

UNIT = (10000,) * 6


def prefixes():
    base = model.BASELINE
    items = [("base", model.Placement(base.core, base.base[:2]))] + model.roots()
    probe = dict(items)["109"]
    items.append(("109-18", model.Placement(probe.core, probe.base[:2])))
    return items


def show(name, place, weights, r, twelve=False):
    extra = f" con doce filas {r['margin12']:+.6f}" if twelve else ""
    print(
        f"{name:8s} R {r['R']:.6f} etapas {r['early']:.6f} medio {r['middle']:.6f}"
        f" ±{r['spread']:.6f} margen {r['margin']:+.6f}{extra} pesos {weights}",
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
            tuple(x for x in pairs if x[0] not in model.BASE + model.ANCHORS),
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


def multipliers(sample, path, names):
    """Ajusta multiplicadores y pesos de las disposiciones de un registro."""
    found = {name: (place, weights) for name, place, weights in parse(path)}
    found["repo"] = (model.BASELINE, UNIT)
    for name in names:
        start = time.time()
        place, weights = found[name]
        before = run.evaluate(place, weights, sample, twelve=True)
        cs, value = search.tune_multipliers(place, weights, sample)
        weights, value = search.tune(place, sample, start=weights, cs=cs)
        cs, value = search.tune_multipliers(place, weights, sample, start=cs)
        after = run.evaluate(place, weights, sample, twelve=True, cs=cs)
        print(f"{name}: {time.time() - start:.0f} s", flush=True)
        print(f"         {place.key()}", flush=True)
        print(
            f"         originales {early.DEFAULT}: margen {before['margin']:+.6f},"
            f" con doce filas {before['margin12']:+.6f}",
            flush=True,
        )
        print(
            f"         ajustados  {cs}: margen {after['margin']:+.6f},"
            f" con doce filas {after['margin12']:+.6f}, pesos {weights}",
            flush=True,
        )
        print(
            f"         R {after['R']:.6f} etapas {after['early']:.6f} medio {after['middle']:.6f}"
            f" ±{after['spread']:.6f} resto {float(run.rest(cs)):.6f}",
            flush=True,
        )


def shifts(sample, path, name):
    """Margen con seis filas al desplazar juntos los ocho multiplicadores."""
    place, weights = {n: (p, w) for n, p, w in parse(path)}[name]
    base = early.DEFAULT
    options = {f"todos {d / 100:+.2f}": tuple(c + d for c in base) for d in (-30, -20, -10, 0, 10, 25)}
    options["constante 1.30"] = (130,) * 8
    options["constante 1.54"] = (154,) * 8
    options["creciente 1.30 a 1.70"] = (130, 135, 140, 145, 150, 160, 165, 170)
    work = lambda cs: run.evaluate(place, weights, sample, cs=cs)
    with run.ThreadPoolExecutor(9) as pool:
        results = list(pool.map(work, options.values()))
    print(f"{name}: {place.key()}")
    for (label, cs), r in zip(options.items(), results):
        print(
            f"{label:22s} etapas {r['early']:.6f} medio {r['middle']:.6f}"
            f" resto {float(run.rest(cs)):.6f} margen {r['margin']:+.6f}",
            flush=True,
        )


def stages(sample, path, name):
    """Compara término a término una disposición con la del repositorio."""
    place, weights = {n: (p, w) for n, p, w in parse(path)}[name]
    pairs = [(place, weights), (model.BASELINE, UNIT)]
    tables = [prices.table(p) for p, _ in pairs]
    with run.ThreadPoolExecutor(2) as pool:
        costs = list(pool.map(lambda a: early.stages(a[0], a[1][1]), zip(tables, pairs)))
    parts = [[float(x) for x in small.bound(p, w, parts=True)] for p, w in pairs]
    print(f"{'':14s} {name:>9s}  {'repo':>9s}  razón")
    for label, x, y in zip(["R", "masa libre", "máximos", "bosque"], *parts):
        print(f"{label:14s} {x:.6f}   {y:.6f}  {x / y:.3f}")
    for (q, x), (_, y) in zip(costs[0][0], costs[1][0]):
        print(f"q = {q:<10d} {x / 2**57:.6f}   {y / 2**57:.6f}  {x / y:.3f}")
    x, y = float(costs[0][1]), float(costs[1][1])
    print(f"{'etapas 11..97':14s} {x:.6f}   {y:.6f}  {x / y:.3f}")
    x, y = (middle.estimate(sample, t, w)[0] for t, (_, w) in zip(tables, pairs))
    print(f"{'tramo medio':14s} {x:.6f}   {y:.6f}  {x / y:.3f}")


def deeper(sample, path, names, last=19):
    """Fija además las diez clases de model.MORE, elegidas de forma adversa."""
    found = {name: (place, weights) for name, place, weights in parse(path)}
    found["repo"] = (model.BASELINE, UNIT)
    for name in names:
        start = time.time()
        place, weights = found[name]
        show(name + " 28", place, weights, run.evaluate(place, weights, sample, twelve=True), True)
        for m in model.MORE:
            place, value = search.choose(place, m, weights, sample, last)
            print(f"         {m}: residuo {dict(place.more)[m]}, objetivo parcial {value:+.6f}", flush=True)
        place, value = search.refine(place, weights, sample, last, keep=(), passes=2, moduli=model.MORE)
        print(f"{name}: clases elegidas en {time.time() - start:.0f} s", flush=True)
        show(name + " 38", place, weights, run.evaluate(place, weights, sample, twelve=True), True)
        tuned, value = search.tune(place, sample, last, start=weights)
        if tuned != weights:
            show(name + " 38", place, tuned, run.evaluate(place, tuned, sample, twelve=True), True)
        print(f"{name}: total {time.time() - start:.0f} s", flush=True)


def harden(sample, path, names, last=19):
    """Deja que todas las clases salvo 180 y 210 respondan a las añadidas."""
    found = {name: (place, weights) for name, place, weights in parse(path)}
    for name in names:
        start = time.time()
        place, weights = found[name]
        everything = model.BASE + model.ANCHORS + model.MORE
        place, value = search.refine(place, weights, sample, last, passes=2, moduli=everything)
        print(f"{name}: descenso conjunto en {time.time() - start:.0f} s", flush=True)
        show(name + " +", place, weights, run.evaluate(place, weights, sample, twelve=True), True)
        tuned, value = search.tune(place, sample, last, start=weights)
        if tuned != weights:
            show(name + " +", place, tuned, run.evaluate(place, tuned, sample, twelve=True), True)
        print(f"{name}: total {time.time() - start:.0f} s", flush=True)


def main():
    sample = middle.sample()
    small.catalogue()
    early.binary()
    if sys.argv[1] == "screen":
        screen(sample)
    elif sys.argv[1] == "twelve":
        twelve(sample, sys.argv[2])
    elif sys.argv[1] == "multipliers":
        multipliers(sample, sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "shifts":
        shifts(sample, sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "stages":
        stages(sample, sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "deeper":
        deeper(sample, sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "harden":
        harden(sample, sys.argv[2], sys.argv[3:])
    else:
        full(sample, sys.argv[2:])


if __name__ == "__main__":
    main()
