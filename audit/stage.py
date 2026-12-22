"""Recalcula con fracciones exactas las primeras etapas de SMOOTH.md §2.

Implementación independiente de la tarifa de una etapa partida:

    P_q (a/q)(1 + b/(q-1)) - eliminados - créditos sobre T <= 4·10^11,

con la ley exacta de T, sin redondeos. Se compara con checks/split.txt y,
si hay compilador, con las capas W_j que imprime split/smooth.cpp. El
programa del repositorio redondea las probabilidades hacia abajo, así que su
tarifa debe quedar por encima de la exacta y sus capas por debajo, con una
diferencia acotada por el número de estados.

Con --true se eliminan los compuestos auténticos (Miller–Rabin determinista)
en lugar de usar la criba unilateral del repositorio; la tarifa solo puede
bajar.
"""

import argparse
import os
import subprocess
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory

from audit.numbers import is_prime

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
A = (100, 100, 100, 100, 157, 162, 170, 174, 191, 193, 194, 212, 214, 234, 244, 268)
B = (100, 100, 100, 100, 158, 164, 157, 152, 166, 193, 194, 228, 246, 257, 260, 265)
N = 4 * 10**11
POWER = 10**8
CUT = 10**16
SMALL = PRIMES + (59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127)


def screened(n):
    """La criba unilateral del repositorio: divisor hasta 127 o Fermat en base 2."""
    return any(n % p == 0 and n != p for p in SMALL) or pow(2, n - 1, n) != 1


def states(index):
    """Pares n -> (Pr(T = n), Pr(n | T)) para n par con primos anteriores."""
    out = {1: (F(1), F(1))}
    for i in range(index):
        p, a, b = PRIMES[i], F(A[i], 100), F(B[i], 100)
        nxt = {}
        for n, (w, h) in out.items():
            if i:
                nxt[n] = (w * (1 - a / p), h)
            m, e = n * p, 1
            while m <= N:
                tail = a / p if e == 1 else a * b / p**e
                point = tail * ((1 - b / p) if e == 1 else (1 - F(1, p)))
                nxt[m] = (w * point, h * tail)
                m *= p
                e += 1
        out = nxt
    return out


def stage(index, composite):
    q, a, b = PRIMES[index], F(A[index], 100), F(B[index], 100)
    table = states(index)
    linear = F(1)
    for i in range(index):
        p, x, y = PRIMES[i], F(A[i], 100), F(B[i], 100)
        linear *= (p != 2) + x * (1 + y / (p - 1)) / p
    fee = linear * a / q * (1 + b / (q - 1))
    first = {}
    later = {}
    for n, (w, h) in table.items():
        x = F(1, q)
        if n * q <= CUT and composite(n * q + 1):
            x = F(0)
        y = F(1, q - 1)
        t = q * q
        while t <= POWER and n * t <= CUT:
            if composite(n * t + 1):
                y -= F(q, t)
            t *= q
        fee -= h * (a * (F(1, q) - x) + a * b / q * (F(1, q - 1) - y))
        first[n], later[n] = x, y
    # Sum over even divisors, one prime direction at a time.
    order = sorted(table)
    for p in PRIMES[:index]:
        for n in order:
            if n * p > N:
                break
            first[n * p] += first[n]
            later[n * p] += later[n]
    shell = {}
    for n, (w, h) in table.items():
        x, y = a * first[n], b * later[n]
        fee -= w * (min(x, a - 1) + a / q * min(y, b - 1))
        pay = w * (max(F(0), x - (a - 1)) + a / q * max(F(0), y - (b - 1)))
        g = gcd(n, 5040)
        shell[g] = shell.get(g, 0) + pay
    return q, fee, shell, len(table)


def recorded():
    out = {}
    for line in Path("checks/split.txt").read_text().splitlines():
        parts = line.split()
        if len(parts) == 5 and parts[0].isdigit():
            out[int(parts[0])] = (int(parts[1]), int(parts[2]), parts[3])
    return out


def binary_shells(count):
    """Capas acumuladas que imprime split/smooth.cpp en sus primeras etapas."""
    cxx = os.environ.get("CXX", "c++")
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "smooth"
        try:
            subprocess.run(
                [cxx, "-O3", "-std=c++17", "-ftrapv", "split/smooth.cpp", "-o", str(exe)],
                check=True,
                capture_output=True,
            )
        except (OSError, subprocess.CalledProcessError):
            return None
        proc = subprocess.Popen([str(exe)], stdout=subprocess.PIPE, text=True)
        out = []
        try:
            for _ in range(count):
                head = proc.stdout.readline().split()
                rows = {}
                while (line := proc.stdout.readline().strip()) != "END":
                    k, m = map(int, line.split())
                    rows[k] = m
                out.append((int(head[0]), int(head[3]), int(head[4]), rows))
        finally:
            proc.kill()
            proc.wait()
        return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stages", type=int, default=4)
    parser.add_argument("--true", action="store_true")
    args = parser.parse_args()
    book = recorded()
    theirs = None if args.true else binary_shells(args.stages)
    total = {}
    for k in range(args.stages):
        q, fee, shell, size = stage(4 + k, (lambda n: not is_prime(n)) if args.true else screened)
        a, b, text = book[q]
        assert (a, b) == (A[4 + k], B[4 + k])
        gap = F(text) - fee
        slack = F(size * 400, 10**18) + F(1, 10**12)
        print(f"{q}: estados {size} tarifa exacta {float(fee):.15f} registrada {text} diferencia {float(gap):.2e}")
        if args.true:
            if gap < -F(1, 10**12):
                raise SystemExit("La tarifa con primalidad exacta supera la registrada")
            continue
        if not -F(1, 10**12) <= gap <= slack:
            raise SystemExit("La tarifa registrada no coincide con la exacta")
        for g, v in shell.items():
            total[g] = total.get(g, 0) + v
        if theirs is not None:
            p, sub, cost, rows = theirs[k]
            assert p == q and set(rows) == set(total)
            worst = max(total[g] - F(rows[g], 10**18) for g in rows)
            least = min(total[g] - F(rows[g], 10**18) for g in rows)
            if least < 0 or worst > slack:
                raise SystemExit("Las capas del programa no coinciden con las exactas")
            print(f"    capas {len(rows)}: el programa queda entre 0 y {float(worst):.2e} por debajo")
    if theirs is None and not args.true:
        print("sin compilador: no se compararon las capas")
    print("PASS")


if __name__ == "__main__":
    main()
