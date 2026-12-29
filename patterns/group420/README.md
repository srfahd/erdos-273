# Three simultaneous restrictions at the common digit in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively.

**If 420 lies in $R_1$, its residue differs from the residue of 28 modulo 4.**

Assume instead that 420 lies in $R_1$ in the same half as 28 modulo 4. By [the common digit theorem](../endY0420/README.md), 70, 210 and 420 all use one digit $G$ at 5. Their three digits at 7 are distinct. We show that the extra restrictions at this single digit make a cover impossible.

## Coordinates and widths

Use [orientation 111](../side555T/README.md) with $z=0,1$ denoting a large region, $q$ its binary eighth and $j$ its ternary ninth. In transformed coordinates 420 is at 4 modulo 12. This is its complete mixed address since $\gcd(144,420)=12$. Use [case F](../caseB555T/README.md#joint-width-at-5-and-7) with [250 odd](../finishA555T/README.md) and [126 in region 1](../need126L/README.md). Leave the choices at 198, 270, 330, 336, 378 and 396 free. Count 126 on the first third of region 1.

The compulsory individual lengths $a,b,c$ at 5, 7 and 11 are given by

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

For caps $\delta_p$ write $\gamma_p=1/(1-\delta_p)$ and $`H_p(x)=\min(1-\gamma_p/p,\gamma_p(x-\delta_p)_+)`$. The number of additional individual requirements at 7 on $G$ is $n=1+z+z[q\text{ even}]$. In particular 420 contributes in region 1 on each even eighth. Off $G$ at most $`d_*=2+z[q\text{ even}]-[q\bmod4=1]`$ digits at 5 remain available by case F. Thus the [split-measure argument](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds) gives the correction

$$
J=\big(1-H_5(a)-d_*\gamma_5/5\big)_+
\big(H_7(b+n/7)-H_7(b)\big).
$$

Use it in the high and pure bounds before sorting by the [ninth comparison](../ninth555T/README.md#compression-and-verification). Here $7b+n\le6$. No quarter refinement from 100 or mixed intersection credit is used. Keep the ordinary unlisted and small-region comparisons.

## Grouping the targets

We extend the [two-target argument](../join210/README.md#suppressing-two-targets-with-a-common-digit). In a test on which $g=2$ or $3$ targets of low type $5\cdot7$ occur throughout the binary and ternary coordinates and have a common digit at 5, suppose

$$
g\gamma_7/7\le1 .
$$

Treat these $g$ compulsory labels as a single event. For each physical list of optional labels, let $A$ be the sum of its singleton lengths at 5 and $C$ the number of its ordinary targets of low type $5\cdot7$. Put $\lambda=4/25$ and $`t=(\delta_5-A)_+/\lambda`$. During [singleton suppression](../rederive339/README.md#singleton-loss-and-spare-capacity) first spend $\gamma_5\lambda\min(1,t)$ on the common digit. Use any remaining budget on the $C$ other targets one at a time, by at most $\gamma_5\lambda$ each. These are upper mass reductions. The total is at most the available spare capacity when $A<\delta_5$, and repeated reductions on a digit require only the strongest individual restriction. If $A\ge\delta_5$ there is no reduction. This uses the actual singleton list at each step, including on prefixes.

The upper mass of the grouped event stays at least $\gamma_5/25$. Its $g$ targets are therefore included throughout ranks at least two of the [initial interval comparison](../rederive339/README.md#compression-and-one-hand-calculation). Grouping preserves increasing differences because the event adds $g$ copies of the same type together. Let $f(x)$ interpolate the [pair loss](../rederive339/README.md#pair-loss) at integer counts of the target at rank one, with all other pair inputs there fixed. The rank-one integral divided by its width $\gamma_5\lambda$ is

```math
F(C,t)=
\begin{cases}
(1-t)f(C+g)+t f(C),&0\le t\le1,\\[1pt]
f((C+1-t)_+),&t\ge1.
\end{cases}
```

In the first case only the common interval is shortened. In the second the common interval has disappeared from rank one. The other targets now have the ordinary interpolated count.

### Increasing differences in the optional labels

For fixed $t$, each expression is increasing and convex in $C$. Its increments in other pair inputs are nondecreasing in $C$ and in each other by the pair loss property. Interpolation preserves these inequalities. Increments in $C$ or other pair inputs are also nondecreasing as $A$ increases. Indeed the interpolated count first rises, then the weight shifts from $f(C)$ to $f(C+g)$. The expressions agree at $t=1$.

It remains to check convexity in $A$ of

$$
\gamma_5(A-\delta_5)_+ + \gamma_5\lambda F(C,t).
$$

For $t>1$ this follows from increasing convex interpolation. When $t$ falls to 1 the slope in units of $\gamma_5$ changes from at most $f(C)-f(C-1)$ for $C\ge1$, or zero for $C=0$, to $f(C+g)-f(C)$. This is an upward or zero jump by convexity. At $t=0$ the slope becomes one. The preceding slope is at most $g\gamma_7/7\le1$ by the pair loss formula. The other ranks have the usual nonnegative widths. This proves monotonicity and increasing differences for the charge on optional labels at every fixed rank-zero discount.

Apply [discount sorting](../loss0100/README.md#sorting-the-discount) to the unchanged term at rank zero and telescope the optional labels in their stored relative order. Charge the constant to 70 and zero to the other grouped labels. This is valid since the grouped labels are compulsory throughout the test.

## Verification

The [verifier](check.py) uses the [grouped calculation](bundle.py) in 21 region-1 tests. In the four tests on the half of 28 use all three targets. They have $1000\delta_5=368$ and $1000\delta_7=286$ or $327$. In the other 17 tests use the pair 70 and 210. The verifier checks the cap condition and the presence of every grouped label in every positive-mass compressed cell. All other tests have ordinary prices.

The [audit](audit.txt) recomputes the physical widths and the 2,068 prices in the four triple tests independently. For each compressed cell and each prefix it spends the available capacity on intervals of explicit lengths, integrates the pair loss on the intervals between their successive endpoints and takes the difference of consecutive prefix totals.

The file contains 106 tests, 114 shape constraints, 152 increment inequalities and 98 signed coefficients. The normalized floor is **120362960147** in units of $10^{-15}$ in both the [fast](fast.txt) and [signed](signed.txt) calculations. This contradicts the nonpositive comparison required for a cover and proves the theorem.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
