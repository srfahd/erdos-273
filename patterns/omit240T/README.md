# Removing an eighth and a quarter of 70

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to constrain 240](../low240T/README.md#conditional-theorem). Thus the geometry is `555T` in `111-023-0123`, with 150 in the region $R_0$ of 30 and both 210 and 270 in the region $R_1$ of 42. Assume also that 180 lies in $R_0$ on the half $H_0$ of 28.

**If 240 lies in $R_0$, it must be in quarter 3. In that case 180, 240 and 40 agree modulo 5 and 150 agrees with 100 modulo 5.**

## Proof

Suppose 240 lies in $R_0$ on $H_0$. Use [the previous normalization and placements](../low240T/README.md#proof). The third of 180 there is zero and the eighth of 240 is zero. Keep all four choices $r$ for the quarter of 88 and both choices $s=0,2$ for the [quarter of 280](../half280T/README.md). Use transformed residues $2r$ and $2s$ modulo 8, respectively. The tags are $rs$.

By [the digit restriction](../low240T/README.md), 240, 60 and 70 agree modulo 5. On eighth zero of region 0, the row of 240 covers the trace of 70. On quarter 3 of this region the row of 60 does the same. Delete 70 there. **Retain 70 on quarter 1**, where [the failing choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) omit 150 and may reassign 70. The three changes in region 0 affect disjoint fibres. Keep the original traces in region 1.

### Binary support of 70

Every test used in region 0 is contained in a single half. The following table gives the retained fraction in the test after the deletions and the price rule. Depth is binary, with each depth clipped to the test width. A test missing 70 moves it to the end of the price order and gives it zero charge.

| Test in region 0 | Retained fraction | Depth for 70 |
|---|---:|---|
| Half of 28 | $3/4$ | Average depths 2 and 3 |
| Half of 60 | $1/2$ | 3 |
| Quarter 0 | $1/2$ | 4 |
| Quarter 1 or 2 | $1$ | Full |
| Quarter 3 | $0$ | Absent |
| Single eighth | $0$ or $1$ | Absent or full |

For the first line use [the three-quarter argument](../sixQuarters/README.md#three-quarters-in-a-mixed-test) one level deeper. After compression the retained interval includes all binary ranks at least three and half of the strip of exact rank two. All other mixed indicators are constant on that strip at fixed ternary rank. In particular 150 has full width within this half. Since 70 is divisible by 5, splitting the strip leaves the same list eligible for the discount at rank zero of 5 on both pieces. Thus averaging works on all prefixes and all increments, with upward rounding. The grouped pair of 70 and 210 is used only in region 1, where both are retained everywhere.

### Physical bounds

Use [the nominal singleton lengths](../low240T/README.md#two-overlaps) with both 180 and 240 counted and without either overlap reduction. Include 88 on quarter $r$. Mark 70 where retained, then 210 in region 1 and then 280 on quarter $s$. Stop at $6-7b$ marks, always retaining the pair in region 1. Mark 330 at 11 in region 1. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks). Keep all four binary discount bands.

The only compulsory length $a$ at 5 greater than $4/5$ is $848/1000$. This occurs on quarter 1 of region 0 and on the intersection of 180 and 240 in eighth zero of the same region. On these fibres there are $7b=0$ or 1 compulsory columns at 7, $n=0$ or 1 marks at 7 and no mark at 11. For cap $\delta_5=d/1000$, the [selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) gives $M=152/(1000-d)$. With one mark its enlarged width is $w_1=v_5=200/(1000-d)$ and hence covers the whole selected mass. Thus in either case the pure bound is

$$
M(1-B_n)(1-C_0)
$$

in the notation of the joint comparison. This multiplies the earlier coefficient by $152/200$. Keep all high and mixed bounds unchanged.

With 126 on third zero of region 1, [378 also lies in third zero](../union126T/README.md). The [simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378 therefore reduce to $(0,0),(0,3),(1,0)$. Take the extrema separately for each test. The eight positive margins exclude $H_0$.

Now if 240 lies in region 0 it must lie on the half of 60. The [opposite-half comparison](../high240T/README.md) forces quarter 3, 240 in the row of 40 and 150 in the row of 100. By [the distinct digits at 180 and 150](../match180T/README.md) this puts 180 in the row of 40 as well.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 770 regional tests including 183 grouped tests. The smallest final margin in units of $10^{-15}$ occurs in `32` and is 5080337884 in [fast](fast.txt) and 5080337885 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 251,776 projected residues, all 27 admissible simultaneous positions of the ninths, physical and rank profiles and the grouped prices. It also splits the binary strip directly in 19 distinct comparisons. This gives 9,778 identical increments and 45 for which the verifier rounds up by one further unit.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
