# The digit of 100 when 420 is in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. Let $G$ denote the [common digit of 70, 210 and 420 modulo 5](../endY0420/README.md).

**If 420 lies in $R_1$, then 100 differs from $G$ modulo 5.**

## Proof

Suppose 420 lies in $R_1$ and 100 uses $G$. Then 420 [agrees with 60 modulo 4](../group420/README.md). Put [112 on eighth 0](../opp420/README.md), 40 on quarter 1, [270 on the first ninth of region 0](../target270T/README.md) and 126 on the first third of region 1. The physical lengths for a large region $z$, eighth $q$ and ninth $j$ are

```math
\begin{aligned}
L=1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

There are $n=1+z+z[q\text{ odd}]$ targets at 7 on $G$. Keep the [joint widths and the grouped prices](../group420/README.md#grouping-the-targets) with this count and these lengths. The bound $7b+n\le6$ holds throughout. The discount at 5 uses the usual cap at 800 in thousandths. No placement of 198, 330, 396 or the quarter of 88 is assumed.

### Shortening a group

The [shortening from 100](../caseB555T/README.md#mixed-prices-in-gt) also works with the grouped construction. Write $d=1000\delta_5$, $v=200/(1000-d)$ and $\eta=40/(1000-d)$. Take an odd $q$ where $L\ge d$. On the full physical list the singleton length is at least $a$, so the spare capacity parameter $t$ in the grouped construction is zero. This includes equality at the cap.

The singleton at 100 forbids one child of $G$ modulo 25. Thus the available mass of the digit is at most $v-\eta$. In the initial interval comparison shorten the entire group to that length. Any other active targets on the same digit among the $n$ may be shortened with it. If ordinary prices are used, shorten the $n$ individual intervals. This changes only exact rank one, since $v-\eta\ge v/5$. On the strip removed, all $n$ targets were formerly present and are now absent. The compulsory length at 7 independent of 5 is at least $b$. By increasing differences of the [pair loss](../rederive339/README.md#pair-loss), keeping just that length gives the following lower bound on the reduction,

$$
\eta\big(h_7(b+n/7)-h_7(b)\big),\qquad
h_7(x)=\max\lbrace 0,(x-\delta_7)/(1-\delta_7)\rbrace.
$$

Apply this credit on the full physical list before compression. Telescope the original grouped upper bound on the optional labels. There is no assumption of zero spare capacity on its prefixes. The ordinary discount at rank zero of 5 and the joint high and pure bounds are unchanged. Take no other mixed credit.

### Verification

The [audit](audit.txt) checks all 544 address projections, the width computation and the initial charges on the grouped events. Among 3,240 physical entries, 594 have positive credit, including 72 at equality $L=d$. All positive credits here arise in region 1, on tests where all three targets are grouped.

The [verifier](check.py) uses 169 tests, including 23 with two grouped labels and 25 with three. Weight the physical credit as in [case F](../caseB555T/README.md#verification), rounding the normalized sum down separately. In units of $10^{-15}$ the [fast](fast.txt) and [signed](signed.txt) base floors are −245415709335 and −245415709334. Adding 283209999267 gives **37794289932** and **37794289933**. Both are positive, contradicting the nonpositive comparison required for a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
