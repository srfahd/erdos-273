# Locating 280 on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Let 70 and 210 agree with 60 modulo 5. Suppose 112, 240, 250 and 270 have odd residues, 270 has a private point, and 198, 330, 378 and 396 lie in $R_1$.

**The class at 280 lies on the half $H$ of 28 and has a private point.**

## Proof

Use [the placement of 462](../tripleDV/README.md). By [the parity of 280](../small280V/README.md) it is present with odd residue and has a private point. Suppose it lies on the opposite half $K$ of 60.

Take [the same 688 positions](../tripleDV/README.md#the-688-positions) `qdLiyueh`. Here $q$ is the quarter of 88, $i$ the eighth of 112 and $d$ the case at 270. In $R_1$ take third $y$ for 198, ninth $u$ for 378 and third $e$ and half $h$ for 396. Retain the [same individual counts and prices](../tripleDV/README.md#counts-and-prices) with three changes.

* At 462 require transformed residue 4 modulo 6.
* At 280 require transformed residue 2 modulo 4. Retain its full mixed charge and give it no physical mark.
* In $R_1$ use [the rectangle at 462](../markRightFV/README.md#the-rectangle-of-462) in the high and pure terms. The counts before mixed marks are at most five at both 7 and 11. Thus [the five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) applies as before. Keep the two grouped increments at 7 for the mixed intersection saving with 330.

Use both [unions with the variable discount](../end0BCDV/README.md#where-the-excess-discount-goes) under the original conditions. The comparison in $R_0$ is unchanged. No further restriction is imposed at 336, 352 or 400.

All the margins are positive. This excludes $K$.

## Verification

The [verifier](check.py) uses [eighteen lists](weights.gz) on 71,612 regional tests per mode. Select the list by the prefix and $h$, using the B lists for C and D lists for F. When $q=3$, $h=1$ and $y\ne e$, replace the final list index by `H`. Recompute the prices and physical counts in every position. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floors at `3DL01010` are 949376809 in [fast mode](fast.txt) and 949376810 in [signed mode](signed.txt).

The [audit](audit.py) checks [2,592 raw positions, 21,652,736 projected addresses and 1,010,448 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks [351,043 union prices and 17,061 clipped prices](review.txt) by direct integration.

Reproduce [the placement of 462](../tripleDV/README.md#verification) first. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After locating 378, the [combined check](replay.py) covers [1,508 comparisons and 149,557 regional tests](check.txt) per arithmetic mode. First test 462 and then 396 under the assumption that 396 is absent or outside the progression of 42. For the remaining case check the same 688 positions first for 462 and then for 280. With `--full` the script regenerates all sixteen transcripts. Run from this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
