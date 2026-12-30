# Locating the digit of 240 on the half of 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 180](../left180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**Suppose 270 lies in $R_0$. If 240 lies in $R_0$ on the half of 60, it lies in quarter 3 and agrees with 40 modulo 5.**

## Proof

Assume 240 lies there. [Quarter 1 is excluded](../left240T/README.md), so 240 lies in quarter 3. Its [private point](../spot240/README.md) excludes the rows of 10, 30 and 60, which are present throughout that quarter. By the [five distinct digits](../other100T/README.md) it remains to exclude the digit of 100. Suppose 240 uses this digit.

Use [the comparison for quarter 1](../left240T/README.md#proof), now putting 240 on eighth 3 of region 0 by exchanging the two children of quarter 3 if necessary. Its transformed residue is zero modulo 6 and 6 modulo 16. Use the same positions and normalizations for 88 and 112, including the use of all four binary discount bands. The tag starts with the quarter $r=0,1,3$ of 88. Write `D` or `F` according as 270 has the digit of 40 or 100. These are [its only two possibilities](../left60T/README.md). In `3F` also count 198 at 11 in region 1 on its third, appending 0 or 1 to the tag according as this is the third of 126 or a different third. The two nonzero thirds are interchangeable. Count 378 on its ninth and transport that ninth with the same permutation. Keep the usual extrema over its possible positions and only the region restriction for 198 in the mixed prices.

### Overlap on the same fibre

Write $X$ for eighth 3 of region 0 and $Y$ for the ninth of 270 in that region. In the nominal compulsory length $1000a$ at 5, count 240 on $X$ and 270 on $Y$, adding 200 for each. In particular on quarter 3 we obtain 688 outside their union, 888 where exactly one is active and 1088 on their intersection.

* In `D` on quarter 1 of $Y$, 40 covers 270. Put the lift of 150 at the position of 270, reducing 1048 to 888 as in [the earlier substitution](../left180T/README.md#two-disjoint-sets-of-fibres). Throughout $X$ drop the lift of 100, covered by 240. This reduces 888 to 848 outside $Y$ and 1088 to 1048 inside $Y$.
* In `F` on quarter 3, drop the lift of 100 wherever either 240 or 270 is active. On their intersection also drop one of the two coincident rows. Thus the savings there are 40 for the lift and 200 for one row, reducing 1088 to 848. With exactly one active the reduction is from 888 to 848.

Use original digits on the changed fibres. On every other fibre of quarter 1 in region 0 use the failing choices of the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150. Use the nominal list on every mixed prefix.

Apply [the effective length and singleton credit rule](../left180T/README.md#effective-length-and-verification), since all effective lengths on changed fibres are at least 800. In particular in `D` on $X\cap Y$ the correction before scaling is $40+48=88$ in thousandths. In `F` it is 240 there. Use the smaller pure coefficient at 848 and 888, and zero high and pure coefficients at 1048. The seven positive margins exclude agreement with 100.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 742 regional tests including 182 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `3D` and is 3233640684 in [fast](fast.txt) and 3233640685 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 220,304 projected residues, physical and rank profiles, mixed averages and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
