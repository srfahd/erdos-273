# Locating 126 using the two digits in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose that 150 lies in $R_0$, that 210 lies in $R_1$, and that the digits of 70 and 210 at 5 are distinct.

**Then 126 lies in $R_1$.** This implication uses no assumptions on the locations of 180, 198, 250, 270, 280, 330, 396 or 420.

## Proof

Suppose 126 does not lie in $R_1$. Use the [transformed regions](../routes389/README.md#proof) with the [eight orientations](../halve70/README.md#eight-comparisons-per-geometry) $s,h,p$ of 40, 60 and 100 relative to 28. Write $q$ for the binary eighth and $j$ for the ternary ninth. On the two large regions $z=0,1$ use compulsory lengths $a,b,c$ on 5, 7 and 11 before marking 70 or 210.

```math
\begin{aligned}
1000a &= 200 +240[z=0]+40[q\equiv p\bmod2]+200[q\equiv s\bmod4]\\[1pt]
      &\quad +200[z=0][q\equiv h\bmod2],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z .
\end{aligned}
```

These count 10, 30, 150, 100, 40 and 60 at 5, 28 and 42 at 7, and 22 and 66 at 11. Charge 126 wherever it may occur outside region 1, omitting it only from these lower bounds. Keep the two small regions unchanged.

Apply the same [enlarged event calculation](../unionR0/README.md#proof) with the roles of the two regions exchanged for the marked targets. In region 0 mark just 70, keeping the ordinary mixed prices, and take $T=w_1(a)$ as in the [single target construction](../six/events.md#suppression-order-and-events). In region 1 mark the union of the two digits of 70 and 210. Both targets are present throughout region 1 on the binary and ternary axes, one additional condition at 7 for each of the two digits at 5. Take $U=1-H_5(a)$, $v=v_5$ and $T=\min(U,2v)$ there. Use [the mixed prices of the enlarged union](../other0100/README.md#enlarged-union-in-region-1), so the constant part of the price goes to 210 and the increment of 70 in this region is zero. Both $U$ and $T$ are independent of $j$, as required by the sorted strips.

In each region let $V=1-H_7(b)$, $Y=1-H_7(b+1/7)$ and $W=1-H_{11}(c)$. Use the pure coefficient $((U-T)V+TY)W$ and the high coefficient

$$
\max\lbrace 0,(U-v)(V-v_7)-T(V-Y)\rbrace
$$

at joint rank zero of 5 and 7 before the factor at 11. These follow from the [signed bound for short parts](../six/events.md#high-and-pure-bounds). Keep the separate factors for positive rank of either prime and apply [compression through binary depth four](../octQ0/README.md#tests-at-depth-four). No mixed intersection credit or overlap correction is used.

## Verification

The [verifier](check.py) uses the [two-digit price implementation](../unionR1L/check.py) for region 1, retaining the price of 70 in region 0. The [audit](audit.txt) checks 251,776 residue projections and 17,460 physical cells with multiplicity, including the sorted strips. The eight orientations use 530 regional tests, 733 shape inequalities, 1,441 increment inequalities and 814 slope records. The minimum normalized floors in units of $10^{-15}$ are 53760386556 in the [fast replay](fast.txt) and 53760386561 in the [signed replay](signed.txt), both in `101`. All are positive, contradicting the nonpositive comparison required for a cover.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
