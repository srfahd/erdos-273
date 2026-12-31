# The half of 28 in the progression of 42 is impossible for 180 when both pairs agree modulo 18

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Write $H$ for the half of 28. Suppose 198 and 396 agree modulo 18 and 126 and 378 also agree modulo 18. Their common thirds in $R_1$ may differ.

**If 180 lies in the progression of 42 it cannot lie on the half of 28.**

## Proof

Use [the placement of 462](../tripleDV/README.md), the locations of [280](../half280Q/README.md) and [336](../three336Q/README.md#combined-replay), [the parity of 400](../parity400Q/README.md) and [the exclusion of quarter 1 at 88](../freeQ1DV/README.md). In the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh` the remaining pairs of quarter of 88 and eighth of 112 are `00`, `02` and `30`.

We have $y=e$ and $3\mid u$. In B take $y=0,1$ and $u=0,3$. In C take all three thirds $y$ and $u=0$. In D and F take $y=0,1$ and $u=0$. The two choices of half $h$ at 396 give $2(4+3+2+2)=22$ cases for each of the three pairs, hence 66 in total.

Suppose 180 is in $R_1$ on $H$. Use the [comparison with all 296 deductions](../all296DV/README.md). At 280 use transformed address 0 modulo 4. At 336 and 180 use 4 modulo 12. At 400 use even transformed parity. These are restrictions on cumulative prices only. No individual mark is added for any of the four classes. Keep the rectangle at 462, the grouped pair 70 and 210 and the mark of 330. Neither ternary union applies. Retain the credits and clipped prices in $R_0$.

All margins are positive. This excludes the specified location even without any condition on the third or the digit modulo 5 of 180.

## Verification

The [verifier](check.py) uses [twelve lists](weights.gz), one for each of the three pairs, each group B/C or D/F and each half of 396. Recompute the prices and physical counts at every position. Normalize the base, credit and individual deductions separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 9,009 regional tests per mode.

The minimum normalized floor is 8210868829 at `0DL01011` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [216 raw placements, projected addresses, physical counts and deductions](audit.txt) independently. The [price review](review.py) checks [9,823 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
