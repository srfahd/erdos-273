# A third distinct lift of F with 270 by 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 112](../even112RFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30, the classes at 210 and 270 lie in the progression $R_1$ of 42, and 70, 100, 150 and 210 all have a common digit $F$ modulo 5.

**The class at 250 has digit $F$. Its residue modulo 25 differs from those of both 100 and 150.** Together with [the first witness in quarter 1](../locate270T/quarter.md), this forces three distinct lifts of $F$ modulo 25.

## Four comparisons

By the comparisons at [250](../right250FV/README.md), [88](../evenRightFV/README.md) and [112](../even112RFV/README.md), 250 is odd, 88 is in quarter 3, and 112 occupies an even eighth. Exchange the two even quarters and interchange the two eighths inside the selected even quarter as needed to move 112 to eighth zero. Transport all finer positions simultaneously. This preserves the prescribed quarters and halves. Use [the five placements](../fiveFV/README.md) to require odd residues at 240, 280 and 420 and region 1 at 330 and 378. These five placements restrict only the maximization of charges over addresses.

Suppose 250 has a different digit or repeats a lift. Use the [same two alternatives S and W](../evenRightFV/README.md#fourteen-comparisons) for 250. In S delete the eight thousandths from 250 in the half of 100 in $R_0$. In W delete them in quarter 1 in both regions. Use [the two choices B and C for 270](../right250FV/README.md#ten-comparisons) according to its third. This gives tags `3SB`, `3SC`, `3WB` and `3WC`.

Use [the comparison with 270 in region 1](../right250FV/README.md#lengths-and-charges), with $P=8$ and $q=3$. Take the deleted length $s$ just described and count 112 at 7 on eighth zero in both regions. The count at 7 including all marks is at most six. For the [full-test lift reduction](../even250FV/README.md#counting-residues-modulo-125), take $N=0$ and $L=8$ except in S on the half of 100 in $R_0$, where $L=0$. Keep the singleton credit, pure factors and all other costs, with the following change on tests in quarter 1.

## Quarter 1

On tests contained in quarter 1 of $R_0$ apply [the clipping comparison](../evenLeftFV/README.md#quarter-1) with width $120/1000$ before multiplication by $\gamma_5$. Here the six compulsory labels at 10, 30, 40, 60, 100 and 150 have nominal length $880/1000$ at 5. They cover the entire trace of 250 in both S and W. Charge 250 in the compulsory prefix at its nominal length and subtract the eight thousandths by the singleton credit exactly once. No other singleton credit is used. The common evaluator also places 270 last in the prefix. Its only allowed region is 1, so it receives no charge from this test. The compulsory length already exceeds the cap, and inserting that nominal singleton does not affect the later increments.

Apply [the clipping lemma](../roofFV/README.md#clipping-lemma) without a deleted ninth. The optional exponents at 5 are raised to at least one or at least two with equal weights. Round each component upwards, then round the weighted mean upwards. The column of 70 is enlarged to the whole selected mass. There is no other compulsory column at 7 in this quarter. At 11 the only counted condition is that of 22. In the high comparison the coefficient removed from rank one of 5 has width $80\gamma_5/1000$. Apply [the signed subtraction after the binary upper bound](../more198Z/README.md#retaining-part-of-the-saving-at-rank-one), hence the relative factor $-80/(800-d)$ at rank zero for $d=1000\delta_5$. The [audit](audit.py) checks this formula directly on the 36 clipped tests.

All four comparisons are positive. Thus both alternatives are impossible, proving the new lift assertion.

## Verification

The [verifier](check.py) uses two [integer lists](weights.gz) in four comparisons with 838 tests in total. The smallest normalized floors occur in `3WB` and are 742593831 in [fast mode](fast.txt) and 742593832 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.txt) covers 125,888 projections and 16,992 cells with multiplicity. The [price check](review.py) performs a [separate integration](review.txt) on both the clipped and the ordinary tests.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
