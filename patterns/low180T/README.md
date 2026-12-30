# Opposite restrictions on the half of 180

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the other half](../high180T/README.md#conditional-theorem). In particular we are in `111-023-0123`, geometry `555T`, with 150 in the region $R_0$ of 30 and both 210 and 270 in the region $R_1$ of 42.

**If 180 lies in $R_1$ it must agree with 60 modulo 4. In all cases 180 has a private point.**

## Proof

Suppose 180 lies on the half of 28 in $R_1$, giving transformed residue 4 modulo 12. Use [the same mixed prices and placements](../high180T/README.md#proof) with this change of address. In $R_0$ use the first grid test to omit 150 on quarter 1 throughout. There are no further substitutions. In $R_1$ keep 210 on all four quarters.

Normalize the third of 180 to zero in $R_1$. Take the ninth $i$ of 270 to be zero in case `S` (same third) and one in `D` (different thirds). Indeed a permutation of the three thirds and a translation of the index within each third suffice. Transport the third $k$ of 126 by the same permutation and test all three values. This only reorders rows in the physical bounds. There is no prescribed ternary address inside $R_1$ in the mixed prices.

Use the [previous physical counts](../high180T/README.md#physical-bounds-and-credit), changing the term for 180 in $1000a$ to $200z[q\text{ even}][3\mid j]$ and the count at 7 to
```math
7b=[q\text{ even}]+z(1+[j\equiv k\pmod3]).
```
Here $z$ is the region, $q$ the binary eighth and $j$ the ternary ninth. Include 378 only in the mixed prices. Keep 70 at 7, and in region 1 also 210 at 7 and 330 at 11. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 whenever allowed. Within each case the bands of the discount at 5 are independent of $k$, since only the count at 7 varies. Take maxima for high and pure bounds and a minimum for the intersection credit over $k$ in each test. The same integer weights give strictly positive margins in both cases. This excludes the proposed half.

[180 is necessary, and if redundant it could only lie on the half of 60 in region 0](../private270T/README.md#inserting-180-or-540). The [exclusion in that region](../high180T/README.md) rules this out. Thus 180 has a private point, including if its residue is even. This argument leaves open the even case.

## Verification

The [verifier](check.py) evaluates [one list of integer weights used twice](weights.gz). Each evaluation uses 100 tests including 20 grouped tests. The smaller floor in units of $10^{-15}$ is 74339006550 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks transport of all 81 triples of ternary positions, 62,944 projected residues, the rank profiles and the price computations.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
