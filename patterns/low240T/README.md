# The digit of 240 on the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to distinguish 180 and 150](../match180T/README.md#conditional-theorem). Thus the geometry is `555T` in `111-023-0123`, with 150 in the region $R_0$ of 30 and both 210 and 270 in the region $R_1$ of 42. Assume also that 180 lies in $R_0$ on the half $H_0$ of 28.

**If 240 lies in $R_0$ on $H_0$, it must agree with 60, 70 and 210 modulo 5.**

## Proof

The [private point of 240](../spot240/README.md) rules out agreement at 5 with 10 or 30. By [the distinct digits](../other100T/README.md) and [the two digits of 180 and 150](../match180T/README.md), it suffices to exclude agreement with 180 and with 150. The remaining digit is [common to 60, 70 and 210](../other100T/README.md#consequence-for-the-common-digit).

Suppose 240 lies in $R_0$ on $H_0$. Normalize the third of 180 to zero there and put 240 on binary eighth zero. This uses exchanges of quarters 0 and 2 and of the children of quarter 0, transporting the finer addresses. Use the same positions and nominal supports as in [the comparison at 180](../match180T/README.md#proof). Keep the [half of 112](../right112T/README.md) and [the half of 280](../half280T/README.md), prescribing transformed residue zero modulo 4 at both. At 240 prescribe residue zero modulo 48.

### Two overlaps

For region $z$, binary eighth $q$ and ternary ninth $j$, let $X=[z=0][q\text{ even}][3\mid j]$ and $Y=[z=0][q=0]$. Start with [the physical counts used at 112](../right112T/README.md#proof) and add $200X+200Y$ to the nominal length $1000a$. Neither addition meets quarter 1 of region 0, where 150 is omitted by the first grid test.

* In `D` suppose 240 agrees with 180 at 5. Where $XY=1$ the two rows coincide. Remove one of them in the complete physical list, reducing the length from 848 to 648 thousandths. At 88 use only parity.
* In `Lr` suppose 240 agrees with 150 at 5. Where $Y=1$ the row of 240 covers the lift at 150. Drop the lift in the complete physical list, reducing 648 to 608 or 848 to 808 thousandths according as $X=0$ or $1$. Take all four quarters $r$ for 88, using transformed residue $2r$ modulo 8 and adding $[q\bmod4=r]$ to $11c$.

In both cases take the [singleton saving](../row270T/README.md#counting-the-duplicated-row-once) of $`h_5(a)-h_5(a')`$, where $`a'`$ is the reduced length and $`h_5(x)=\gamma_5(x-\delta_5)_+`$. Convexity ensures the gain remains valid with additional labels. Recalculate all physical bounds and discount bands with $`a'`$. Preserve the nominal mixed prefixes and keep all four binary discount bands as in [the comparison for the opposite half](../high240T/README.md#physical-lengths-and-credit). Use the same marks as at 112, with [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378. The five positive margins exclude both overlaps.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 530 regional tests including 135 grouped tests. The smallest final margin in units of $10^{-15}$ occurs in `L3` and is 36174148244 in [fast](fast.txt) and 36174148245 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 157,360 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
