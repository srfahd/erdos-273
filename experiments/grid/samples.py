from small import *
import numpy as np
from scipy.stats import qmc

B = 1058400
idx = np.arange(B)
survive = np.ones(B, bool)
for m, r in list(zip(CORE, a)) + base:
    survive[idx % m == r] = False
# Set the high digit of each exceptional class to zero
for (m, r), (p, b) in zip(anchors, [(2, 16), (3, 9), (5, 5), (7, 7)]):
    assert m // gcd(m, Q) == p
    survive[(idx % gcd(m, Q) == r) & ((idx // b) % p == 0)] = False
for p, r, b in [
    (2, 2, 32),
    (2, 4, 32),
    (2, 8, 32),
    (3, 3, 27),
    (5, 1, 25),
    (7, 1, 49),
    (2, 16, 32),
    (3, 9, 27),
    (5, 5, 25),
    (7, 7, 49),
]:
    stride = next(i for i in range(0, B, B // b) if i % b == r)
    table = (idx[(idx // r) % p == 0][None, :] + stride * np.arange(p)[:, None]) % B
    assert np.unique(table).size == B
    survive[table] = np.sort(survive[table], axis=0)[::-1]
d = np.ones(B, int)
for p, b in [(2, 16), (3, 9), (5, 25), (7, 49)]:
    d *= np.gcd(idx // gcd(p, 6), b)
labels = np.bincount(d)
cnt = np.bincount(d * 6 + idx % 6, weights=survive).reshape(-1, 6)
with open("prices6", "w") as f:
    for e in np.flatnonzero(labels):
        print(
            0,
            e,
            *((cnt[e] / labels[e]) * np.array([1.0, 0.0, 1.0, 0.8536, 1.0, 0.8536])),
            file=f,
        )
for k in range(2):
    sob = qmc.Sobol(180, scramble=True, seed=5555 + k)
    x = sob.random_base2(16)
    (x.T * 2**31).astype(np.uint32).tofile("arr" + str(k))
