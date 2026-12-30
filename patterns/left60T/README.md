# Two remaining digits of 270 when it lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 180](../left180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**Suppose 270 lies in $R_0$. Its digit modulo 5 is that of 40 or 100.**

## Proof

The [five distinct digits](../other100T/README.md) at 10, 30, 40, 60 and 100 exhaust the possibilities. The [private point of 270 on the half of 28](../private270T/README.md) excludes the first two by containment. Suppose 270 has the digit of 60.

Use [the comparison locating 112](../low112T/README.md#proof) with transformed residue 0 modulo 4 at both [112](../low112T/README.md) and [280](../low280T/README.md). Place 270 on ninth zero of region 0 and 126 on third zero of region 1. Use the same joint marks and the same extrema over all ninths of 378 in region 1. Leave 180 unrestricted.

Let $r$ be the quarter of 88. Interchanging quarters 0 and 2 preserves the hypotheses, so use $r=0,1,3$. Prescribe transformed residue $2r$ modulo 8 at 88 and add one to $11c$ on that quarter. For $r=3$ we can still exchange quarters 0 and 2 and permute the children of quarter 0, so normalize 112 to eighth zero and use transformed residue 0 modulo 16. In these tests also count 112 at 7 there except where four other compulsory singletons at 7 are already counted, as [before](../moreLeftT/README.md#physical-changes). Split by the third of 198 in region 1, adding one to $11c$ on that third. The tags `30` and `31` use third zero and third one respectively, since thirds one and two may be exchanged. Transport the ninth of 378 with that exchange. The mixed prices still require only region 1 at 198.

### The two quarters of the duplicated row

On the ninth of 270 in $R_0$, the row of 60 covers that of 270 on both odd quarters. On those fibres keep the original digits and change the complete physical list as follows.

* On quarter 1, put the lift of 150 at the position of 270 as in [the disjoint substitutions](../left180T/README.md#two-disjoint-sets-of-fibres). This reduces the nominal compulsory length $1000a$ at 5 from 1048 to 888.
* On quarter 3, 150 is already present in the nominal comparison. Drop the duplicated row. This reduces $1000a$ from 888 to 688.

Use the failing choices of the first grid test to omit 150 on quarter 1 outside the ninth. The two substitutions affect only the final physical bounds. The prices on all mixed prefixes still use the original nominal list.

Let $u$ be the effective length in thousandths. At cap $d/1000$ add the [singleton saving](../row270T/README.md#counting-the-duplicated-row-once)
```math
\frac{(1000a-d)_+-(u-d)_+}{1000-d}.
```
Convexity of the positive part keeps this valid when additional singletons are present. Recompute the physical bounds and discount bands with $u$. In particular use the [smaller pure coefficient](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) for 888 but **not** for 688, which falls below 800. The ordinary excess at 1048 is replaced by the indicated saving. Keep the mixed intersection savings as well. All four margins are positive, excluding the digit of 60.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 420 regional tests including 101 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `0` and is 4798687902 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 125,888 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
