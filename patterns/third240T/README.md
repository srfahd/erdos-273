# Excluding the half of 60 at 240 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**If 240 lies in $R_0$, it must be on the half of 28.**

## Proof

Suppose 240 lies in $R_0$ on the half of 60. By [the location of 270](../finish240T/README.md), 270 lies in region 0. Thus [240 lies in quarter 3 with the digit of 40](../leftDigit240T/README.md) and [150 agrees with 100 modulo 5](../match240T/README.md), with different lifts modulo 25. Write `B` or `C` according as 270 has the digit of 40 or 100. By [the exclusion of the digit of 60](../left60T/README.md) this exhausts its possibilities.

### Positions

Use [the comparison with 240 on eighth 3](../match240T/README.md#proof) with the following changes. Write $X$ for this eighth and $Y$ for the ninth of 270, both in region 0. Keep transformed residue 4 modulo 6 at 462 and require [residue 4 modulo 12 at 336](../opp336T/README.md). In region 1 put 126 on third zero. The six characters of the tag are as follows.

1. The quarter $r=0,1,3$ of 88 up to exchanging quarters 0 and 2. Require transformed residue $2r$ modulo 8 and count its column at 11 in that quarter.
2. The digit case `B` or `C`.
3. The half $h=0,1$ of 396. Require transformed residue $2h$ modulo 4. In quarter $r=1$ the symbol `9` leaves the half free.
4. The [common third](../leftUnionT/README.md) of 198 and 396 in region 1. Its representatives are $d=0,1$ up to exchanging the two nonzero thirds. Count 198 at 11 in that third and, when $h$ is specified, 396 at 11 on its intersection with half $h$. In `1B` use `3` for a free third and omit both counts. In the mixed prices only the region restriction for the ternary positions is needed.
5. The eighth $i$ of 112. For $r=3$ and in `1C` use $i=0$ by exchanging the even quarters and their children. For $r=0$ in `C` with $d=1$ use both $i=0,2$ up to exchanges of children. Otherwise use `8` and require only the half of 28. For a specified eighth prescribe transformed residue $2i$ modulo 16 and count 112 at 7 there, stopping at four compulsory individual columns before marking 70 and 210.
6. The case of 180. Unless the tag starts with `3C11` use `X`, excluding only transformed residues 6 and 4 modulo 12 by the [first](../left180T/README.md) and [second](../leftOpp180T/README.md) half restrictions.

For `3C11` use the [four choices of 180](../leftUnionT/README.md#refining-quarter-3-of-88-with-396-on-the-odd-half). The class has a private point, so it cannot lie in the progression covered by 6. Use `E` for even original parity and `R` for region 1, prescribing transformed odd parity and transformed residue 10 modulo 12 respectively. In region 0 prescribe transformed residue zero modulo 12. Append `0` or `1` according as its third contains $Y$ or misses it. Add 200 thousandths to the compulsory length at 5 on the even half of that third. The third is only used in the physical counts.

For `3B11` and `3C11` use [agreement of 378 and 126 modulo 9](../left126T/README.md). The ninth at 378 can then be taken as zero by permuting the three ninths inside third zero. No other physical placement in region 1 distinguishes them. Count 378 at 7 on this ninth. In all other tags use the earlier extrema over all its possible ninths.

### Simultaneous savings on the same fibre

Use [the omission of 70 on quarter 3](../opp336T/README.md#removing-one-trace) in region 0. It follows from agreement with 60 modulo 5. Retain 70 on quarter 1, where local reassignment may be necessary. In the mixed prices use zero for 70 on a test contained in quarter 3 of this region, depth three for the odd half and full price everywhere else.

On region 0 retain 150 outside quarter 1 in the nominal mixed list. Use the same nominal prefixes when computing the following full-list corrections. In particular add 200 thousandths for each of $X$ and $Y$ to the physical length at 5 before corrections.

* In `B` on quarter 1 of $Y$, 40 covers 270. Replace this duplicate row by the original lift of 150, [reducing 1048 to 888](../left180T/README.md#two-disjoint-sets-of-fibres). On $X\cap Y$, 240 and 270 occupy the same row. Omit one, reducing 1088 to 888.
* In `C` on $Y$ outside quarter 1, 270 covers the lift of 150 and, in quarter 3, also the lift of 100. On the even half reduce 648 to 608, or 848 to 808 when 180 is counted on the same fibre. On quarter 3 reduce 888 to 808 outside $X$ and 1088 to 1008 inside $X$.

Keep the original digits on these fibres. Elsewhere in quarter 1 of region 0 omit 150 using the failing choices of the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid). The omission of 70 never acts on a reassigned fibre.

Apply [the convex singleton correction](../left60T/README.md#the-two-quarters-of-the-duplicated-row) for the change in length, recomputing the physical coefficients and the mixed intersection savings at the effective length. Keep the excess over 1000 at that length. For example in `C` on $X\cap Y$ the correction of 80 combines with residual excess 8. When the effective length $u$ in thousandths reaches 1000, use zero high and pure coefficients as in [the selected mass calculation](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure).

For $800<u<1000$ in this comparison the region is 0, with $n=0$ or $1$ marked events at 7 and none at 11. The sharper pure coefficient also applies when the even half has compulsory columns at 7. Indeed $U=v_5$ and for $n=1$ the event has capacity $w_1=v_5$, so its [enlargement](../q0180/enlargement.md) fills the selected measure. The conditional product bound at each selected point of the 5-space is $(1-B_n)(1-C_0)$ in the notation of [the joint comparison](../halves02/README.md#one-pair-and-additional-marks). Thus replace $v_5$ in the pure coefficient by $M=(1000-u)/(1000-D)$ with $D=1000\delta_5$, multiplying that coefficient by $(1000-u)/200$. All twenty-four margins are positive. This excludes the proposed half.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 2,736 regional tests including 579 grouped tests. The smallest final floor in units of $10^{-15}$ occurs in `0B018X` and is 236542457 in [fast](fast.txt) and 236542458 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 4,608 placements, checks 755,328 projected residues, physical and rank profiles and the grouped and averaged prices. Its optional reduced margins use just the singleton correction as mixed credit. Only the full margins are used in the proof.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
