# Distinct digits with 270 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

The [direct exclusion of this branch](../finishDistinctV/README.md) is independent of this calculation. We retain this comparison to document the method.

## Conditional theorem

Assume [the quarter theorem and its hypotheses](../quarterDistinctV/README.md#conditional-theorem) and suppose that 270 lies in $R_1$. Thus we are in geometry `555T`, word `0100100`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42, and distinct digits of 70 and 210 modulo 5. No condition on the sizes of the two witness sets is needed.

* **280 agrees with 28 modulo 4 and 396 agrees with 60 modulo 4.**
* **420 cannot lie in $R_0$ on the half of 60.** Also 180 cannot lie in the small region numbered 3 in [transformed coordinates](../routes389/README.md#proof).
* If 112 and 336 agree modulo 16, then 180 lies outside $R_1$, 420 cannot lie in $R_1$ on the half of 28, and 280 differs from 112 modulo 8.

## Placements

Use [all placements in the quarter theorem](../quarterDistinctV/README.md#proof). The quarter of 88 is 3. Both 112 and 336 are on the half of 28. Moving 112 to eighth 0 by permuting the two even quarters and their respective pairs of sibling eighths preserves every other prescribed address. Transport all finer addresses with it. When 336 agrees with 112 modulo 16, it also occupies eighth 0. Normalize the third of 126 to zero. Use B and C for ninth 0 and ninth 1 of 270 in $R_1$, according as the ninth lies in the third of 126 or outside it.

After B or C, the next field of a [comparison tag](cases.txt) is 9 for an unrestricted eighth of 336 on the half of 28, or 0 for eighth 0. The final fields impose one additional restriction in each test. The table uses transformed residues.

| Fields | Assumption tested |
|---|---|
| 9-3-180 | 180 in region 3 |
| 9-01-420 | 420 in region 0, half 1 |
| 9-01-280 or 9-03-280 | 280 in quarter 1 or 3 respectively |
| 9-10-396 | 396 in region 1, half 0 |
| 0-1-180 | 180 in region 1 |
| 0-10-420 | 420 in region 1, half 0 |
| 0-00-280 | 280 in quarter 0 |

Use [the physical counts for distinct digits](../batchDistinctV/README.md#physical-counts-and-prices) with 112 in eighth 0, the contribution of 88 in quarter 3, and one additional individual condition at 7 from 336 on eighth 0 of region 1 precisely for tags specifying that eighth. In particular with $t$ a binary sixteenth, $j$ a ternary ninth, and $i$ the field for 336, the number of compulsory individual conditions at 7 in region $z$ is

```math
b=[t\text{ even}]+z(1+[3\mid j])+[8\mid t]+z[t\bmod8=i].
```

It is at most five. Write $a$ for the compulsory length at 5 and $c$ for the number of compulsory individual conditions at 11. As before, 198 and 396 are restricted to region 1 but their thirds are free and neither enters $c$.

## A union and two more compulsory classes

Keep the [enlarged union across ninths](../union250/README.md#the-union-across-ninths), all of its mixed prices, and the [weighted test in region 3](../fifth180V/weighted3.md). The following change concerns the high and pure bounds in region 1 only. Use the compulsory classes [330](../unionThree/README.md#conditional-theorem) and [462](../batchDistinctV/README.md#conditional-theorem) in that region. The label 330 is one mark at 11 on its digit at 5. The label 462 gives a rectangle on 7 and 11 for every value at 5.

Write $r=\gamma_5/5$, $v=\gamma_7/7$, $w=\gamma_{11}/11$ and set

```math
\begin{aligned}
 U&=1-H_5(a), & T&=\min(U,2r),\\[2pt]
 V&=H_7(b/7), & D&=H_7((b+1)/7)-V,\\[2pt]
 W&=H_{11}(c/11), & F&=H_{11}((c+1)/11)-W .
\end{aligned}
```

With selected mass $m\le U$, [enlarge the union](../other0100/README.md#enlarged-union-in-region-1) of the digits of 70 and 210 to an event $E$ of mass $\min(m,T)$. Either digit gives one additional condition at 7. Enlarge the event of 330 to $L$ of mass $\min(m,r)$, [using the same selected measure](../six/events.md#suppression-order-and-events). These enlargements need no independence. The usual mixed comparison covers both events, using one compulsory condition of width $T$ at 7 and the ordinary positive-depth condition for 330 with width $r$. Take no mixed intersection credit.

Use the [pair cap for 462](../charge462V/README.md#a-nonnegative-cap-on-pair-mass) with multiplicity one on $E$. In its notation take $k_0=k(b/7,c/11)$, $k_L=k(b/7,(c+1)/11)-k_0$ and $k_E=k((b+1)/7,c/11)-k_0$. Set

```math
 R=(1-V-D)(1-W-F)-k_0-k_L,\qquad J=\min(R,DF),
```

then reduce $k_E$ to $\min(k_E,R-J)$. This is an allowed allocation with cross term $J=\eta DF$. The pair cap is nonnegative at all four event patterns.

For the two zero ranks of 7 and 11 use $Y=1-v-V$, $Z=1-w-W$. For pure charges use $Y=1-V$, $Z=1-W$. The conditional coefficient in either case is bounded above by

```math
 (YZ-k_0)-(ZD+k_E)[E]-(YF+k_L-DF+J)[L].
```

Indeed expand the cap and bound the term $(DF-J)[E][L]$ by $(DF-J)[L]$. Both subtracted coefficients are nonnegative since $Y\ge D$. Put

```math
 P(X,Y,Z)=\max\lbrace0,(YZ-k_0)X-(ZD+k_E)T-(YF+k_L-DF+J)r\rbrace.
```

For pure labels use $P(U,Y,Z)$. For the high charges use $P(U-r,Y,Z)$ at rank zero of 5 and $`(YZ-k_0)_+`$ at positive ranks of 5, before normalizing by the reference widths. This follows by the [constant term argument](../charge462V/README.md#the-joint-zero-ranks). In detail the integrated coefficient is bounded using $\min(m,T)$ and $\min(m,r)$ in the subtractions. This bound is convex in $m$ on $[0,U]$ with endpoints 0 and the expression inside $P(U,Y,Z)$. For the difference from the rank-zero charge at 5 use the uniform upper coefficient $`(YZ-k_0)_+`$ and the usual initial intervals which end at $r$. Thus subtract $r(YZ-k_0)_+$ from the bound on the constant before clipping.

At the other ranks use the [ordinary event calculation](../six/events.md#high-and-pure-bounds). If only 11 has a positive indicator, subtract $TD$ from $(U-r)Y$ before clipping. If only 7 has a positive indicator, subtract $rF$ from $(U-r)Z$ before clipping. For all remaining indicators use the separate factors. If a reference width vanishes, use just the separate factors throughout.

## Verification

The [verifier](check.py) uses eight lists for sixteen comparisons with 1,806 regional tests. Both arithmetic evaluations are positive in every case. The minimum normalized floors in units of $10^{-15}$ are 2100425377 in [fast mode](fast.txt) and 2100425380 in [signed mode](signed.txt), both with 396 on the half of 28 in case B. The [audit](audit.txt) checks 5,184 placements, 503,552 projected addresses and 33,804 physical cells with multiplicity. A [further check](reviewMeet.py) compares the cap with the two-axis maximum and tests all possible endpoint masses and overlaps on the [profiles used here](reviewMeet.txt).

Use the [same inputs and evaluators](../batchDistinctV/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B reviewMeet.py | diff -u reviewMeet.txt -
~~~
