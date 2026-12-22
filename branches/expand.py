from .transfers import Counter, gcd, isqrt, possible


def expanded(stages, H, T=3000, last=37, K=500):
    lines = iter(stages.splitlines())
    ps = [(p, 100, 100) for p in (2, 3, 5, 7)]
    index = 0
    units = []
    denom = Counter(gcd(x // 2, 8) * gcd(x // 3, 3) * gcd(x, 35) for x in range(5040))
    labels = {}
    singles = {}
    for line in lines:
        q, a, b, _, _ = map(int, line.split())
        for _ in range(int(next(lines).split()[1])):
            d, key, n, *pairs = map(int, next(lines).split())
            if n > 1:
                if d == 6:
                    labels[q, key] = index
                index += 1
            else:
                g = pairs[0]
                singles.setdefault((d, g), len(singles))
                if d == 6:
                    labels[q, key] = -(1 + singles[d, g])
        for line in lines:
            if line == "END":
                break
        if q > last:
            continue
        assert q <= 37 and T <= 10000
        for t in range(1, T + 1):
            n = 2 * t
            w = 10**18
            for p, x, y in ps:
                z = 0
                while n % p == 0:
                    n //= p
                    w = w * (x if z == 0 else y if z == 1 else 100) // (100 * p)
                    z += 1
                w = w * (100 * p - (x if z == 0 else y if z == 1 else 100)) // (100 * p)
            if n != 1:
                continue
            ds = sorted(
                {d for j in range(1, isqrt(t) + 1) if t % j == 0 for d in (j, t // j)}
            )
            B = [j for j in ds if possible(6 * j * q + 1)]
            A = sum(j % 3 != 0 and possible(2 * j * q + 1) for j in ds)
            due = min(len(B) * a, (len(B) + A) * a - (a - 100) * q)
            if due <= 0:
                continue
            g = gcd(t, 840)
            unit = H * (2 * w) // (denom[g] * 10**18 * 100 * q)
            terms = []
            for j in B:
                pay = min(due, a)
                due -= pay
                if j <= K:
                    terms.append((j, unit * pay, unit * (a - pay)))
            if any(x[1] for x in terms):
                units.append((q, g, terms))
        ps.append((q, a, b))
    virtual = {}
    out = []
    base = index + len(singles)
    for q, g, terms in units:
        row = []
        for j, paid, spare in terms:
            l = labels.get((q, j if j <= 50 else -g))
            assert not paid or l is not None
            if j <= 50 and l is not None and l >= 0:
                id = l
                old = -1
            else:
                id = virtual.setdefault((q, j), base + len(virtual))
                old = -1 if not paid else index - 1 - l
                if paid:
                    assert l < 0 and index <= old < base
            row.extend((id, old, paid, spare))
        out.append(" ".join(map(str, (g, len(terms), *row))))
    return f"{base} {base + len(virtual)} {len(out)}\n" + "\n".join(out) + "\n"
