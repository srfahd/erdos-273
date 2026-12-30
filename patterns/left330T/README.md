# Locating 330 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 250](../left250T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively.

**If 270 lies in $R_0$, the class at 330 occurs in $R_1$ and has a private point.**

## Proof

Use [the odd residue at 250](../left250T/README.md). Suppose 330 is absent or outside $R_1$, using a nominal even address if absent. In transformed coordinates this excludes residue 4 modulo 6 at 330. At 250 and 280 require even transformed parity. At 270 require residue zero modulo 6.

Keep [the same physical comparison and normalizations](../left250T/README.md#proof) with the nine choices of the quarter $r=0,1,3$ of 88 and the region and half $vh=00,10,11$ of 420. The suffix `330` records the excluded class. Leave the quarter of 280 free even in `3-00`, using no mark at 280. Place 270 on ninth zero of region 0. Add 8 to $1000a$ on every physical fibre of both regions for 250.

On quarter 1 and ninth zero of region 0, the five rows of 10, 30, 40, 60 and 270 together with the lifts at 100 and 250 now have total length $1048/1000$. Use [the elementary correction](../left250T/README.md#a-sufficient-correction) with 48 in place of 40. Adding just that correction to the base gives strictly positive floors in all nine cases.

For privacy apply [the deletion argument](../right270T/README.md#proof) at 330. Removing a redundant class of type 55 can only enlarge the grid to be covered in region 1. Its witnesses still occupy all four quarters. Region 0 is unchanged. The resulting absence is impossible by the nine comparisons.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,095 regional tests including 261 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `1-00-330` and is 2914520758 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 283,248 projected residues, physical and rank profiles, mixed averages and grouped prices, and verifies that the elementary correction alone suffices at every comparison.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
