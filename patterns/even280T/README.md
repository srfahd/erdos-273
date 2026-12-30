# Locating 280 when the first witness set misses the quarter of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements for the comparison at 420](../try023/README.md#conditional-theorem) with orientation `111`. Thus the word is `0100100`, the geometry is `555T`, 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The sets of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) are `023` and `0123` respectively.

**The class at 280 occurs and has odd residue. In the progression of 42 it has a private point.**

## Proof

Use [126 with 42](../force126T/README.md), [the common digit of 70 and 210 modulo 5](../allLeft/README.md) and [the location of 420](../try023/README.md). Suppose 280 is absent or even, assigning a nominal even address if absent. This requires odd parity in transformed coordinates.

Write $r$ for the quarter of 88 and $(v,h)$ for the region and half of 420. The label of each comparison records $r$ followed by $vh$. Interchanging quarters 0 and 2 preserves the quarter of 40, all the prescribed halves and the two witness sets. Transporting all finer addresses with them gives representatives $r=0,1,3$. For each of these take all four choices of $(v,h)$. In transformed coordinates put 88 at $2r$ modulo 8, and 420 at $4v$ modulo 6 and $2h$ modulo 4.

Keep [the same compulsory lengths and supports](../try023/README.md#proof). In particular omit 150 on quarter 1 of region 0 using local choices of the first grid test. Keep region 1 unchanged. The retained trace of 150 still uses the [three-quarter support calculation](../sixQuarters/README.md#three-quarters-in-a-mixed-test). No position or parity at 270 is required.

For binary eighth $q$, ternary ninth $j$ and region $z$ count the individual lengths before marking as follows, taking 126 in third zero of region 1.

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

Mark 70, then 210 in region 1, then 420 on its indicated support. Thus at 7 there are $n=1+z+[z=v][q\bmod2=h]$ marks, with $7b+n\le6$. There is no mark at 11. Use [the bound for one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$ and using ordinary prices otherwise. In region 0 count with multiplicity even where the low digits may have changed. No digit of 420 is prescribed. Apply [the same compression](../octQ0/README.md#tests-at-depth-four) after counting the contributions on these physical fibres.

All twelve base floors are positive, excluding absence and even parity. In its odd quarter the class at 280 is active on every fibre in region 1 because 3 does not divide 280. Take the second-test witness there. Every active cell, including 280, has a private point on that fibre.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,062 regional tests including 387 grouped tests. The smallest base floor in units of $10^{-15}$ occurs at `0-11`. It is 1360860624 in [fast](fast.txt) and 1360860625 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 377,664 projected residues, physical profiles, rank profiles, 23 distinct averaged requests and the grouped prices including direct prefix samples.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
