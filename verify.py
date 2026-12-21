import sys
from collections import Counter
from hashlib import sha256
from math import isqrt, lcm
from pathlib import Path
from subprocess import check_output


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def check(x):
    nodes = Counter()

    def descend(y, d):
        nodes[d] += 1
        if not y:
            return 0
        if any(m == 1 for a, m in y):
            return 1
        m0 = min(m for a, m in y)
        p = next(p for p in range(2, m0 + 1) if m0 % p == 0)
        reduced = [[] for i in range(p)]
        for a, m in y:
            if m % p == 0:
                reduced[a % p].append((a // p, m // p))
            else:
                i = pow(p, -1, m)
                for j in range(p):
                    reduced[j].append((((a - j) * i) % m, m))
        return all(descend(z, d + 1) for z in reduced)

    if not descend(x, 0):
        raise ValueError("Cobertura incompleta")
    print(
        f"Clases {len(x)}, periodo {lcm(*(m for a, m in x))}, nodos {sum(nodes.values())}"
    )


SOURCE = "https://raw.githubusercontent.com/haosenwang1018/erdos-273-shifted-prime-covering/4f00780b9d5ee207602babbca60934fb30788cb3/data/"
WANG = {
    "copy1_30mods.txt": "0ec79bba391d1168b6ebf58ca4575ca701ae02254c805766ee96564080db2d27",
    "k_minus_2_SOLVED.txt": "6d050eeb666821f7300e229e25cd1c65caa8457648e99a95b270262f8fe7b36c",
}


def verify(data, half=False):
    x = [tuple(map(int, s.split())) for s in data.splitlines() if s.strip()]
    mods = set()
    for a, m in x:
        p = (2 if half else 1) * m + 1
        if not (0 <= a < m and p >= 5 and prime(p) and m not in mods):
            raise ValueError(f"Clase inadmisible o repetida {a} mod {m}")
        mods.add(m)
    check(x)
    return mods


if __name__ == "__main__":
    if sys.argv[1:] == ["--wang"]:
        sets = []
        for name, digest in WANG.items():
            data = check_output(["curl", "-fsSL", SOURCE + name])
            if sha256(data).hexdigest() != digest:
                raise ValueError(name)
            sets.append(verify(data, True))
        common = sorted(sets[0] & sets[1])
        print(f"Módulos compartidos ({len(common)})", common)
        if common:
            print("La pareja no sirve como solución del problema 273.")
    elif len(sys.argv) == 2:
        verify(Path(sys.argv[1]).read_bytes())
    else:
        sys.exit("python3 verify.py [--wang | archivo]")
