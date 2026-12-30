# The digit of 100 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to test 40](../spot40/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, and 150 and 210 lie in the progressions $R_0$ of 30 and $R_1$ of 42 modulo 6 respectively. Take orientation `111` and assume 270 lies in $R_0$.

**The residues of 100 and 40 differ modulo 5.** Consequently 100 uses the fifth digit, distinct from those of 10, 30, 40 and 60.

## Reduction to two digits

Suppose 100 agrees with 40 modulo 5. On quarter 1 of both large regions every point of 100 is then covered by 40. By [the first grid test](../liftR1/README.md#private-columns-in-the-progression-of-30) that quarter cannot belong to the first witness set. The [three-quarter theorem](../closeCross/README.md) therefore forces the witness sets `023` and `0123`. Use the odd residues at [420](../try023/README.md), [280](../even280T/README.md) and [250](../left250T/README.md). Their exact addresses are free in the mixed comparison. Only 250 contributes a compulsory physical length among these three.

By [the witness on the half of 100](../close111/README.md), [the private point of 40](../spot40/README.md) and [the two traces on the quarter of 40](../double40/README.md), 10, 30, 40 and 60 use four distinct digits modulo 5, and 150 now uses the fifth. The [common digit](../allLeft/README.md) $G$ of 70 and 210 differs from the digits of 10 and 30 by [privacy at 70](../both70/README.md). It differs from that of 40 by the [second witness in quarter 1](../liftR1/README.md#private-lifts-in-the-progression-of-42), since the active cell of 70 must have a private point there. Thus $G$ is the digit of 60 or 150.

Throughout, keep the original low digits. Remove 100 on quarter 1 in both regions. In the case $G$ is the digit of 60, also remove 70 on the half of 60 in region 0. Both removals preserve coverage, since 40 and 60 remain in place. No local reassignment is needed.

## Ten comparisons

Normalize [126 in region 1](../force126T/README.md) to third zero and 270 in region 0 to ninth zero. Write $Y$ for this ninth. The last character of a tag gives the quarter $r$ of 88. Interchanging quarters 0 and 2 preserves every prescribed support and both witness sets, so $r=0,1,3$ suffice. Use the following cases.

| Tags | Digit $G$ | Digit of 270 |
|---|---|---|
| `D0`, `D1`, `D3` | 60 | one of 10, 30, 40, 60 |
| `F0`, `F1`, `F3` | 60 | 150 |
| `L0`, `L1` | 150 | unrestricted |
| `LD3` | 150 | one of 10, 30, 40, 60 |
| `LF3` | 150 | 150 |

The letter `F` indicates removal of 150 on $Y$ since it is covered there by 270. Take the unmodified trace of 150 elsewhere. The letter `D` indicates a repeated row on quarter 1 of $Y$. The initial letter `L` indicates the extra shortening of the event of 70 described below. Write $F,L$ for the indicators of these tags.

For each physical fibre of region $z$ with binary eighth $q$ and ternary ninth $j$, let $y=[z=0][j=0]$. The compulsory lengths before marking are

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\bmod4=3]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+(200-40F)y,\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

The first line counts 10 and 250, 30 and 150, the retained quarter of 100, and 40. The next line adds 60 and 270 and accounts for the possible omission of 150. Use 28, 42 and 126 at 7 and 22, 66 and 88 at 11.

Mark 70 where retained and 210 in region 1. Thus $n=1+z-(1-L)[z=0][q\text{ odd}]$ at 7. Use [the marked bounds](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$. Use no mark at 11. When $n=0$, the sums over marks are empty.

### The repeated row

In the two rows of the table containing `D`, the compulsory length in quarter 1 of $Y$ is $1048/1000$. The entire digit of 270 repeats the digit of another active singleton. The union therefore costs at most $848/1000$ there before adding optional labels. Use [the overlap bound above the truncation threshold](../fine70/README.md#two-tests-for-overlap). Both lengths exceed $4/5$, hence the capped discount and the absence of spare capacity are unchanged. The singleton loss decreases by $200/(1000-D)$ with $\delta_5=D/1000$, still allowing the old high and pure bounds and the mixed intersection saving. This replaces the ordinary [excess](../rows180/README.md#the-physical-lengths) of $48/(1000-D)$. The code adds only the difference $152/(1000-D)$. On other fibres use the ordinary excess when applicable.

### A shorter event for 70

In the cases beginning with `L`, the one mark in region 0 has digit $G$ containing the forbidden lift of 150. This remains true in `LF3` on $Y$ because 270 there excludes the whole digit. Apply [the shortening of the first event](../share100T/README.md#shortening-the-first-event) in region 0 with one lift and one mark. At actual singleton length $A$, decrease the first width $w_1(A)$ by

```math
r(A)=\min\{\gamma_5/25,\ w_1(A)-\gamma_5/25\}.
```

For the high and pure bounds use $(w_1(a)-r(a))(B_1-B_0)$ for the marked correction $J$. For the mixed bound add $(1-C_0)r(a)(B_1-B_0)$ to the ordinary credit. In `LD3` the repeated-row adjustment leaves $a$ above all permitted caps, so both widths are unchanged by this adjustment. Apply [the physical sorts](../octQ0/README.md#tests-at-depth-four) after forming these bounds.

### Mixed supports

Leave all projected addresses at their original locations. In the large regions give the trace of 100 binary depth three, supported on quarter 3. In the cases without `L` the trace of 70 in region 0 has binary depth two, supported on the half of 28. Clip each length to the test width. Move labels missing the test to the end of the price order and set their charges to zero. Use the ordinary supports of 210 in region 1 and 150 in region 0 except in the next calculation. Leave the two small regions unchanged.

In the cases with `F`, the support of 150 throughout region 0 retains 72 of 81 ternary rows. After binary compression it has the full test width on each retained row. The [initial interval bound](../rederive339/README.md#compression-and-one-hand-calculation) in the ternary direction puts it on the first 72 rows. These comprise 27 rows of ternary rank at least two and 45 of the 54 rows of rank one. On the outer strip all other indicators are constant at a fixed binary rank. The varying discount at rank zero of 5 multiplies only the cost from labels coprime to 5, independent of the presence of 150. Consequently each prefix price uses the [same strip average](../fine70/README.md#when-270-has-digit-g) with weights $5/6$ and $1/6$ for ternary depths one and two of 150. Take the same permutation for both computations and round the mean upwards.

All ten margins are positive, contradicting coverage. The consequence for 100 now follows from the [witness on its half](../close111/README.md).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,433 regional tests, including 361 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `L0` and is 1567558661 in [fast](fast.txt) and 1567558662 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 314,720 projected residues, independently computes physical and rank profiles, splits 103 distinct ternary averages before rounding and checks 146 distinct grouped requests.

Use the [same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
