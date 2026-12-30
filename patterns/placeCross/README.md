# Locating 270 and four classes in the other region with one quarter from each half

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101` or `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the first witness set $A$ consists of one quarter from each half and the second witness set $B$ contains all four quarters.

**The class at 250 occurs and is odd. The class at 270 occurs in $R_0$. The classes at 198, 330, 378 and 396 occur in $R_1$.**

## Proof

Interchange quarters 0 and 2, including all finer addresses, if necessary. This fixes the quarter of 40 and all compulsory halves, taking $A$ to `01` or `03` and preserving $B$. Each of the two orientations and two representatives requires eight comparisons.

Use [the placement of 126](../force126T/README.md) and [the agreement of 70 and 210 at 5](../allLeft/README.md), since $A$ misses a quarter. Keep region 1 intact. In region 0 use [the local choices](../liftR1/README.md#two-tests-on-the-same-grid) off $A$ to omit 150 there. Follow [the four steps for support 13](../place13/README.md#proof) with the following changes.

* In the physical lengths, replace the contribution $40[z=0][q\text{ odd}]$ of 150 to $1000a$ by $40[z=0][q\bmod4\in A]$. This is done before any sorting. Keep the contribution of 100 on odd eighths.
* For [mixed prices](../sixQuarters/README.md#three-quarters-in-a-mixed-test) the retained part of 150 has width $1/4$ on the whole binary axis, so use depth two in a test of region 0 as a whole. Each half in this region contains one retained quarter of width $1/8$, so use depth three in either half test. A quarter or eighth test is filled or missed, according to its quarter. For a filled test depth two suffices after clipping. In a missed test move the label to the end of the price order and charge zero. The full support of 210 in region 1 is unchanged.

Test absence or even parity of 250 and 270 separately. Retaining those two odd parities, test 330 and 378 separately outside region 1, including absence. Keeping 330 in region 1, test 198 and 396 separately outside it, again including absence. Finally, with 250 odd and 330 in region 1, test 270 in the same third as 126 and then elsewhere in region 1. In these two comparisons 126 and 270 are placed on the same grid before compression. The thirty-two positive margins give all the assertions.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) with a shared table of price orders. Of 4,447 regional tests, 1,343 use grouped prices. All mixed credit floors are zero. The minimum floor in units of $10^{-15}$ occurs at `111-01-ninth-0` and is 2771071685 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.txt) checks the quarter symmetry, all nine positions of 270, 1,007,104 projected residues, 1,292 rank profiles and 267 physical profiles. Direct prefix integration checks 1,551 grouped prices, one request at each observed binary depth. Use [the same inputs and evaluators](../place02/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
