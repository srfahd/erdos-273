# Locating 352 when 396 is on the half of 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the distinct-thirds theorem](../thirdX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Write $H,K$ for the halves of 28 and 60.

**If 396 lies on $K$, the class at 352 occurs, agrees with 88 modulo 8, differs from 88 modulo 11 and has a private point.**

## The contrary placements

Use [the placement of 270 and exclusion at 540](../outsideX/README.md), [the placement of 336](../half336X/README.md) and [the distinct thirds of the two pairs](../thirdX/README.md). Normalize the third of 126 and 378 in $R_1$ to 0, and the ninth of 378 to 0. Put the common third of 198 and 396 at 1. This is possible by interchanging the other two thirds with their descendants. No other prescribed ternary address in this region distinguishes those thirds. In particular every divisor in the [support table](../supportX60V/signed.txt) has ternary depth at most one. Test all three thirds of 180 whenever it is marked in $R_1$.

Let $q$ denote the quarter of 88 and $i$ the eighth of 112. By hypothesis 396 has transformed address 10 modulo 12. Suppose 352 is absent or outside the quarter of 88. The following alternatives cover this assumption.

| $q$ | Symbol $s$ | Permitted transformed addresses of 352 |
|---|---|---|
| 0 | N | All except 0 modulo 8 |
| 3 | E | 0 modulo 4 |
| 3 | O | 2 modulo 8 |
| 3 | S | 1 modulo 2 |

Absence is included by a nominal odd transformed address in N or S. No physical mark uses 352.

The tags `qXLi1dsjku` use [the alternatives at 180](../thirdX/README.md#proof) for $d$. Thus D places 180 in $R_0$ on $H$, C means outside this set, R places it in $R_0$ on $K$, A in region 5, and E or F in $R_1$ on $H$ or $K$ respectively. In C allow even the redundant address 5 modulo 12. In D, E or F mark 180 at 5 on its third $u$. In D normalize that third in $R_0$ to 0. In E and F let $u$ take each of 0, 1 and 2. In all other cases $u=0$ is unused.

The digits $j,k$ specify an eighth of 336 and a quarter of 280 respectively. A 9 leaves that position unspecified, keeping 336 in $R_1\cap H$ and [280 on the half of 28](../markX60V/README.md). For explicit positions require transformed residues $2j$ modulo 16 and $2k$ modulo 8 at the indicated labels.

| $(q,i)$ | Symbols $d,s$ | Digits $j,k$ | Lists | Comparisons |
|---|---|---|---:|---:|
| $(0,0)$ | CN, DN | 99 | 2 | 2 |
| $(0,2)$ | CN | 09, 29, 49, 69 | 1 | 4 |
| $(0,2)$ | DN | 99 | 1 | 1 |
| $(3,0)$ | CE, DE, CO, DO | 99 | 4 | 4 |
| $(3,0)$ | DS, RS, ES, FS | 99 | 4 | 8 |
| $(3,0)$ | AS | 09, 20, 22, 40, 42, 60, 62 | 7 | 7 |

## Counts on the same fibres

Use [the lengths and marks at 180](../thirdX/README.md#counting-the-fifth-individual-condition-at-7), keeping the ordinary mixed prices with the grouped pair 70 and 210 in $R_1$ and the [clipped prices in quarter 1 of region 0](../small280V/README.md#clipping-on-quarter-1-of-region-0). In $R_1$ before the marks at 7 and 11, take the following counts on sixteenth $t$ and ninth $v$.

```math
\begin{aligned}
b&=\min\{4,1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[v\equiv0\bmod3]+[v=0]+[t\bmod8=j]\},\\[2pt]
c&=2+[t\equiv q\bmod4]+[v\equiv1\bmod3](1+[t\equiv1\bmod2]).
\end{aligned}
```

The last term inside the minimum is zero for $j=9$. It counts 336 on the chosen eighth otherwise. Apply [the truncation rule at 112](../markX60V/README.md#proof) to retain at most four individual conditions before the grouped pair. This weakens the physical bounds by monotonicity. Retain the mixed price of every label.

For $k=0,2$ mark 280 on quarter $k$ in both regions. In $R_0$ this mark is on $H$ where the individual length at 5 is 448 thousandths in these cases. Use the [additional mark calculation](../markRightFV/README.md#additional-marks-at-7-and-11) with first width $W_1$ and subsequent width $W_2$. In $R_1$ use the same calculation with the two grouped targets first and [the rectangle of 462](../charge462V/README.md). Keep the additional mark at 7 only where $b+3\le6$. For the [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) use just 70, 210 and 330 with the displayed counts. No extra saving for 280 is needed there.

Sixteen base margins are negative. After adding the separately rounded intersection saving all twenty-six margins are strictly positive. This excludes every contrary placement. Since removing a redundant 352 preserves all initial hypotheses, it has a private point. Agreement modulo 11 as well as modulo 8 would make its class a subset of 88, so their residues differ modulo 11.

## Verification

The [verifier](check.py) uses [nineteen integer lists](weights.gz) and 3,689 regional tests with multiplicity. The smallest normalized floor in units of $10^{-15}$ occurs at `0XL21CN690` and equals 36587106 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [818,272 projected addresses and 71,226 physical cells](audit.txt) and integrates the intersection saving directly. The [price review](review.py) checks [42,394 prices from 82 distinct clipped tests](review.txt). The excess over the direct ceiling is either zero or one unit.

Reproduce [the support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
