# Adding mixed intersection credits from individual projected addresses

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Local lemma

Use the [ordinary suppression order and enlarged events](../six/events.md#suppression-order-and-events) at a physical binary and ternary cell, with no grouping. Keep the compulsory length $a$ at 5 and all three caps fixed. Write $\gamma_p=1/(1-\delta_p)$, $v=\gamma_5/5$, and use the following untruncated discounts and widths.

```math
\begin{aligned}
B_i&=\gamma_7(i/7-\delta_7)_+,\qquad
C_i=\gamma_{11}(i/11-\delta_{11})_+,\\[1pt]
U&=1-\min\{1-v,\gamma_5(a-\delta_5)_+\},\\[1pt]
w_i&=v-\gamma_5\min\{4/25,(\delta_5-a-(i-1)4/25)_+\}\qquad (i\ge1).
\end{aligned}
```

Here $b,c$ are **counts** of individual conditions of types 7 and 11. Their total lengths are $b/7$ and $c/11$. Let $n$ mark active type 35 conditions, and let $z=0,1$ indicate a marked type 55 condition. Count with multiplicity. For the mixed calculation require $b\le6$ and $c\le10$ even after additions. Define

```math
\begin{aligned}
F_c &= C_{c+z}-C_c,\\[1pt]
G(b,n) &= UB_b+\sum_{i=1}^{n} w_i\big(B_{b+n-i+1}-B_{b+n-i}\big),\\[1pt]
S(b,c,n)&=C_cG(b,n)+vB_bF_c .
\end{aligned}
```

The [two-prime intersection bound](../pair555T/product.md#the-saving-before-compression) gives mixed credit at least $S(b,c,n)$ on the full physical list. In particular there is **no bound of six on $b+n$ for this mixed credit**. The hypothesis on $b$ bounds the unconditional discount $B_b$ by $1-\gamma_7/7$. The increments use the untruncated function even beyond six. For the high and pure bounds keep the previous compulsory counts and the [previous cap on marks](../joint378/README.md#joint-bound). Order those marks first in the suppression procedure, with any new marks after them. This preserves the events and estimates needed for the previous high and pure bounds. Extra individual deletions on either axis can only decrease the available widths. Separate singleton excess at 5, where used, is unchanged.

At a base point $(b,c,n)$ let $D_7,D_{11},D_{35}$ be the following three numbers, using each only if the corresponding addition is possible.

```math
\begin{aligned}
D_7&=C_c\big(G(b+1,n)-G(b,n)\big)+vF_c(B_{b+1}-B_b),\\[1pt]
D_{11}&=(C_{c+1}-C_c)G(b,n),\\[1pt]
D_{35}&=C_c\big(G(b,n+1)-G(b,n)\big).
\end{aligned}
```

**For any nonnegative integer additions $i,j,k$ respecting the individual caps,**

```math
S(b+i,c+j,n+k)\ \ge\ S(b,c,n)+iD_7+jD_{11}+kD_{35}.
```

In particular each additional active label of a given type can be credited the same amount, with the three numbers calculated only once at the base point.

## Proof

Since $0\le w_1\le w_2\le\cdots\le v\le U$, comparison intervals of lengths $w_i$ fit in $[0,U]$. Put $N_n(t)=\sum_{i=1}^n[t\le w_i]$. Integrating by the successive endpoints gives the identity

```math
G(b,n)=\int_0^U B_{b+N_n(t)}\,dt.
```

At fixed $t$, the increment for one more individual column is the first difference of $B$ at $b+N_n(t)$. The increment for one more mark is that same difference multiplied by $[t\le w_{n+1}]$. Both increments are nonnegative and nondecreasing in **each** argument, since the first differences of $B$ are nonnegative and nondecreasing, and the intervals are nested. The same holds after integration.

Freeze $F$ at $F_c$ in the second term of $S$. This gives a lower bound at every larger argument, since $F_{c+j}\ge F_c$ by convexity of $C$. The term $C_cG(b,n)$ has nonnegative first differences nondecreasing in all three arguments by the preceding calculation and the nonnegative, nondecreasing first differences of $C$. The frozen term $vB_bF_c$ has the same property. The displayed $D$ values are the first differences of their sum at the base point. Add the labels one by one in any order. Each increment dominates its initial value, proving the claim.

An optional refinement applies when at most $M\ge1$ labels may add individual conditions at 11. Increase $D_{11}$ by $vB_b(F_{c+1}-F_c)/M$. For $1\le j\le M$ the discarded part of the second term is $v B_{b+i}(F_{c+j}-F_c)$, at least $vB_b(F_{c+1}-F_c)$. This covers the sum of the $j$ increases. When $j=0$ no increase is charged. The proof uses monotonicity of $F$, without requiring convexity of $F$.

## Application to seven labels

In the [three-quarter setting](../allThree/README.md#conditional-theorem) assume the placements of [the four odd classes](../allPair/README.md) and [the four further odd classes](../allOdd/README.md). Work in transformed regions 0 and 1 on each physical cell separately. The following inventory applies when 270 has already been included in $a$ according to its placement. Keep the compulsory individual columns of 28, 42, 126 and 378 when active, the individual conditions at 11 from 22 and 66, the marks of 70 and retained 210, and the mark of 330 in region 1. Use the actual supports on that cell, even where an eligible low digit has been reassigned by a local replacement.

| Additional labels | Count increased | Address needed inside an active region |
|---|---|---|
| 112, 336 | $b$ | Binary eighth |
| 88 | $c$ | Binary quarter |
| 198 | $c$ | Ternary third |
| 396 | $c$ | Binary half and ternary third |
| 280 | $n$ | Binary quarter |
| 420 | $n$ | Binary half |

All seven must be present for a credit on their active cells. If 88 or 420 has already been placed and counted physically, include its contribution in the base and **remove it from the additions**. The same convention applies to any other known placement. A label whose address is fixed but whose contribution was left out of the base may still be credited once as an addition. Across this inventory at most six individual columns at 7 and five individual conditions at 11 occur. The maximum number of marks at 7 is four, and $M=3$ suffices for the optional refinement.

Each address in this table is determined by the projection modulo $\gcd(m,144)$ of its label $m$. Accordingly, within each regional test sum the marginal credits for the label over its active cells, using the same physical cell weights as for the original credit. Subtract the result from that label's ordinary price **at the same address**, combine all tests and then maximize over the single projected address. A lower bound obtained by minimizing a credit over possible locations of 378 separately for each label and test is also valid. These are deductions from the full-list inequality before compression. The original sorting, strip averages and marginal prices for prefixes remain unchanged. The lemma alone gives no positive margin for a particular comparison.

## Finite control

The [integer check](audit.py) tests the integral identity and all second differences for the product $C_cG(b,n)$ in the range $0\le b\le6$, $0\le c\le10$, $0\le n\le4$. It checks the remaining term separately, including the optional shares with $M=3$ for at most two new columns and three conditions at 11. The check uses generating rays. A nonnegative nondecreasing vector of widths $(w_1,w_2,w_3,w_4,v,U)$ is a nonnegative sum of suffix indicators. A convex nondecreasing sequence starting at zero is a nonnegative sum of sequences $`(i-h)_+`$ with integer $h\ge0$. Every tested difference is linear in each of the width vector and the two sequences separately. Thus all 660 generator triples suffice. For the integral identity the expression in successive endpoint differences is linear in the width vector on this ordered cone.

The [transcript](audit.txt) records 1,098,900 second differences, 451,440 checks of the optional shares and 7,776 projected cell checks.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
