"""La comparación de dígitos de PROOF.md §3, exhaustiva en grupos mínimos.

Para n = 4, 6, 8 y 9 se recorren todos los conjuntos supervivientes, todos
los órdenes de los dígitos, todos los multiconjuntos de hasta k términos
(d, a) de peso uno y todos los umbrales enteros de la bisagra (z - t)_+.
Entre enteros consecutivos ambos lados son lineales en t, así que esto
demuestra la desigualdad para todo umbral real en esos casos.
"""

from itertools import combinations_with_replacement, permutations
from math import gcd

from audit.toy import compress, digits

CASES = [([(2, 2)], 4), ([(2, 1), (3, 1)], 4), ([(2, 3)], 3), ([(3, 2)], 3)]


def run(coords, terms):
    n = 1
    for p, e in coords:
        n *= p**e
    places = [(d, a) for d in range(2, n + 1) if n % d == 0 for a in range(d)]
    shell = [gcd(x, n) for x in range(n)]
    checked = equal = 0
    for order in permutations(digits(coords)):
        packed = []
        for s in range(1 << n):
            out = compress([s >> x & 1 for x in range(n)], coords, list(order))
            packed.append([x for x in range(n) if out[x]])
        members = [[x for x in range(n) if s >> x & 1] for s in range(1 << n)]
        for k in range(1, terms + 1):
            for chosen in combinations_with_replacement(places, k):
                weight = [sum(1 for d, a in chosen if (x - a) % d == 0) for x in range(n)]
                aligned = [sum(1 for d, _ in chosen if b % d == 0) for b in range(n + 1)]
                for t in range(k):
                    left = [max(0, w - t) for w in weight]
                    right = [max(0, aligned[shell[x]] - t) for x in range(n)]
                    for s in range(1 << n):
                        lhs = sum(left[x] for x in members[s])
                        rhs = sum(right[x] for x in packed[s])
                        if lhs > rhs:
                            raise SystemExit(f"Contraejemplo: n={n} orden={order} términos={chosen} t={t} S={s}")
                        checked += 1
                        equal += lhs == rhs and lhs > 0
    return n, checked, equal


def main():
    for coords, terms in CASES:
        n, checked, equal = run(coords, terms)
        print(f"n={n}: {checked} casos, {equal} igualdades positivas, ningún contraejemplo")
    print("PASS")


if __name__ == "__main__":
    main()
