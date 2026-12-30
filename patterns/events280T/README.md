# Physical bounds for two or three columns sharing a digit

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

This is a local calculation on one binary and ternary cell, using [the several-event comparison](../six/events.md) and [the grouped price argument](../group420/README.md#grouping-the-targets). Write $b,c$ for counts of compulsory individual columns at 7 and 11. Mark $n$ additional targets of type 35 and $z=0,1$ of type 55, with $b+n\le6$ and $c+z\le10$.

Use $g=0$ for ordinary prices. Otherwise $g=2,3$ labels of type 35 are grouped in the mixed prices, have full binary and ternary support on the test and share their digit at 5. Require $g\gamma_7/7\le1$. When limiting the physical count to $6-b$ mark grouped labels first. Thus for $g>0$ the first event in the physical calculation carries $r=\min(g,n)$ marked labels. The remaining grouped labels, if any, are still counted in the mixed price.

## Calculation

Use the notation of [the several-event construction](../six/events.md#suppression-order-and-events), setting $B_j=h_7((b+j)/7)$, $C_j=h_{11}((c+j)/11)$ and $f=C_z-C_0$. With $a$ the lower bound on compulsory length at 5, use $v=\gamma_5/5$, $U=1-H_5(a)$ and $w_i=w_i(a)$ as there. Take $r=1$ for ordinary prices when $n>0$.

For $n>0$ put the common event first, followed by the other $n-r$ marked conditions at 7 in any order. The event multiplicities are $s_1=r$ and $s_i=1$ for $2\le i\le n-r+1$. For $n=0$ take an empty list. Suppress the common event once when using grouped prices. The remaining marked conditions have the same low type and precede the unmarked ordinary targets. Thus the enlarged events have comparison widths $w_i$ and the event for a marked condition at 11 has width $v$. Omitting some grouped labels from the physical calculation leaves the first event and its width unchanged.

For the high and pure bounds use

```math
J=\sum_i w_i(B_{s_i}-B_0),\qquad K=vf.
```

Indeed $h_7$ is convex. On any intersection of the marked events the sum of the corresponding increments is at most the increment for their total multiplicity, which stays within the cap because $b+n\le6$. The increments therefore admit the same [complementary-event bounds](../six/events.md#high-and-pure-bounds). In their expansion each positive term with an event complement at 7 has available mass at most $U-w_i$. Bound terms also involving the complement at 11 by using the latter alone. Summing gives the same formulas with the displayed $J,K$ and cross term $Jf$.

For the [mixed intersection credit](../six/events.md#mixed-intersection-term) set $N_i=\sum_{j\ge i}s_j$. The comparison widths increase with $i$, so integration of the nested comparison intervals gives

```math
C_0\left(UB_0+\sum_i w_i(B_{N_i}-B_{N_i-s_i})\right)+B_0K .
```

Shortening the list of marks can only decrease this lower bound, even if an unmarked grouped column has the same initial interval as a marked one. Keep the singleton excess $`\gamma_5(a-1)_+`$ separately.

## Verification interface

[The evaluator](check.py) takes $1000a$ and the three caps in thousandths, and uses the counts $b,c,n$ above. It includes the singleton excess. The calling comparison handles any further reductions of length, zero measure and the sharper pure coefficient for selected mass. The [audit routine](audit.py) reconstructs the suppression budget one event at a time, expands the complements directly and integrates the nested intervals between consecutive endpoints. Both routines are called from the corresponding placement comparisons.
