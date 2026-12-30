# Excluding 180 from the region of 42 when it contains 270

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding a private point at 180](../low180T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, witness sets `023` and `0123`, with 150 in the progression $R_0$ of 30 and both 210 and 270 in the progression $R_1$ of 42.

**The class at 180 cannot lie in $R_1$. Consequently it is either even or in $R_0$ on the half of 28.**

## Proof

Suppose 180 also lies in $R_1$. Then [it occupies the half of 60](../low180T/README.md) and [its third is different from that of 270](../digit180T/README.md). Place 180 in third zero and 270 in ninth one. As in [the normalization at 180](../low180T/README.md#proof) this reorders the physical rows by permuting thirds and translating within each third. Transport the third $k$ of 126 and the [common third](../union198T/README.md) $d$ of 198 and 396 by that same permutation.

Write $r$ for the quarter of 88 and $v$ for the eighth of 112. By [the placement of 112](../right112T/README.md), $v$ is even. Simultaneously exchange quarters 0 and 2, and exchange children within a quarter, transporting all finer binary addresses with them. Both witness sets and all prescribed halves are preserved. For even $r$ take $r=0$ and $v=0$ or $2$. For odd $r$ take $v=0$. Only for $r=3$ also separate the two halves $h$ of 396. No quarter of 280 is prescribed here.

Use [the comparison at 180](../low180T/README.md#proof) with the following changes. Prescribe transformed residue 10 modulo 12 at 180, $2r$ modulo 8 at 88 and $2v$ modulo 16 at 112. If $r=3$, prescribe transformed residue $2h$ modulo 4 at 396 in region 1. Keep only the region restriction for 198 and 126 in the mixed prices. Number the tests by $rv$, appending $h$ when used. In region $z$ on binary eighth $q$ and ternary ninth $j$ use
```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]\\[1pt]
&\quad+200z[q\text{ odd}][3\mid j]+200z[j=1],\\[1pt]
7b&=[q\text{ even}]+[q=v]+z(1+[j\equiv k\pmod3]),\\[1pt]
11c&=1+z+[q\bmod4=r]+z[r=3][j\equiv d\pmod3]\,(1+[q\bmod2=h]).
\end{aligned}
```
The last term vanishes unless $r=3$. The contributions in it are 198 and, on half $h$, 396. Omit 378 in the physical counts. Since $7b\le4$ the two marks at 7 for 70 and 210 fit in region 1. Keep the mark of 330 at 11 in that region and the single mark of 70 at 7 in region 0.

Use the [joint bounds](../halves02/README.md#one-pair-and-additional-marks). In each test separately take the extrema over all three values of $k$, and for $r=3$ over all nine pairs $(k,d)$. The bands at 5 are independent of these choices. Both marks of the grouped comparison fit whenever it is used. All five margins are positive, a contradiction.

For the consequence use [the exclusion of the opposite half in region 0](../high180T/README.md). A position in the progression of 6 would contradict [privacy of 180](../low180T/README.md).

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 512 regional tests, including 94 grouped tests. The smallest floor in units of $10^{-15}$ occurs in `10` and equals 3686209316 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) covers the 32 binary choices, 162 ternary choices, 157,360 projected residues, physical and rank profiles and the mixed price calculations.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
