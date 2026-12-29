# Locating 126 and 150 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **If 210 lies in $R_0$, then 126 lies in $R_1$ and 150 lies in $R_0$.** Each has a private point. The conclusion applies to all [35 geometries](../loss0100/README.md#geometry).

## Two comparisons

Keep the target at 70 in both large regions and the one at 210 in region 0. No relation at 5 or 7 is assumed. The transformed residue of 210 modulo 6 is 0. Compare with the following separate hypotheses.

* **O**. The class at 126 is absent or outside $R_1$. Allow every projected residue except 4 modulo 6, with a free admissible choice if absent. Leave 150 free.
* **P**. The class at 150 lies in $R_1$. Its transformed residue is 4 modulo 6. Leave 126 free.

Use [the eight orientations](../even210/README.md#physical-lengths) of 40, 60 and 100 relative to 28, indexed by $s,h,p$. For binary eighth $q$ and large region $z$ take

```math
\begin{aligned}
1000a &= 200+200[z=0]+40[q\bmod 2=p]+200[q\bmod 4=s]\\[1pt]
&\qquad+200[z=0][q\bmod 2=h]+40z[\mathrm{P}],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z .
\end{aligned}
```

These are the compulsory individual lengths before marking the two targets. With [the event notation](../six/events.md#suppression-order-and-events) set $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$ and $d=H_7(b+1/7)-H_7(b)$. Region 1 uses the [single target](../even210/README.md#a-single-marked-event). In region 0 suppress 70 first and 210 second among targets of their type. Use [the two ordinary events](../twoWeak/README.md#two-ordinary-targets) with this order. The extra conditions can both be imposed on the overlap, including when both events mark the same digit at 5. Here $7b\le1$ in region 0, so no truncation occurs at $b+2/7$. Convexity permits the additive deduction $2d$ there.

In particular $V-v_7-2d\ge0$ in region 0. Indeed if $d>0$ then $\delta_7<2/7$, so $v_7<1/5$, $V\ge1-v_7$ and $d\le v_7$. Put

```math
J=\big(w_1(a)+(1-z)w_2(a)\big)d.
```

The pure coefficient is $(UV-J)W$. For joint rank zero at 5 and 7 take width $V-v_7-(2-z)d$ everywhere and one strip of width $d$ off each event. Use the [signed bound for short parts](../six/events.md#high-and-pure-bounds) before clipping. The coefficient at these two ranks before the factor at 11 is

```math
\max\big(0,(U-v_5)(V-v_7)-J\big).
```

Keep separate discounts for a positive rank at either prime or a vanishing reference width. These data are constant in the ternary coordinate. Use [the same compression](../even210/README.md#a-single-marked-event) and the actual diagrams, test masses and prices. Apply ordinary mixed prices, without grouping, intersection credit or overlap correction. Each free label is maximized over its allowed positions after combining its charges from the weighted tests.

Both comparisons contradict the necessary nonpositive bound. O excludes a missing or mislocated 126. Deleting a redundant 126 would preserve the hypotheses, so its private point is necessary and its digit at 7 differs from that of 42. P excludes 150 in $R_1$. The [separate parity theorem for 150](../odd150all/README.md) supplies its necessity and rules out the other positions except $R_0$.

## Verification

The [verifier](check.py) uses 560 comparisons and 23,514 regional tests per mode. Both integer methods give a minimum normalized floor of 1,685,884,012 units of $10^{-15}$ in `333T-P111`. The [audit](audit.txt) checks the projected addresses, physical factors, sorted high and pure bounds and both margin tables. Each gzip file holds the sixteen weight lists for one geometry. The case name is the letter followed by the orientation bits.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
