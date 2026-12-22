"""Diagnóstico: compuestos que la criba unilateral deja en la lista.

Los programas de etapas (split/smooth.cpp, transport/stages.cpp,
adaptive/stages.cpp, dozen/tariff.cpp, dozen/cross.cpp) solo eliminan un
módulo fq^e cuando fq^e + 1 tiene un divisor primo hasta 127 o falla el
test de Fermat en base 2. Conservar de más es válido para una cota superior,
pero la lista retiene pseudoprimos de Fermat tan pequeños como
49141 = 157·313 y 90751 = 151·601.

Este programa recorre los cofactores pares f hasta --limit en cada etapa
hasta 113 y suma el peso lineal Pr(f | T) a/q (o a b/q^e) de los módulos
conservados cuyo sucesor es compuesto según Miller–Rabin determinista. Ese
peso es una cota superior de lo que bajaría la tarifa; audit.stage --true
da la bajada exacta en las primeras etapas.
"""

import argparse

from audit.crossing import AS, BS, PS
from audit.numbers import is_prime
from audit.stage import screened


def cofactors(j, limit):
    """Pares (f, Pr(f | T)) con f par, f <= limit y primos menores que PS[j]."""
    out = []

    def rec(i, n, h):
        if i == j:
            out.append((n, h))
            return
        p, a, b = PS[i], AS[i] / 100, BS[i] / 100
        if i:
            rec(i + 1, n, h)
        m, t, e = n * p, h * a / p, 1
        while m <= limit:
            rec(i + 1, m, t)
            e += 1
            m *= p
            t *= (b if e == 2 else 1) / p

    rec(0, 1, 1.0)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10**6)
    args = parser.parse_args()
    assert not screened(49141) and 49141 == 157 * 313 and (49141 - 1) % 13 == 0
    assert not screened(90751) and 90751 == 151 * 601 and (90751 - 1) % 11**2 == 0
    grand = 0.0
    for j in range(4, 30):
        q, a, b = PS[j], AS[j] / 100, BS[j] / 100
        weight = 0.0
        kept = []
        for f, h in cofactors(j, args.limit):
            t, e = q, 1
            while (e == 1 or t <= 10**8) and f * t <= 10**16:
                n = f * t + 1
                if not screened(n) and not is_prime(n):
                    w = h * (a / q if e == 1 else a * b / t)
                    weight += w
                    kept.append((w, n))
                t *= q
                e += 1
        grand += weight
        kept.sort(reverse=True)
        sample = ", ".join(str(n) for _, n in kept[:3])
        print(f"q={q:3d} compuestos conservados {len(kept):3d} peso lineal {weight:.3e}  mayores: {sample}")
    print(f"peso lineal total hasta 113 con cofactores <= {args.limit}: {grand:.4e}")
    print("margen certificado hasta 113 en cut/README.md: 3.9161e-04")


if __name__ == "__main__":
    main()
