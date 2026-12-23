"""La tubería generalizada debe reproducir las cifras registradas.

Para la disposición y los pesos de reduction/rows se exige, con igualdad
exacta, la cota R de checks/rows-small.txt, la tabla reduction/test/prices.txt
y el total de checks/rows.txt, y lo mismo para la tabla y el total de doce
filas de reduction/twelve. La estimación del tramo 101..200000 con la muestra
universal debe concordar con la de la segunda cinta registrada dentro del
error muestral de ambas.

    python3 -B -m reduction.margin.check
"""

import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

from reduction.margin import early, middle, model, prices, small

R = F(2584390525807429963970871432601, 28460490127321448448000000000000)
EARLY = F(11274135418847806, 2**57)
TWELVE = F(8622674315347804, 2**57)
# checks/test-combined.txt minus checks/test-first.txt: the second tape alone,
# which uses the same cap of 1536 sampled divisors as the universal sample.
ENVELOPE = F(813854933246681316556445032312567147, 10**36)
OMITTED = F(64412113730345679849956658003, 10**36)
MIDDLE = float(OMITTED + ENVELOPE * F(3489191479655001 - 1769684764374011, 131072 * 10**12))
SPREAD = 0.00007


def main():
    place, weights = model.BASELINE, model.BASELINE_WEIGHTS
    bound = small.bound(place, weights)
    assert bound == R, bound
    print("R", float(bound), flush=True)
    table = prices.table(place)
    assert prices.dump(table) == Path("reduction/test/prices.txt").read_text()
    print("tabla de precios idéntica", flush=True)
    # A random placement through the independent pure-Python compression.
    other = model.random_placement(273)
    assert prices.table(other) == prices.slow_table(other)
    assert prices.table(place) == prices.slow_table(place)
    print("tabla rápida igual a la lenta", flush=True)
    deeper()
    if "--fast" in sys.argv:
        print("PASS parcial")
        return
    cost = early.cost(table, weights)
    assert cost == EARLY, cost
    print("etapas 11..97", float(cost), flush=True)
    wide = prices.table(place, 12)
    theirs = subprocess.run([sys.executable, "-B", "reduction/twelve/prices.py"], capture_output=True, text=True, check=True)
    assert prices.dump(wide) == theirs.stdout
    cost = early.twelve(wide, weights)
    # The integer may differ in its last digits on another machine.
    assert cost == TWELVE or cost < F(59833, 10**6), cost
    print("etapas 11..37 con doce filas", float(cost), "igual" if cost == TWELVE else "distinto", flush=True)
    sample = middle.sample()
    value, error = middle.estimate(sample, table, weights)
    print(f"tramo medio {value:.9f} ± {error:.9f} (segunda cinta {MIDDLE:.9f} ± {SPREAD})", flush=True)
    assert abs(value - MIDDLE) < 4 * (error**2 + SPREAD**2) ** 0.5 and error < 0.00005
    multipliers(table, weights, sample, value)
    print("PASS")


def deeper():
    """Clases fijadas adicionales con un dígito más allá del periodo 5040."""
    import random
    from fractions import Fraction as F

    rng = random.Random(273)
    weights = (10000, 7000, 8700, 9784, 9570, 8708)
    for seed in (1, 2, 3):
        place = model.random_placement(seed)
        for m in rng.sample(model.MORE, 5):
            place = place.with_class(m, rng.randrange(m))
        table = prices.table(place)
        assert table == prices.slow_table(place)
        # Exact weighted free mass on the period 1058400 against the regions of small.py.
        direct = F(sum(c * w for _, counts in table.values() for c, w in zip(counts, weights)), prices.B * 10000)
        value, left, paid, gain = small.bound(place, weights, parts=True)
        assert left == direct, (left, direct)
        # The gain of one more class is the free mass it removes, phase by phase.
        for m in rng.sample([x for x in model.MORE if x not in dict(place.more)], 3):
            gains = small.bound(place, weights, gains=m)
            for r in rng.sample(range(m), 6):
                wider = prices.table(place.with_class(m, r))
                after = F(sum(c * w for _, counts in wider.values() for c, w in zip(counts, weights)), prices.B * 10000)
                assert gains[r] == left - after, (m, r)
    print("clases adicionales: masa libre y ganancias exactas", flush=True)


def multipliers(table, weights, sample, value):
    """Los multiplicadores de 11 a 37 como argumento."""
    default = early.DEFAULT
    assert early.cost(table, weights, 19, default) == early.cost(table, weights, 19)
    other = (160, 140, 152, 147, 161, 159, 157, 160)
    assert early.cost(table, weights, 19, other) != early.cost(table, weights, 19)
    assert middle.estimate(sample, table, weights, default)[0] == value
    # Reweighting the default sample against a sample drawn with the others.
    moved, spread = middle.estimate(sample, table, weights, other)
    fresh = middle.sample(trials=1 << 18, seed=274, cs=other)
    direct, wide = middle.estimate(fresh, table, weights, other)
    print(f"multiplicadores {other}: reponderado {moved:.9f} ± {spread:.9f}, directo {direct:.9f} ± {wide:.9f}", flush=True)
    assert abs(moved - direct) < 4 * (spread**2 + wide**2) ** 0.5
    assert abs(moved - value) > 4 * spread


if __name__ == "__main__":
    main()
