# The eighth of 240 and two digits at 5

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used at 180](../high180T/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, the orientation is `111` and the witness sets are `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210 and 270.

**If 240 lies in $R_0$ on the half of 60, it lies in quarter 3, agrees with 40 modulo 5 and forces 150 to agree with 100 modulo 5.** In particular this half of $R_0$ is impossible for 240 if 150 agrees with 40 modulo 5.

## Proof

Assume 240 is in $R_0$ on the half of 60. It occupies one eighth there because $240=16\cdot3\cdot5$. Its [private point](../spot240/README.md) shows that its digit at 5 differs from those of 10, 30 and 60, all active throughout this half. The digit of 150 also [avoids these three](../close111/README.md). Hence by [the five distinct digits](../other100T/README.md) each of 240 and 150 uses the digit of 40 or that of 100.

We exclude two cases.

* If 240 is in quarter 1, use the [failing choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) on this whole quarter in region 0. They omit 150, keeping the type 5 position at 240 on its eighth. No hypothesis about the row assigned to this position after local replacement is needed.
* If 240 is in quarter 3 and agrees at 5 with 100 or 150, use the original digits on this quarter. On the eighth of 240 its row covers the lift at 100 or 150. Drop one such lift in the complete physical list. On quarter 1 of region 0 use the same failing choices as before.

These exclusions imply the conclusion, since the only remaining possibility in quarter 3 has 240 distinct from both 100 and 150 at 5.

### Addresses

Prescribe the [same placements as in the comparison at 180](../high180T/README.md#proof) with the following changes. At 180 exclude transformed residue 6 modulo 12 by that comparison. Write $r$ for the eighth of 240 and $s$ for the quarter of 88. Exchange the two children of the quarter containing 240 if necessary, transporting all finer binary addresses. This leaves $r=1,3$ with transformed residue $2r$ modulo 16 in region 0. At 88 require transformed residue $2s$ modulo 8. Exchange quarters 0 and 2 to take $s=0,1,3$. When $s=3$ this exchange is still free, so put 280 in quarter 0 by [the placement of 280](../half280T/README.md). For $s=0,1$ prescribe only parity at 280. These exchanges preserve both witness sets. Each comparison is labelled by $rs$.

### Physical lengths and credit

Take 126 on third zero of region 1. Let $i,p$ be the ninths of 270 and 378, respectively. For region $z$, binary eighth $q$ and ternary ninth $j$, the compulsory lengths before any lift is dropped in quarter 3 are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]\\[1pt]
&\quad+200[z=0][q=r]+200z[j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=p]),\\[1pt]
11c&=1+z+[q\bmod4=s].
\end{aligned}
```

These count 10, 250, 30, 100, 40, 60, 150, 240 and 270 at 5, then 28, 42, 126 and 378 at 7 and 22, 66 and 88 at 11.

Mark 70 at 7, then 210 in region 1 and then 280 when $s=3$ and $q\bmod4=0$. Stop after $6-7b$ marks, always retaining the pair in region 1 since $7b\le4$. Mark 330 at 11 in region 1. Apply [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 there when $2\gamma_7/7\le1$.

On eighth $r=1$ in region 0 the nominal singleton length of 1048 thousandths gives the usual excess credit of $48/(1000-d)$ at cap $\delta_5=d/1000$. On eighth $r=3$ in region 0 the length decreases from 888 to 848 thousandths when one covered lift is dropped. Including any other singleton contributions, both lengths remain at least $4/5$. Thus [the argument for a covered lift at 180](../high180T/README.md#physical-bounds-and-credit) applies without change. Keep the same suppression widths, discounts and intersection bounds and add $40/(1000-d)$ of credit on these fibres. In both cases use the nominal mixed prefixes, with 150 omitted on quarter 1 of region 0, and charge optional marks at their nominal prices even where the cut drops them.

Use [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of $(i,p)$ with extrema taken separately for each test. Keep all four binary discount bands, as in [the comparison with one eighth at 40](../spot240/README.md), since the address of 240 distinguishes two children of a quarter. The six positive margins rule out both cases.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 647 regional tests including 131 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `33` and is 10006782882 in [fast](fast.txt) and 10006782883 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 90 assignments of digits and lifts after normalization, 188,832 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
