"""El argumento del punto privado de SMOOTH.md §5 sobre cubrimientos pequeños.

En un cubrimiento irredundante con mcm L, mayor primo q y q^h || L, debe
haber al menos q módulos con mayor primo q y valoración exacta h, y q de
ellos cuyas clases reducidas módulo m/q tienen un punto común. Se generan
cubrimientos voraces con módulos distintos, se eliminan las clases
redundantes y se comprueba la conclusión siguiendo la construcción del texto.
"""

import argparse
import random
from math import lcm, prod

from audit.fibres import greedy_cover
from audit.toy import val

SHAPES = [
    [(2, 2), (3, 1), (5, 1)],
    [(2, 3), (3, 2)],
    [(2, 1), (3, 1), (5, 1), (7, 1)],
    [(2, 2), (3, 2), (5, 1)],
    [(2, 1), (3, 2), (5, 2)],
    [(2, 4), (3, 1), (5, 1)],
]


def irredundant(rng, n, classes):
    classes = list(classes)
    rng.shuffle(classes)
    cover = [0] * n
    for m, a in classes:
        for x in range(a, n, m):
            cover[x] += 1
    kept = []
    for m, a in classes:
        if all(cover[x] > 1 for x in range(a, n, m)):
            for x in range(a, n, m):
                cover[x] -= 1
        else:
            kept.append((m, a))
    assert all(cover)
    return kept, cover


def case(rng, index):
    coords = SHAPES[index % len(SHAPES)]
    n = prod(p**e for p, e in coords)
    kept, cover = irredundant(rng, n, greedy_cover(rng, n))
    total = lcm(*[m for m, _ in kept])
    q = max(p for p, _ in coords if total % p == 0)
    h = val(total, q)
    top = [(m, a) for m, a in kept if val(m, q) == h]
    if len(top) < q:
        raise SystemExit("Menos de q módulos con la valoración máxima")
    assert all(max(p for p, _ in coords if m % p == 0) == q for m, _ in top)
    # A private point of one of them, then the q translates by L/q.
    m, a = top[0]
    x = next(y for y in range(a, n, m) if cover[y] == 1)
    chosen = []
    for t in range(q):
        y = (x + t * total // q) % n
        owners = [(k, b) for k, b in kept if (y - b) % k == 0]
        if any(val(k, q) != h for k, _ in owners):
            raise SystemExit("Un trasladado cae en una clase de valoración menor")
        chosen.append(owners[0])
    if len(set(chosen)) != q:
        raise SystemExit("Dos trasladados comparten clase")
    if any((x - b) % (k // q) for k, b in chosen):
        raise SystemExit("Las clases reducidas no contienen el punto privado")
    return len(kept)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=600)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    sizes = [case(rng, i) for i in range(args.cases)]
    print(f"cubrimientos irredundantes {args.cases}, entre {min(sizes)} y {max(sizes)} clases, fallos 0")
    print("PASS")


if __name__ == "__main__":
    main()
