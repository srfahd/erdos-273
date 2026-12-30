# Excluding 101 with witness sets 02 and 0123

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101`, 150 in $R_0$ and 210 in $R_1$.

**The first witness set $A$ meets the half of 100. In particular 100 and 150 differ modulo 25.**

## Proof

Write $H_0$ for quarters 0 and 2, the half of 28, and $H_1$ for quarters 1 and 3, the half of 100. If $A$ avoids $H_1$, the [six-quarter bound](../sixQuarters/README.md) gives $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$. We exclude this pair of sets.

1. Use [the placement of 126](../force126T/README.md), [the common digit of 70 and 210](../allLeft/README.md), [six parities](../anchor02/README.md), [the placement of 600](../even600/README.md), [six further placements](../place02/README.md) and [the location of 270](../left270/README.md). In particular 250 is odd, 270 is in $R_0$, and 126, 198, 330, 378 and 396 are in $R_1$.
2. By [the two half restrictions](../halves02/README.md), 280 lies in $H_0$. Simultaneously interchanging quarters 0 and 2 preserves the witness sets, the quarter of 40 and all compulsory halves. Put 280 in quarter 0. For 420 the possible pairs $(v,h)$ of region and half are $(0,0),(1,0),(1,1)$. Test each pair with each quarter $r=0,1,2,3$ of 88. No further interchange of 0 and 2 is needed. Leave 600 free to choose either region and any quarter. Its contribution is bounded by the maximum over its allowed projected addresses for the weighted sum of tests.
3. In [transformed coordinates](../routes389/README.md#proof) this puts 280 at 0 modulo 8, 88 at $2r$ modulo 8, and 420 at $4v$ modulo 6 and $2h$ modulo 4. For 240, 336, 462 and 600 keep both 0 and 4 modulo 6. Retain the [same two supports and grouped comparison](../anchor02/README.md#proof) as before.

## Physical comparisons

The following notation also accommodates the [second orientation](../close111/README.md). Use $\eta=0$ for `101` and $\eta=1$ for `111`, so $\eta$ selects the half of 60. Normalize 270 to ninth zero of region 0 and 126 to third zero of region 1. Put 378 in ninth $k$ of region 1. Let $d$ denote the third of 198 when specified, and set $d=3$ to omit its individual physical length, retaining the region in the mixed comparison. Here $d=3$ in all twelve cases.

For binary eighth $q$, ternary ninth $j$ and region $z$ take the individual lengths

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=\eta]+40[z=0][q\text{ even}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=r]+z[j\bmod3=d].
\end{aligned}
```

The 208 counts 10 and 250. Use the [one-ninth rule for 270](../row270/README.md#one-ternary-row-in-nine). Mark 330 in region 1 at 11. At 7 mark 70, 210, 280 and 420 when active, in that order, stopping at

```math
n=\min(6-7b,1+z+[q\bmod4=0]+[z=v][q\bmod2=h]).
```

Use the [bound with one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks). All counts refer to the same physical fibre. They count multiplicity even when a local choice changed the digits. Use [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) on the resulting profiles. Within a third no other physical address distinguishes its three ninths in region 1. Thus $k=0,1,2$ cover all possibilities. Take maxima of high and pure coefficients and minima of savings separately over these choices. The bands at 5 are independent of $k$.

All twelve **base** floors are positive even before the additional mixed saving. This contradicts coverage. The required witness on $H_1$ has 100 and 150 active. By the [first grid test](../liftR1/README.md#private-columns-in-the-progression-of-30) these two lifts have simultaneous private points, so they differ modulo 25 and both avoid the rows of 10 and 30 modulo 5.

## Verification

The [verifier](check.py) uses 1,176 regional tests, 269 grouped. The tag `zvh-r-99-d` records the pair for 420, the quarter of 88, an unrestricted region and quarter for the odd class at 600, and the third parameter for 198. The smallest base floors in units of $10^{-15}$ are 3224391967 in [fast](fast.txt) and 3224391968 in [signed](signed.txt) arithmetic for `z00-3-99-3`. The [audit](audit.txt) checks all nine possible ninths of 378 directly, including 377,664 projected residues across the twelve comparisons.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
