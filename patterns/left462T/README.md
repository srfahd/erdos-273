# Locating 462 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 180](../left180T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**If 270 lies in $R_0$, the class at 462 lies in $R_1$ and has a private point there.**

## Proof

Assume 270 lies in region 0. Suppose 462 is absent or lies outside region 1. In transformed addresses exclude residue 4 modulo 6 at 462, giving it a nominal outside address if absent. Exclude residues 6 and 4 modulo 12 at 180 by the [first](../left180T/README.md) and [second](../leftOpp180T/README.md) half restrictions.

Use the [mixed placements of the comparison at 60](../left60T/README.md#proof) with the two changes above. Use transformed residue zero modulo 4 at 112 and 280 and put 270 on ninth zero of region 0 and 126 on third zero of region 1. Interchanging quarters 0 and 2 preserves the hypotheses. Take quarter $r=0,1,3$ of 88 and require its transformed address $2r$ modulo 8. For $r=3$ we still have this exchange and can exchange children of quarter 0, so put 112 on eighth 0 and prescribe residue zero modulo 16 there.

Use the [physical counts in the comparison locating 112](../low112T/README.md#proof), adding 88 to the individual count at 11 in quarter $r$. Only for $r=3$ count 112 at 7 on eighth 0. Stop at four compulsory individual columns at 7 and keep all the mixed prices. Keep 198 in the mixed prices only. Retain the marks of 70 in both regions and of 210 and 330 in region 1. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 when allowed.

### Two digits on the ninth of 270

The tags begin with $r$. For $r=1$ the tag ends in `O`. Use the first grid test to omit 150 on quarter 1 of region 0 with no further replacement. Otherwise use [the two remaining digits of 270](../left60T/README.md) and the [local substitutions with 270](../left180T/README.md#two-disjoint-sets-of-fibres). These take place on ninth zero of region 0.

* In `D` the digit of 270 is that of 40. On quarter 1 the row of 40 covers 270. Keep the actual digits and use the position of 270 for the lift of 150. The compulsory length at 5 in thousandths drops from 1048 to 888.
* In `F` the digit of 270 is that of 100. On quarter 3 keep the actual digits and drop the lift at 100 covered by 270. The length drops from 888 to 848.

In both cases omit 150 by the failing choices of the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid) everywhere else on quarter 1 of region 0. Keep the nominal prices on prefixes throughout. For a reduction $s$ from length $a$ in thousandths, use the effective length $u=a-s$ in all physical bounds and the credit $s/(1000-d)$ at cap $d/1000$. Both effective lengths after reduction are at least 800, so this is precisely [the singleton saving](../left60T/README.md#the-two-quarters-of-the-duplicated-row). Only the remaining excess $`(u-1000)_+/(1000-d)`$ can be added. In particular `D` replaces 48 by 160 on the changed fibres.

For $u=1048$ the [selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) vanishes. For $u=848$ or $888$, there is no compulsory singleton column at 7, and 70 is the only marked event. Use the smaller pure coefficient with multiplier $(1000-u)/200$. Apply the same extrema over all ninths of 378 in region 1. The five positive margins force 462 into region 1.

If 462 were redundant, deleting it could only enlarge the grid to be covered in region 1, since its low type is 77. All four second witnesses persist and region 0 is unchanged. The resulting absence contradicts the comparison just proved, by [the same deletion argument](../alsoRightT/README.md#proof).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 403 regional tests including 70 grouped tests. The smallest final floor in units of $10^{-15}$ occurs in `1O` and is 4490477747 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 157,360 projected residues, physical and rank profiles, mixed support averages and grouped prices. The separate reduced calculation keeping only the replacement saving has a negative minimum and is not used for the contradiction.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
