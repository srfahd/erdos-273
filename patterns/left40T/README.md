# An exclusion for 270 and 150 in the row of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 180](../left180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**Suppose 270 lies in $R_0$. At least one of 150 and 270 has the digit of 100 modulo 5.**

## Proof

By [the first witness in quarter 3](../joint023/README.md#theorem-for-the-specified-witness-sets) and [the exclusion at 60](../left60T/README.md), both 150 and 270 have digits in the pair given by 40 and 100. Suppose both use the digit of 40.

Use [the comparison locating 112](../low112T/README.md#proof) with the following changes. Prescribe transformed residue 0 modulo 4 at both [112](../low112T/README.md) and [280](../low280T/README.md). Exclude transformed residues 6 and 4 modulo 12 at 180 by the [first](../left180T/README.md) and [second](../leftOpp180T/README.md) half restrictions. Keep 270 on ninth zero of region 0 and 126 on third zero of region 1.

### A row and a lift

The lift of 150 in quarter 1 of region 0 is covered by the row of 40. Omit it throughout this quarter, keeping the original digits on every fibre. On the ninth of 270 in region 0 there is one further saving on each fibre.

* In quarter 1, the row of 270 is also covered by 40. Drop the duplicated row in the complete physical list, reducing the nominal length $1000a$ at 5 from 1048 to 848.
* On the other three quarters, the row of 270 covers the lift at 150. Drop the lift in the complete physical list. This reduces 648 to 608 in quarters 0 and 2, and 888 to 848 in quarter 3.

Recompute the physical bounds using the effective lengths, add [the convex singleton saving](../left60T/README.md#the-two-quarters-of-the-duplicated-row) and keep the mixed intersection savings. The mixed prices on prefixes retain the usual three-quarter support for 150 and full support of 270 on its ninth. The [smaller pure coefficient](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) applies at length 848.

### Simultaneous positions

Write $r$ for the quarter of 88 and $d$ for the third of 198 in region 1. Interchanging quarters 0 and 2 and the two nonzero thirds in region 1 gives $r=0,1,3$ and $d=0,1$. Use $2r$ modulo 8 at 88 and count it at 11 on its quarter. For $r=1$ the tag is `1`. In all other cases use the prefix $rd$ and count 198 at 11 on third $d$. In `00` and `1` require only the half at 112, with no physical contribution.

* In `01` exchanging children within each even quarter puts 112 on eighth 0 or 2. Append its eighth to the tag.
* In `30` and `31` quarters 0 and 2 remain interchangeable, so put 112 on eighth 0.
* In `31` also append the half $h$ and third $p$ of 396. Take $h=0,1$ and **all three** choices of $p$. Require transformed residue $2h$ modulo 4 at 396 and count it at 11 on this half of third $p$ in region 1.

Whenever 112 is placed on an eighth $v$, prescribe transformed residue $2v$ modulo 16. Count it at 7 there except where four other compulsory singletons at 7 have already been counted, as in [the earlier comparison](../moreLeftT/README.md#physical-changes). The mixed prices still use only the region restriction for the ternary positions of 198 and 396.

Transport the ninth of 378 by the same permutation of thirds as the other labels in region 1. Use [the usual extrema](../left198T/README.md#proof) over all its possible positions. Even with both 198 and 396 counted, no other physical count varies inside a third there. The eleven positive margins exclude the proposed agreement.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,220 regional tests including 276 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `3112` and is 827074828 in [fast](fast.txt) and 827074829 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 346,192 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
