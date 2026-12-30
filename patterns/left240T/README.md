# Excluding the quarter of 40 for 240 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 180](../left180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**Suppose 270 lies in $R_0$. Then 240 cannot lie in $R_0$ on the quarter of 40.**

## Proof

Suppose 240 lies in quarter 1 of region 0. Put it on eighth 1 there, exchanging the two children of that quarter if necessary. Transport all finer addresses with them. Require transformed residue zero modulo 6 and 2 modulo 16 at 240.

Use [the comparison locating 112](../low112T/README.md#proof) with the following changes. Prescribe transformed residue 0 modulo 4 at both [112](../low112T/README.md) and [280](../low280T/README.md). Exclude transformed residues 6 and 4 modulo 12 at 180 by the [first](../left180T/README.md) and [second](../leftOpp180T/README.md) half restrictions. Keep 270 on ninth zero of region 0 and 126 on third zero of region 1.

Let $r$ be the quarter of 88. Interchanging quarters 0 and 2 preserves all these choices, so take $r=0,1,3$. Prescribe transformed residue $2r$ modulo 8 at 88 and add one to $11c$ on that quarter. For $r=3$ we can still exchange quarters 0 and 2 and permute the children of quarter 0, so put 112 on eighth 0 and use transformed residue 0 modulo 16. In that case also count 112 at 7 there except where four other compulsory singletons at 7 are already counted, as [before](../moreLeftT/README.md#physical-changes).

On quarter 1 of region 0 use the failing choices of the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150, keeping the type 5 position at 240 on its eighth. Add 200 to the compulsory length $1000a$ at 5 on eighth 1 in region 0. Thus the lengths there are 1248 on the ninth of 270 and 1048 elsewhere. Both admit a [zero measure](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) and the singleton excess credit, even when some of the rows have the same digit. On the other eighth of quarter 1 use the previous lengths 1048 and 848. Use the same smaller pure coefficient at 848 and 888. Keep the same joint marks and extrema over the ninths of 378. These tests give three positive margins, excluding the proposed quarter.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 313 regional tests including 76 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `3` and is 17314191014 in [fast](fast.txt) and 17314191015 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 94,416 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
