# Locating 336 by joining disjoint thirds in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the location of 462](../left462T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**If 270 lies in $R_0$, the class at 336 lies in $R_1$ and has a private point there.**

## Proof

Assume 270 lies in region 0. Use [the comparison locating 462](../left462T/README.md#proof) with the following changes. Prescribe residue 4 modulo 6 at 462. Suppose 336 is absent or lies outside region 1, so that its transformed address differs from 4 modulo 6. An absent class may receive a nominal outside address.

Keep the five initial tags of that comparison. Thus the first character is the representative quarter $r$ of 88. For $r=3$ we still normalize 112 to eighth zero. In region 0 use ninth zero for 270. Keep the same nominal omission of 150 in quarter 1 and the same choices of digits and replacements on the ninth of 270. In particular `D` replaces 1048 by 888 thousandths on quarter 1, `F` replaces 888 by 848 on quarter 3, and `1O` uses neither replacement. Use the same singleton credits and the same selected mass bounds. All additional physical counts below concern 7 and 11 only.

### Refining the positions

Normalize 126 to third zero of region 1. Any single additional third used there can be taken as $d=0$ or $1$ by exchanging the two nonzero thirds. Transport the ninth of 378 by the same permutation and take the extrema over all its possible positions. No third is fixed in the mixed prices.

* `1O` has no further split.
* In `0D` append the eighth of 112. Its possible representatives are 0 and 2 since we can exchange children of its quarter without moving 88. Require the corresponding transformed address modulo 16 and count 112 at 7 on its eighth. As before, cap the physical count of compulsory individual columns at four, keeping all labels in the mixed prices.
* In `3D` append the third $d$ of 198. Count 198 at 11 in that third of region 1.
* In `0F` and `3F` append the half $h=0,1$ of 396, using transformed address $2h$ modulo 4 in region 1. Then append $d=0,1$ when 198 and 396 share a third, or `X` when their thirds differ. In the shared case, count 198 in that third and 396 on its intersection with half $h$ at 11. In `0F01` only, append also the eighth of 112 and use it as in `0D`.

These refinements distinguish all needed coincidences and give eighteen comparisons.

### Disjoint thirds

In `X` omit both 198 and 396 from the compulsory physical count at 11. In every test in region 1 entirely within half $h$, apply [the disjoint union calculation](../union198T/README.md#combining-disjoint-ternary-supports) to their mixed prices. Only the calculation is needed here. There is no assumption on these thirds in the present branch of 270.

Indeed [198](../left198T/README.md) and [396](../moreLeftT/README.md) are both required in this region, with full binary width in this test and disjoint ternary supports. Use one indicator on their union, with the original singleton requirement at 11 on each active fibre. After compression this indicator has width two thirds, consisting of the inner third and half the outer strip. On that strip every other mixed indicator is constant at fixed binary rank. Here the discount at rank zero of 5 in region 1 is independent of the ternary row, since the physical lengths used at 5 in that region do not involve the ternary position. Thus the two outer pieces also have identical discounts.

Use 198 for the joined indicator and move 396 to the end of the priced list before the missing 150, charging zero for 396. Both labels are compulsory in this comparison. With the new order, average the prices computed with 198 at ternary depths one and two, rounding upward. This gives the required upper prices on every prefix by the outer strip calculation, including in tests grouping 70 and 210. In all other tests retain the usual separate prices.

The eighteen positive margins force 336 into region 1. If redundant it could be deleted there. This would decrease the number of available columns in the second grid test wherever it had been active, leaving the grid itself unchanged. All four second witnesses persist and region 0 is unchanged. The resulting absence is impossible by the same argument. Thus 336 has a private point.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,984 regional tests including 389 grouped tests. The smallest final floor in units of $10^{-15}$ occurs in `1O` and is 2980568393 in [fast](fast.txt) and 2980568394 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 576 placements after fixing the third of 126, checks 566,496 projected residues, physical and rank profiles and the grouped prices. It also splits the outer ternary strip directly on 31 distinct requests. Of 16,027 increments, 15,808 agree exactly with a single rounding after integration and 219 are rounded up by one additional unit.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
