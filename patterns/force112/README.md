# Locating 112 in four orientations

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Use geometry `333T` or `555T` and orientation `1010Y` or `1110Y` in the [fourteen-case partition](../more70/README.md#comparison). Thus 40 and 100 lie in the half modulo 4 opposite 28, 270 is in the progression $R_0$ of 30 modulo 6, and 198 is in the progression $R_1$ of 42 modulo 6. Either half of 60 is allowed.

**The class of 112 has a private point, agrees with 28 modulo 4 and differs from 28 modulo 7.** If 336 is absent or does not agree with 28 modulo 4, then 112 has a private point in each of $R_0,R_1$.

## Comparison

Use the [full prices and additional discount](../full331/README.md#an-additional-discount-off-the-common-digit) from the digits of 40 and 60, and all the same location restrictions for the indicated geometry. In particular 420 remains unrestricted and 70 retains its entire price in both large regions. The additional discount uses no restriction at 112.

Normalize the large parity to even in transformed coordinates, and 28 to residue 0 modulo 4. In each of the four orientations divide the possible transformed residues $r$ of 112 as follows.

| Code | Condition | Residues modulo 112 |
|---|---|---:|
| `S` | Odd | 56 |
| `H1` | 2 modulo 4 | 28 |
| `H0` | 0 modulo 4 | 28 |

We exclude the first two alternatives. Absence can be charged nominally to `S`, since the price of an unused label is nonnegative.

The [verifier](check.py) computes every mixed price with 112 in its stored position in the order. Provisionally set its final charge to zero, leaving the other prices unchanged. Let $m$ be the resulting normalized margin rounded down in units of $10^{-15}$. Let $W$ denote the total test weight, $S=10^{16}$ the integer price scale and $L_i$ the weighted integer price of 112 summed over tests at location $i=(z,l,u)$.

For each allowed $r$ enumerate its three lifts $x$ modulo $\operatorname{lcm}(112,24)=336$. At depth $1\le l\le3$ the lift gives the location

```math
 (z,l,u)=\left(3(x\bmod2)+(x\bmod3),\,l,\,\lfloor x/2\rfloor\bmod 2^{l-1}\right).
```

Write $P_r$ for the set of these locations. This is equivalent to using the single residue $r\bmod\gcd(112,24)$ throughout the tests. With $C=\max_r\sum_{i\in P_r}L_i$ over the specified alternative, a lower bound on the margin after restoring 112 is

```math
 m-\left\lceil\frac{10^{15} C}{SW}\right\rceil .
```

All eight bounds are positive. Thus 112 is present and must have the same residue modulo 4 as 28. Removing a redundant class at 112 preserves the four defining orientations and gives the excluded absence case, proving the private-point assertion. Agreement with 28 modulo 7 would make the class of 112 a subset of the class of 28, which is impossible.

## Exchanging 112 and 336

Work in the original coordinates. The only possible private points of 112 lie in $R_0,R_1$ since 6 covers the third odd progression. Suppose all are in one progression and 336 is absent or disagrees with 28 modulo 4. In the latter case the old 336 and 112 are disjoint. Place 336 over the old 112 in the progression containing its private points. This is allowed since $\operatorname{lcm}(112,6)=336$ and 337 is prime. If 336 was present put 112 over the former 336, and otherwise omit 112. Every point of the old 112 outside the specified progression remains covered by an unchanged class. The new family covers all integers, preserving the frame, 88, geometry and orientation, yet 112 is absent or disagrees with 28 modulo 4. This proves the final assertion.

In particular, if 112 agrees with 42 modulo 7, all its points in $R_1$ are covered by 42. Hence 336 must occur in the half of 28 and have a private point. Indeed deletion of a redundant 336 would preserve that agreement and the coverage by 42.

## Reproduction and limits

Use the [two external paths](../choice389/README.md#replay) and run in this directory with assertions enabled. The [optional accelerators](../digit210/README.md#exact-checks) are selected with `--fast --paired`.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
~~~

The [replay](replay.txt) covers 660 tests. Its minimum restored lower bound is 510,644,951 in units of $10^{-15}$ in `555T-H1-1010Y`. The comparison leaves `H0` open in each orientation.
