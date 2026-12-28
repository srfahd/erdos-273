# Locating 448 in one orientation of 313T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the preceding partition](../extend355/README.md#proof-of-the-comparison). **The case `313T-1010Y-ESL` is impossible.** Thus in `313T-1010Y` the class at 448 must be on the small parity and have a private point. Indeed, the preceding partition requires `ES` at 112 and 352. A missing 448 could receive a nominal large placement, and we could delete a redundant 448 before the comparison.

## Addresses

Use the [normalization of 112](../t355/aligned/README.md#address-of-112) and write $x=2q$ on the large parity. Work modulo 8 in $q$. The class at 112 has $q=0$, the class at 40 has $q\equiv1\bmod4$, and 28 and 60 have even $q$ while 100 has odd $q$. The large regions 0 and 1 retain 81 and 78 rows respectively.

* `X` places 240 outside region 0, including absence. Otherwise let $r$ be its octant in region 0. Since $240=16\cdot3\cdot5$, this specifies all of its binary address. The possible normalized values are $0,1,2,3,4$.
* For $r=3$ also split by 180. The suffix `3S` allows either small region, including absence. The suffix `3zht` prescribes the large region $z$ of 180, the half $h$ of $q$ and the third $t$ in the ternary direction. Indeed $180=4\cdot9\cdot5$.
* In region 0 index the nine ternary ninths by $y=0,\ldots,8$ with $y=0$ at 270. In region 1 take $y\equiv0\bmod3$ at 126. Use $t=0$ for the third containing this mark and $t=1$ for either other third. These two alternatives give all histograms before arbitrary row deletions, since exchanging the two unmarked thirds preserves every length used below.

For $r=5,6,7$ flip the bit of value 8 in the binary coordinate of $x$ on the class $x\equiv2r\bmod8$ only. This swaps $r$ and $r-4$, preserving every congruence partition since it fixes the low three bits and applies the same bit flip within the chosen class. It fixes the entire small parity, the octant of 112 and all other prescribed addresses. In particular it preserves the quarter of 40 even when it swaps octants of that quarter. The odd coordinates are unchanged. As in the normalization of 112, this gives a single permutation on a common period by the Chinese remainder theorem.

## Changes to the comparison

Apply [the physical lengths](../digit210/README.md#the-physical-lengths) with [the extra length of 112](../t355/aligned/README.md#additional-compulsory-length). In region $z$ the sum of singleton lengths at 5 in thousandths becomes

```math
A=208+240[z=0]+200[q\equiv1\bmod4]+200[z=0,\ q\text{ even}]+40[q\text{ odd}]+D,
```

where

```math
D=200[z=0,\ y=0]+200[z=0,\ q=r]+200[z=z_{180},\ q\equiv h\bmod2,\ y\equiv t\bmod3].
```

Omit the term of 240 for `X`. Use the term of 180 only in `3zht`. Each added term counts the individual length $1/5$ of an actual class, allowing repeated digits. The lengths $b,c$ at 7 and 11 still satisfy

```math
7b=[q\text{ even}]+[q=0]+z(1+[y\equiv0\bmod3]),\qquad 11c=1+z .
```

Use the [ordinary singleton discount and excess correction](../rows180/README.md#the-physical-lengths). For cap $d/1000$ put $`H=(\min(A,800)-d)_+/(1000-d)`$. Add the integral of $`(A-1000)_+/(1000-d)`$ to demand, conservatively retaining the $n$ smallest row means when $n$ of 81 rows remain. Multiply their mean by the absolute measure of the test. This uses the physical cells before any compression.

For the mixed comparison [sort the discounts increasingly](../loss0100/README.md#sorting-the-discount) on the eligible octants in each row. Count entries from 1. Entry 1 goes to binary ranks at least 4, entry 2 to rank 3, the mean of entries 3 and 4 to rank 2 and the mean of entries 5 through 8 to rank 1. Only ranks at least the binary test depth occur. The active compressed list is constant through each strip being averaged. On each strip retain the $n$ smallest row discounts, taking the minimum on the inner 27 rows and the mean of the other $n-27$ on ternary rank 1. This bounds the discount from below after [arbitrary row deletions](../more210/README.md#changes-when-a-large-region-loses-rows). For unlisted groups prime to 5 use the least discount in the test. Keep the [double event](../join210/README.md) unchanged.

For the [high and pure prices](../full331/README.md#an-additional-discount-off-the-common-digit) form the physical coefficients with the new $A$ before sorting. The bound on mass off the common digit uses the same excluded digits as before. No new distinctness is assumed. The low price of each of 112, 180 and 240 is charged once. Sum compatible tests before maximizing over residues modulo $\gcd(m,24)$ for each label $m$. In particular the 240 price sees its quarter $r\bmod4$, and the 180 price sees its half. The finer data enter the physical lengths. The small-region comparisons are unchanged.

## Verification

The [verifier](confirm.py) checks the binary permutation and the 216 choices of the octant or exterior location of 240 and the region, half and third of 180. Its independent expansion checks the discounts, excess, high and pure bands using all 81 physical rows before deletions. The [exact replay](replay.txt) covers 14 certificates, 1,596 tests, 595 double events and 644 sets of widths. The smallest margin divided by test weight, multiplied by $10^{15}$ and rounded down is **51,716,499** in `3011`. This is the case with 240 in octant 3 and 180 in the odd half of region 0 in a different third from 270.

Use the [external inputs](../choice389/README.md#replay) and run from this directory. The [optional accelerators](../digit210/README.md#exact-checks) are selected by adding `--fast --paired`.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~
