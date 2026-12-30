# The half of 336 after locating the digit of 70

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**The class at 336 lies on the half of 28 in $R_1$.**

## Proof

By [the comparison at 240](../finish240T/README.md), 270 lies in region 0. Thus [462](../left462T/README.md) and [336](../left336T/README.md) lie in region 1. Suppose 336 lies on the half of 60.

Use [the comparison locating 462](../left462T/README.md#proof) with the following changes. Prescribe residue 4 modulo 6 at 462 and 336. Put 112 on eighth 0 by exchanging even quarters and exchanging children of a quarter as necessary. This preserves quarters 1 and 3. Exchange children of the odd quarters to put 336 on eighth $v=1$ or $3$. Take all four possible quarters $r$ of 88 after these permutations. The tags consist of $r$, the digit case `D` or `F` of 270, and $v$. Prescribe transformed addresses 0 modulo 16 at 112, $2v$ modulo 16 at 336 and $2r$ modulo 8 at 88.

Count 88 at 11 in its quarter. Count 112 on its eighth and 336 on its eighth in region 1 at 7, stopping at four compulsory individual columns as before. The two eighths are disjoint. Normalize 126 to third zero of region 1 and take the same extrema over all ninths of 378. Put 270 on ninth zero of region 0 and keep the same replacements there. In `D` the nominal length 1048 becomes 888 thousandths on quarter 1, and in `F` the nominal length 888 becomes 848 on quarter 3.

### Removing one trace

Since [70 and 60 agree modulo 5](../digit70T/README.md), 60 covers the trace of 70 on quarter 3 of region 0. We can remove 70 there even when removing the lift of 100 covered by 270. Both removals use the original digits and retain the classes at 60 and 270. Keep 70 on quarter 1, where the failing choices of the first grid test can change its digit. Use the same singleton savings and selected mass bounds as before, allowing zero marks at 7 on quarter 3 of region 0.

As in [the other region of 270](../finish240T/README.md), delete 70 from the mixed list on region 0 tests contained in quarter 3 by moving it to the end and using zero price. On the odd half charge for the remaining quarter by using binary depth three. Retain full price for 70 on all other tests. This is an upper bound even on a whole-region test. The sixteen positive margins exclude the half of 60.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,714 regional tests including 310 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs in `3F1` and is 8464231391 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 128 placements before normalization, checks 503,552 projected residues and recomputes physical and rank profiles and grouped prices. It finds 41 tests omitting 70, 61 using half support and no whole-region tests in region 0. The comparison keeping only the replacement saving has a negative minimum and is not used for the contradiction.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
