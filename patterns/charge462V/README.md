# A compulsory mixed rectangle in the physical comparison

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional lemma

Under [the hypotheses of the simultaneous placements](../proper111/README.md#conditional-theorem), the physical comparison in region 1 can use the reduced coefficients below whenever 330 is marked at 11 and at least one mark is used at 7. The result also applies whenever these same marks and the rectangle of 462 are present under the cited comparison assumptions. All quantities refer to a physical fibre before sorting. The proof does not change the mixed prices.

Use the [pair formula](../rederive339/README.md#pair-loss), [intersection term](../pair555T/product.md) and [event bounds](../halves02/README.md#one-pair-and-additional-marks). Suppose 462 is present in region 1. Its binary and ternary support is then all of this region, so the complete physical list at every value of 5 has $N_{11}\ge1$ on the pair of axes 7 and 11. The following change concerns the high and pure terms only.

## Reducing the selected mass

At fixed binary and ternary coordinates let $b,c$ be compulsory sums of lengths before marking. At a point in the enlarged 5-space let $s\ge b,t\ge c$ be the full sums after marking. Write $v=\gamma_7/7$, $w=\gamma_{11}/11$ and set
```math
k(b,c)=vw\big(1-7(\delta_7-b)_+-11(\delta_{11}-c)_+\big)_+.
```
For the untruncated losses write $x=h_7(s), y=h_{11}(t)$, and for their truncated versions $X=H_7(s), Y=H_{11}(t)$. The pair maximum satisfies
```math
B\ge x+y+k(s,t).
```
Indeed, the endpoints 0 and 1 already give $x+y$ as a lower bound. In formula (2) also test the coefficient of $\gamma_7(s-\delta_7)$ at 1 for a nonnegative argument and at $w$ otherwise. Test the coefficient of $\gamma_{11}(t-\delta_{11})$ at 1 for a nonnegative argument and at $v$ otherwise. The mixed term for 462 is still $vw$. This proves the bound, since $w\gamma_7=7vw$ and $v\gamma_{11}=11vw$.

With $U=H_7(b),V=H_{11}(c)$ the intersection loss therefore satisfies
```math
\begin{aligned}
B^*&=B-Vx-Uy+UV\\[1pt]
&\ge (1-V)X+(1-U)Y+UV+k(s,t)\\[1pt]
&=X+Y-XY+(X-U)(Y-V)+k(s,t).
\end{aligned}
```
This inequality applies also with any smaller $`X',Y'`$ still at least $U,V$, since the middle line on the right is increasing in both arguments.

## A nonnegative cap on pair mass

Take the effective marks retained in the physical counts. Use [the enlarged events and marks](../halves02/README.md#one-pair-and-additional-marks). Thus $E_i$ are the successive events at 7 with multiplicity $g$ on the first and one on the rest. Use the effective multiplicity at this stage, even when the mixed prefixes group a larger number of labels. The event $L$ corresponds to 330 at 11. Enlarge the events separately even for repeated physical digits. They need no independence. Let $d_i$ and $F$ be their nonnegative increments, $D=\sum d_i$, $P=\sum d_i[E_i]$, $Q=F[L]$. The discount bounds give $U+P\le X$ and $V+Q\le Y$, and even $U+D\le 1-v$, $V+F\le1-w$. Put
```math
k_0=k(b,c),\qquad k_E=k(b+g/7,c)-k_0,\qquad k_L=k(b,c+1/11)-k_0.
```
The positive part of a sum of two increasing functions has increasing differences. Thus $k(s,t)\ge k_0+k_E[E_1]+k_L[L]$, and $k_0+k_E+k_L\le vw$. Use $\eta=1$ for $DF=0$, otherwise
```math
\eta=\min\left(1,\frac{(1-U-D)(1-V-F)-k_0-k_E-k_L}{DF}\right).
```
Its numerator is nonnegative. At any point of the enlarged 5-space trim the pair measure, if necessary, to total mass at most
```math
(1-U-P)(1-V-Q)-k_0-k_E[E_1]-k_L[L]-\eta P Q.
```
This cap is nonnegative by the choice of $\eta$. Substituting $`X'=U+P`$ and $`Y'=V+Q`$ in the preceding inequality shows it is at least $1-B^*$. Hence trimming is permitted. It preserves all marginal and joint upper bounds and forbidden sets. One still uses the original mixed bounds and prefix prices.

## The joint zero ranks

In the [rectangle insertion argument](../high389/README.md#two-low-coordinates), condition on 5 and let $`Z_*`$ be the eligible labels requiring neither 7 nor 11. Apply the argument to the normalized charge $`A\mapsto \Phi(A\cup Z_*)-\Phi(Z_*)`$, still increasing and supermodular. Use $1-U-P,1-V-Q$ on the two whole axes. Charge the constant $`\Phi(Z_*)`$ separately by the trimmed cap. This subtracts $k_0+k_E[E_1]+k_L[L]+\eta P Q$ on the joint zero ranks of 7 and 11. The coefficient there may be signed. For pure charges use the cap directly.

Write $Y_0=1-U,Z_0=1-V$ for pure charges and subtract $v,w$ respectively from these two widths for high charges. The joint coefficient in either case satisfies
```math
\begin{aligned}
 C&=(Y_0-P)(Z_0-Q)-k_0-k_E[E_1]-k_L[L]-\eta PQ\\[1pt]
 &\le T-\sum_i h_i[E_i]-h_L[L],\\[1pt]
 T&=Y_0Z_0-k_0,\qquad h_i=(Z_0-(1-\eta)F)d_i+k_E[i=1],\qquad h_L=Y_0 F+k_L.
\end{aligned}
```
Indeed $PQ\le PF$, and each $h_i,h_L$ is nonnegative even for high charges.

Write $v_5=\gamma_5/5$, $U_5=1-H_5(a)$ for compulsory length $a$ at 5, $w_i$ for the assigned widths and $J=\sum_i w_i d_i$ as in the event bounds. Let $m\le U_5$ be the selected mass at 5. Each event $E_i$ has mass at least $\min(m,w_i)$, since its actual enlarged width uses the actual individual length at 5, at least the compulsory length. Likewise $L$ has mass $\min(m,v_5)$. Therefore
```math
\int C\le Tm-\sum_i h_i\min(m,w_i)-h_L\min(m,v_5)
\le\left(TU_5-\sum_i h_iw_i-h_Lv_5\right)_+ .
```
The middle expression is convex in $m$ and the endpoints are $0,U_5$, with $U_5\ge v_5\ge w_i$. This gives the pure bound.

For high charges write $\Phi_0$ for the charge on the eligible labels prime to 5 in $`Z_*`$. Apply the integral bound to the constant $\Phi_0$ and use $`C\le T_+`$ for the difference $`\Phi(Z_*)-\Phi_0`$. The difference is nonnegative, increasing and supermodular on the other labels. The initial interval bound for this difference stops at $v_5$ and thus subtracts $`T_+v_5\Phi_0`$ from the bound in terms of actual charges. Consequently at positive ranks of 5 use the factor $`T_+`$, and at rank zero of 5 use
```math
\left(T(U_5-v_5)-\sum_i h_iw_i-h_Lv_5\right)_+.
```
Indeed $T<0$ gives zero in both expressions and otherwise one takes a final positive part of the combined coefficient of $\Phi_0$. Normalize by the ordinary rank widths when positive. If an ordinary rank-zero width vanishes, retain the earlier single discounts throughout. Other ranks at 7 or 11 are unchanged.

Relative to the [old formula](../halves02/README.md#one-pair-and-additional-marks), the deduction in the pure or three-zero coefficient before the final positive part is $k_0 X_5+k_Ew_1+k_Lv_5+\eta JF$, with $X_5=U_5$ or $U_5-v_5$ respectively and $J=\sum_i w_i d_i$.

## Other allocations of the available mass

One may first reduce any of $k_0,k_E,k_L$, then choose any $\eta\in[0,1]$ satisfying
```math
k_0+k_E+k_L+\eta DF\le (1-U-D)(1-V-F)
```
for the reduced values. For example all four terms may be scaled by the same factor. The proof above still applies. One may discard the improvement at positive ranks.

For the high charges in particular one may scale just $k_E,k_L,DF$ by any $\theta\in[0,1]$ satisfying
```math
\theta(k_E+k_L+DF)\le (1-v-U-D)(1-w-V-F)
```
and leave $k_0$ unchanged. Indeed
```math
(1-U-D)(1-V-F)\ge (1-v-U-D)(1-w-V-F)+vw
```
and $k_0\le vw$. One may then discard some of the improvement at rank zero of 5 alone. Several valid choices, including separate choices for high and pure bounds, apply simultaneously by trimming to the minimum of their caps.

## Reproduction

The first search for [the refined configuration](../closePilotV/README.md#twenty-five-comparisons) used a tentative correction for 462. Seven proposed lists failed when checked with the ordinary coefficients. The other proof uses replacements found without that correction. Here [the original weights](weights.gz) are used unchanged in both columns of the comparison. These are **the same seven positions** within the 25, so they give no additional exclusions in the count.

Use 330 as a single mark at 11. At 7, mark 70 and 210 together with effective multiplicity two if $2v\le 1$, and otherwise retain multiplicity one on the first event as in the earlier formula. Use the other retained marks singly. Keep $k_0,k_L$ and write $R=(1-U-D)(1-V-F)-k_0-k_L$. First take $\eta DF=\min(R,DF)$, setting $\eta=1$ if $DF=0$. Then replace $k_E$ by $\min(k_E,R-\eta DF)$. This is an allowed allocation by the preceding section. Apply the adjusted formula to the pure term and the high factors with rank indicators `000` and `100` in the order 5, 7, 11. Leave the mixed prefixes unchanged.

The [fast](fast.txt) and [signed](signed.txt) checks give negative ordinary and positive adjusted margins on all seven lists. There are 750 regional tests, including 161 grouped tests. The smallest adjusted lower bounds are 9,627,602,479 and 9,627,602,480 respectively in units of $10^{-15}$, both in case `013-3-6098`.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B test.py | diff -u test.txt -
python3 -B events.py | diff -u events.txt -
python3 -B cells.py | diff -u cells.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~

[Test of the pair maximum](test.py) evaluates 55,440 integer examples. [The event test](events.py) checks the two orders of allocation on 300,000 and 110,400 event patterns respectively. [The coefficient test](cells.py) independently subtracts the savings from the ordinary coefficients on 36,540 physical cells (141 distinct inputs) and 14,400 synthetic inputs. The latter exercise both reductions. These are finite cross-checks of the formulas. The general inequality follows from the proof above.
