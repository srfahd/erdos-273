# Several enlarged events and the joint correction

Fix a physical binary and ternary cell in one of the two large regions. This note uses the [enlarged event construction](../q0180/enlargement.md) and the [intersection lemma](../pair555T/product.md) together. The labels 70 and, in region 1, 210 are compulsory throughout the test and share their digit at 5. Their number is $g=1+z$. At the physical cell let $p$ indicate a marked active target at 7 from 420 and $r$ a marked active target at 11 from 330. No relation between the digits at 5 of the three events is required.

Write $a,b,c$ for compulsory individual lengths on the respective axes 5, 7 and 11 before these extra targets. We require $b\le6/7$ and $c+r/11\le10/11$. Let $\gamma_i=1/(1-\delta_i)$, $v_i=\gamma_i/i$, $\alpha_i=1-v_i$, and write

```math
h_i(s)=\gamma_i(s-\delta_i)_+,\quad H_i(s)=\min(\alpha_i,h_i(s)),\quad
v=v_5,\quad U=1-H_5(a),\quad B_j=h_7(b+j/7),\quad C=h_{11}(c).
```

For $i\ge1$ put

```math
\lambda=4/25,\qquad
w_i(s)=v-\gamma_5\min\big(\lambda,(\delta_5-s-(i-1)\lambda)_+\big),\qquad w_i=w_i(a).
```

## Suppression order and events

Use [grouped prices](../group420/README.md#grouping-the-targets) for $g=2$ if $2v_7\le1$. Use ordinary prices otherwise. In the full physical list with actual individual length $A\ge a$ at 5, suppress the group first and then the extra target at 7 when marked. Their event capacities are $w_1(A)$ and $w_2(A)$. For ordinary prices suppress the $g$ targets at the common digit first, followed by any marked extra target at 7. The corresponding bounds are $w_1(A),\ldots,w_{g+p}(A)$. The order of ordinary suppressions does not affect the price because they all have the same low type. The event at 11 is never suppressed and has upper mass $v$.

As in the [singleton construction](../rederive339/README.md#singleton-loss-and-spare-capacity), the selected mass $`m=\min(1,\gamma_5(1-A)_+)`$ satisfies $m\le U$. Suppressions of the same physical digit use the strongest constraint on its mass. Enlarge the common event to an event $E$ of mass $\min(m,w_1(A))$ containing the original digit. Enlarge the marked extra target at 7 to an event $F$ of mass $\min(m,w_{g+1}(A))$ for ordinary prices and $\min(m,w_2(A))$ for grouped prices. Likewise enlarge the marked target at 11 to an event $L$ of mass $\min(m,v)$. Auxiliary uniform variables can split atoms. All of these choices are simultaneous and preserve the original cylinder bounds. We may choose the whole space for an unmarked event as its coefficient below is then zero. We have

```math
\mu(E^c)\le U-w_1,\qquad
\mu(F^c)\le U-w_2,\qquad
\mu(L^c)\le U-v .
```

Impose the extra individual restrictions throughout the corresponding enlarged events. The conditional measures avoiding all these restrictions still avoid every original class considered here. Marginal and joint density bounds are preserved on averaging out the auxiliary variables. For ordinary prices, treating the $g$ events as separate in the initial interval upper bound is valid even though the actual enlarged events coincide. Each has mass at most its own assigned capacity. Only the full physical list uses this construction. The original algebraic mixed upper bounds on sublists are unchanged.

## Mixed intersection term

Use the [local product argument](../pair555T/product.md#local-bound) on the modified list. At a point of the enlarged 5-space let $s,t$ be the individual lengths on 7 and 11 respectively. If the original pair loss function there is $P$, the smaller upper bound

```math
P^*=P-Ch_7(s)-B_0 h_{11}(t)+B_0 C
```

is increasing and supermodular in the varying inputs since $B_0\le\alpha_7$ and $C\le\alpha_{11}$. Both the product construction and the usual flow permit enlarging the separate deletions on each axis to the full individual sums capped at one. Thus the same measure may be used for the high and pure bounds below.

Compare the two upper bounds on their **comparison intervals** of total length $U$. The targets at 7 have the assigned comparison lengths, even if they coincide physically. The additional condition at 11 occurs on length $v$. Since $w_i(A)\ge w_i$, the reduction is at least

```math
C(UB_0+D)+B_0vf,\qquad f=h_{11}(c+r/11)-C.
```

For grouped prices use

```math
D=w_1(B_{g+p}-B_0)+(w_2-w_1)(B_p-B_0).
```

For ordinary prices the comparison intervals have increasing lengths. All $g+p$ marked targets occur on the shortest interval, then one less on each successive difference of intervals. This gives

```math
D=\sum_{i=1}^{g+p}w_i(B_{g+p-i+1}-B_{g+p-i}).
```

Other active conditions can only increase the saving. In these mixed formulas use the **untruncated** $h_i$, including when the individual sum exceeds one. If $a>1$ add the separate singleton credit $\gamma_5(a-1)$ as in [the excess comparison](../rows180/README.md#the-physical-lengths). Indeed the singleton bound alone exceeds one by at least this much, and the remaining comparison with $P^*$ is nonnegative. Subtract the physical credit from the full-list bound before any further compression. Only the original mixed upper price is then sorted and telescoped.

## High and pure bounds

Put

```math
d=H_7(b+g/7)-B_0,\qquad
e=p\min(B_1-B_0,\alpha_7-B_0-d),\qquad J=w_1d+w_2e.
```

These increments are nonnegative and $d+e\le\alpha_7-B_0$. The 7-discount is at least $B_0+d[E]+e[F]$. On the intersection use convexity of $h_7$ before truncation and the displayed cap on the sum. When the group alone reaches the cap the second increment is zero. At 11 the discount is at least $C+f[L]$.

Write $Y=\alpha_7-B_0$ and $Z=\alpha_{11}-C$. At ranks zero of 7 and 11 the product of the available widths is bounded above by

```math
\big(Y-d-e+d[E^c]+e[F^c]\big)\big(Z-f+f[L^c]\big).
```

All terms of this expansion are nonnegative. For a positive rank at either prime use instead the usual positive-rank length, set the corresponding increments to zero, and retain the other factor. For pure charges use $Y=1-B_0$ and $Z=1-C$. Apply the [rectangle insertion argument](../high389/README.md#two-low-coordinates) conditionally on the coordinate at 5 for high charges.

After expansion, terms supported on an intersection with $L^c$ may be bounded using $L^c$ alone. The four terms with coefficients $(Y-d-e)(Z-f),d(Z-f),e(Z-f),Yf$ therefore use total mass bounds at 5 of $U,U-w_1,U-w_2,U-v$ respectively. Positive-depth cylinder bounds at 5 are unchanged on each part.

For high charges a part with mass bound $M<v$ needs care. At fixed other ranks let $\Phi(s)$ be the increasing-label functional evaluated on the usual initial intervals at 5, and $\Phi_0$ its value with only labels prime to 5. Initial intervals restricted to $[0,M]$ are valid since each event has at most its usual mass and at most $M$. As $\Phi(s)\ge\Phi_0$ and equality holds for $s>v$,

```math
\int_0^M\Phi(s)\,ds\le\int_0^v\Phi(s)\,ds+(M-v)\Phi_0.
```

Combine these bounds **before** clipping the total coefficient at zero. For positive indicators at 5 the ordinary bound remains unchanged. For indicator zero at 5 write $X=U-v$. The combined coefficient is at most

```math
\max\big(0,XYZ-JZ-vfY+Jf\big).
```

Use the substitutions above for any positive indicator at 7 or 11 and divide by the ordinary rank widths when expressing this as a relative factor. If any ordinary rank-zero width vanishes one may discard all joint savings and keep the three single discounts. For pure charges the same formula holds with $X=U$ and the pure values of $Y,Z$. The untruncated result is already nonnegative for pure charges. No change to the mixed price or to the reference law is required.
