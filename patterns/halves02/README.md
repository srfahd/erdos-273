# Locating the quarter of 280 and one half of 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the two witness sets and placements in orientation 101](../anchor02/README.md#conditional-theorem). Write $H_0$ for the half of 28, quarters 0 and 2, and $H_1$ for quarters 1 and 3.

**The class at 280 is in $H_0$. If 420 lies in $R_0$, it too is in $H_0$.**

## Proof

Use [the six parities](../anchor02/README.md). In the first two comparisons test 280 in quarter 1 or 3, with respective tags `q1` and `q3`. In the last comparison `r01` test 420 in $R_0$ on $H_1$, leaving 280 at its required parity. In transformed coordinates these are the separate restrictions 2 or 6 modulo 8 for 280 and 6 modulo 12 for 420.

Retain the same shortened support for 150, the unchanged support for 210 and the same individual lengths $a,b,c$ as in the six parity comparisons. On the tested support add one more marked cell at 7 for the indicated class. Use the bound below with no mark at 11. All three comparisons have positive floors.

## One pair and additional marks

Here is the bound also used for the [final comparisons](../close02/README.md). Use the [notation for enlarged events](../six/events.md) and [the joint comparison for ordinary marks](../joint378/README.md#joint-bound). On one physical fibre, mark 70, then 210 if in region 1, then any additional active targets from 280 and 420 in that order. Stop at $n$ marks with $7b+n\le6$. In region 1 we have $7b\le4$, so the pair always fits. For high and pure bounds ignoring further marks is a relaxation. For the mixed saving the omitted conditions can only increase the saving. All targets still enter the ordinary or grouped mixed cost.

Set $g=2$ in region 1 when $2v_7\le1$ and $g=1$ otherwise. For $g=2$ group 70 and 210 at their common digit, using the [grouped mixed cost](../group420/README.md#grouping-the-targets). For $g=1$ treat every mark individually. No assumption is made on the digits of the additional marks. Put $m=n-g+1$ and

```math
d_1=B_g-B_0,\qquad d_i=B_1-B_0\quad(2\le i\le m),\qquad
J=\sum_{i=1}^{m}w_i d_i .
```

Suppress these targets first among those of the same type with the group first. Use the enlarged events $E_i$ in that order. Repeated digits satisfy the strongest suppression constraint imposed there. When $g=1$ the physical digits of 70 and 210 may coincide. Use separate enlargements also in that case, as in the ordinary comparison. Conditional on the common digit in the grouped case, the two distinct columns of 70 and 210 count with multiplicity two. All other marks contribute one column each, counted with multiplicity. For any subset of the events, convexity of $B$ gives a discount at least $B_0+\sum_i d_i[E_i]$ at 7. Indeed, add the first block if present and then use that every next difference is at least $B_1-B_0$. The sum of the increments is at most $B_n-B_0\le \alpha_7-B_0$, so no truncation invalidates this inequality.

At 11 take $r=1$ if 330 is marked and zero otherwise. Let $C_i=h_{11}(c+i/11)$, $F=C_r-C_0$ and $K=vF$. For the pure coefficient put $(X,Y,Z)=(U,1-B_0,1-C_0)$. For high charges subtract $v_5,v_7,v_{11}$ at the respective zero ranks. In the all-zero case and for pure charges the [complementary expansion](../six/events.md#high-and-pure-bounds) now gives

```math
\left(Y-\sum_i d_i\right)(Z-F)X
+\sum_i d_i(Z-F)(X-w_i)+YF(X-v)
=XYZ-JZ-KY+JF .
```

Indeed expand the two factors using the complements of $E_i$ and of the event at 11. Bound the factor at 7 by $Y$ in the term with the latter complement. For each of the other terms apply the same rectangle insertion bound, retaining signed short masses until the terms are summed. For high charges at a positive rank at 7 or 11 use the full corresponding rank width and drop its increments. At positive rank at 5 or if a rank-zero width vanishes, use just the single discounts. Take the positive part before normalizing the high coefficient by the applicable widths.

For the mixed saving the [comparison intervals](../six/events.md#mixed-intersection-term) are nested. The first interval has multiplicity $g$, and the remaining $m-1$ have multiplicity one. Shorten their lengths to $w_i(a)$ for this lower bound. On the first interval all $n$ marks contribute. Passing its endpoint removes $g$ of them, then one is removed at each later endpoint. Integrating gives

```math
T=w_1(B_n-B_{n-g})+\sum_{i=2}^{m} w_i\big(B_{m-i+1}-B_{m-i}\big).
```

The lower bound for the mixed saving is therefore

```math
C_0(UB_0+T)+B_0K+\gamma_5(a-1)_+ .
```

Use untruncated individual sums for this mixed comparison, including the [singleton excess](../rows180/README.md#the-physical-lengths). Only the full physical list receives this saving, averaged before any sorting. No support of an additional mark is inferred from its location after compression.

## Verification

The [verifier](check.py) uses 405 regional tests, 132 grouped. The minimum floor in units of $10^{-15}$ is 3276784828 for `q1` in [both](fast.txt) [modes](signed.txt). The [audit](audit.txt) tests interval integration and the complementary product independently.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
