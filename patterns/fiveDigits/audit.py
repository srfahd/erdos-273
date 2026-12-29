"""Finite deductions from the two sets of witnessing quarters."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


Q = set(range(4))
H = [{q for q in Q if q%2 == i} for i in range(2)]
sets = [{q for q in Q if i >> q & 1} for i in range(16)]
pairs = [(a,d) for a,d in product(sets, repeat=2)
         if min(len(a),len(d)) >= 2 and len(a)+len(d) >= 5]


def support(m, q):
    # Choose odd representatives 1+2q, carrying all four quarters along.
    return {i for i in Q if (2*i - 2*q) % (m & -m) == 0}


def check():
    orientations = first = second = third = fourth = 0
    for A, D in pairs:
        assert A & D and len(Q-A)+len(Q-D) <= 3
        for s,h,p in product(range(2),repeat=3):
            orientations += 1
            L = {m: support(m,j) for m,j in ((10,0),(30,0),(40,s),(60,h),
                                               (100,p),(150,0))}
            R = {m: support(m,j) for m,j in ((10,0),(28,0),(40,s),(42,0),
                                               (70,0),(210,0))}
            assert L[40] == {s} and R[28] == H[0]
            tests = [(150,60,H[h]),(100,30,H[p]),(100,150,H[p])]
            if p == h:
                tests.append((100,60,H[p]))
            if not D & R[28]:
                first += 1
                assert D == H[1] and len(A) >= 3 and A & L[100]
                assert all(A & L[x] & L[y] for x,y,_ in tests)
                if s == 1:
                    assert s in D
            for x,y,half in tests:
                assert L[x] & L[y] == half
                if A & L[x] & L[y]:
                    continue
                second += 1
                assert A == Q-half and len(D) >= 3
                if s not in half:
                    assert all(A & L[40] & L[m] for m in (10,30,150))
                    if s == p:
                        assert A & L[40] & L[100]
            if len(D) < 3:
                continue
            assert D & R[28]
            for f,g in product(range(4),range(2)):
                B,C = support(280,f), support(420,g)
                assert B == {f} and C == H[g] and C & D
                if not D & R[40]:
                    third += 1
                    assert D == Q-{s}
                    if f != s:
                        assert B <= D
                if not D & B:
                    fourth += 1
                    assert D == Q-B
                    if f != s:
                        assert R[40] <= D
                    if not C & B:
                        assert C <= D
    print("quarter sets", len(pairs), "with orientations", orientations)
    print("miss half of 28", first, "first-test half obstructions", second)
    print("miss quarter of 40", third, "miss quarter of 280", fourth)
    assert min(first,second,third,fourth)>0


if __name__ == "__main__":
    check()
    print("PASS")
