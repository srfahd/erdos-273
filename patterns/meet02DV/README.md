# The thirds of 198 and 396 in opposite quarters of the half of 28 at 88 and 112

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression of 30 and 210 in the progression of 42 modulo 6. In [the normalization at 88 and 112](../fourOddDV/README.md#proof) let the quarter of 88 be 0 and the eighth of 112 be 2.

**The residues of 198 and 396 agree modulo 18 and differ modulo 11.**

## Proof

Use [the placement of 462](../tripleDV/README.md), the locations of [280](../half280Q/README.md) and [336](../all296DV/README.md), and [the parity of 400](../parity400Q/README.md). In the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh` suppose the thirds $y,e$ of 198 and 396 differ. The [count of 108 cases](../meet198DV/README.md#proof) is unchanged because the permutation of the ternary digits acts independently of the eighth $i$ of 112.

Apply the same inequality as for [the common quarter](../meet198DV/README.md). The transformed address for 112 is now 4 modulo 16. In particular with $x=2t$ on the large parity count its individual condition at 7 on the eighth $t\equiv2\bmod8$ in both progressions. Recompute all [296 additional deductions](../all296DV/README.md#summing-at-a-consistent-address), prices, high and pure terms and credits on these positions.

All margins are positive. Thus $y=e$, which gives equality modulo 18 since 198 and 396 are in the same progression modulo 6. If they also agreed modulo 11 the class at 396 would be contained in that at 198, contradicting [the private point at 396](../place396DV/README.md#conditional-theorem).

## Verification

The [verifier](check.py) uses [five integer lists](weights.gz). Use a list for each half of 396 for B and C together and another for each half for D and F together, except for one separate list at `0DL21000`. Across 15,313 regional tests the minimum normalized floor is 2,385,805,406 in units of $10^{-15}$ at `0DL21200` in [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [432 raw placements and 1,852,092 address deductions](audit.txt) with multiplicity. The [price review](review.py) checks [128,733 union prices and 3,102 clipped prices](review.txt) by direct integration. From this directory use [the same external files and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
