# The lift of 150 when 240 lies with 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**If 240 lies in $R_0$ on the half of 60 then 150 agrees with 100 modulo 5. Their lifts modulo 25 are distinct.**

## Proof

Assume 240 lies there. By [the comparison in the other region](../finish240T/README.md), 270 lies in region 0. Hence [240 lies in quarter 3 with the digit of 40](../leftDigit240T/README.md). By [the first witness in quarter 3](../joint023/README.md#theorem-for-the-specified-witness-sets) and [the distinct digits](../other100T/README.md), 150 either agrees with 40 modulo 5 or uses a different lift of the digit of 100. Suppose 150 agrees with 40. By [the digit restrictions on 270](../left40T/README.md), 270 must then agree with 100 modulo 5.

Use [the comparison locating the digit of 240](../leftDigit240T/README.md#proof) with the following changes. Prescribe residue 4 modulo 6 at [462](../left462T/README.md) and [336](../left336T/README.md). Keep $X$ for eighth 3 of region 0 at 240 and $Y$ for ninth zero of region 0 at 270.

### Two simultaneous omissions

In quarter 1 of region 0 omit 150 by containment in 40. Thus we can retain the original digits on every fibre. By [agreement of 70 with 60 modulo 5](../digit70T/README.md), 60 covers the trace of 70 throughout the odd half of region 0. Remove this trace. In particular use zero marked events at 7 there. On mixed tests contained in that half, move 70 to the end and set its price to zero. Retain the full mixed price on every other test, which also gives an upper bound on a whole-region test.

In quarter 3 of region 0 use both of the following reductions in the full physical list.

* On $X$ omit the lift of 150 covered by 240.
* On $Y$ omit the lift of 100 covered by 270.

Each saves 40 thousandths. With either alone the effective compulsory length at 5 drops from 888 to 848. With both, the length drops from 1088 to 1008. Use the [singleton correction](../left180T/README.md#effective-length-and-verification), retaining the nominal mixed prefixes. On $X\cap Y$ the correction of 80 combines with the residual excess of 8 to give 88 before scaling. On quarter 1 of $Y$ retain length 1048 with excess 48. Apply [the selected mass bounds](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) with zero marks on this half, so at 848 the pure coefficient is at most $M(1-C_0)$. At 1008 and 1048 use zero high and pure coefficients.

### Thirds in region 1

As before, use transformed residue $2r$ modulo 8 at 88 for $r=0,1,3$ and count its column at 11 in that quarter. When $r=3$ normalize 112 to eighth zero and count its column at 7, stopping at four compulsory individual columns. Keep only the half of 112 in the remaining cases. Normalize the third of 126 to zero and take the usual extrema over the ninth of 378.

Use a single comparison `1` when $r=1$. Otherwise append the half $h=0,1$ of 396, prescribing transformed address $2h$ modulo 4. In the case of a shared third of 198 and 396, append its index $d=0,1$ up to exchanging the nonzero thirds. Count 198 at 11 on this third and 396 on its intersection with half $h$. In case `X` of disjoint thirds, omit both physical counts and use [the combined mixed indicator](../left336T/README.md#disjoint-thirds) on tests in region 1 entirely within half $h$. Its justification is unchanged, since all the new omissions are in region 0. All thirteen positive margins exclude the digit of 40 at 150.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,337 regional tests including 266 grouped tests. The smallest final floor in units of $10^{-15}$ occurs in `311` and is 6301922504 in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 1,728 placements, checks 409,136 projected residues, physical and rank profiles and the averaged and grouped prices. It also recomputes 31 merged prices by splitting the outer ternary strip directly.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
