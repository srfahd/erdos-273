# Locating 420 by the four possible digits of 330

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively.

**The class at 420 has a private point in $R_0$ and agrees with 28 modulo 4.**

By [the private point at 420](../twins555T/README.md) and [its odd residue](../odd420T/README.md), it lies in one of these two progressions. A class in the third odd progression would be contained in 6. In $R_0$ the [required half](../even420R0/README.md) is already known. Suppose that 420 lies in $R_1$. It then [agrees with 60 modulo 4](../group420/README.md).

## Six comparisons

Use the [five different digits modulo 5](../gtzero/README.md) of 10, 30, 40, 70 and 100. Write $A$ for the common digit of 30 and 60, $B$ for that of 40, $G$ for the common digit of 70, 210 and 420, and $X$ for that of 100. By [the location result at 330](../at330T/README.md), 198, 330 and 396 lie in $R_1$. In particular 330 has a private point and cannot use the digit of 10 since $10\mid330$.

The files `G`, `A` and `B` treat the corresponding digits of 330. If 330 uses $X$, also distinguish the quarter of 88. In [the same coordinates](../at330T/README.md#proof) let $q$ denote the binary eighth and $j$ the ternary ninth within a large region $z=0,1$. Take 112 on eighth 0 and 40 on quarter 1. The quarter $e$ of 88 is 0, 2 or 3 since 88 differs from 40 modulo 8. This gives files `X0`, `X2` and `X3`. For the other three files keep 88 anywhere on the large parity. Use 270 on the first ninth of region 0 and 126 on the first third of region 1.

### Physical lengths and widths

Take the compulsory individual lengths $a,b,c$ at 5, 7 and 11 given by

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\\[1pt]
11c&=1+z+[X][q\bmod4=e].
\end{aligned}
```

Here $[X]$ indicates the last three files. The lengths omit 198, 330 and 396. On $G$ there are $n=1+z+z[q\text{ odd}]$ additional individual conditions at 7. Use the same [joint correction](../group420/README.md#coordinates-and-widths) with this $n$, replacing the outside digit count by

$$
d_*=2+z[q\text{ even}]-[q\bmod4=1]-[q\bmod4=3]/5 .
$$

Indeed on quarter 3 the digit at 100 loses one child modulo 25 outside $G$ and outside the digits of 10 and 30 or 60. This is precisely the [NG correction](../caseB555T/README.md#joint-width-at-5-and-7). Retain the capped discount at 5 even on the first ninth of region 0. Keep the high, pure, unlisted and small-region comparisons of the preceding tests. There is no separate mixed intersection credit.

### Simultaneous conditions at 7 and 11

For mixed prices use [the common digit argument](../group420/README.md#grouping-the-targets) with the following extension. Let $g=2$ or $3$ targets at 7 and $h=0$ or $1$ conditions at 11 be active on the same digit at 5 throughout the test. The additional condition when $h=1$ comes from 330 in file `G`. Require

$$
g\gamma_7/7+h\gamma_{11}/11\le1,\qquad
\gamma_p=1/(1-\delta_p).
$$

Write $f(u,v)$ for the pair loss at rank one of 5 with $u$ additional individual requirements at 7 and $v$ at 11, of lengths $1/7$ and $1/11$, respectively. Interpolate linearly in the first argument between integer counts. Hold the other pair inputs fixed. For the current optional list let $`a'`$ be its total singleton length at 5, $C$ its number of ordinary targets at 7 and $`t=(\delta_5-a')_+/(4/25)`$. Spend spare capacity on the shared digit first. The rank-one integral divided by its width $\gamma_5(4/25)$ becomes

```math
\begin{cases}
(1-t)f(C+g,h)+t f(C,0),&0\le t\le1,\\[1pt]
f((C+1-t)_+,0),&t\ge1 .
\end{cases}
```

This follows by shortening a single interval carrying all $g+h$ restrictions, then using any remaining capacity on ordinary targets. The group is present throughout ranks at least two. The [increasing differences argument](../group420/README.md#increasing-differences-in-the-optional-labels) still applies. In the first line the shift in weight is now towards a vector greater in both coordinates, so all increments in optional pair inputs are nondecreasing as $`a'`$ grows. At $t=1$ the new slope in units of $\gamma_5$ is $f(C+g,h)-f(C,0)$, at least the preceding slope by monotonicity and convexity in the first coordinate. At $t=0$ the same difference is at most one by the displayed cap condition and the [pair loss formula](../rederive339/README.md#pair-loss). Thus adding the usual singleton loss again makes the total convex in $`a'`$. Telescope the optional list after compression, charging the group constant to 70.

Use these groups only in region 1. Start with 70 and 210, including 420 when the test lies wholly on odd eighths. In `G` also include 330 if the cap condition permits. If the condition fails even without 330, drop 420 from the group if present and repeat. If no group qualifies, use ordinary prices. All ungrouped labels remain in the optional list except for the omissions below.

### Omissions and shorter intervals

In `A` omit 330 in every test contained in the odd half of region 1. The active 60 there covers 330. In `B` omit 330 in tests contained in quarter 1 of region 1, where 40 covers it. In each case set the final price of 330 to zero, retaining all other increments by [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). No part of 330 is needed in the physical lengths or in the group. For tests straddling a boundary retain the whole charge.

In each `X` file, use a different mixed calculation in tests contained in the odd half of region 1 when the following condition holds. The stored order starts with 10, 250, 100, 60 and also 40 if the test lies in quarter 1. Require that their individual lengths sum to at least $\delta_5$. These labels are compulsory throughout the test. There is then no spare capacity on the physical list or on any compressed prefix containing a pair input. Use ordinary prices with the following [shorter interval](../stripG/README.md#the-change-in-mixed-prices), without grouping in these tests.

The singleton at 100 excludes one of the five children of $X$ modulo 25. Thus 330 has upper mass $4\gamma_5/25$ in the initial interval comparison at 5. This shortens its ordinary interval by $\gamma_5/25$, exactly one quarter of rank one. On the other three quarters of rank one and on all deeper ranks it is unchanged. At rank one every other input is constant across the strip since no suppression is needed. The price vector is therefore the mean with weights $3/4,1/4$ of the ordinary vector and the vector obtained by raising the exponent of 5 for 330 from one to two. The latter keeps 330 on ranks at least two and omits it on rank one. Both vectors have the identical rank-zero discount and the same order. No change is made to the actual address of 330. Rounding each term upwards preserves the comparison.

## Verification

The [verifier](check.py) uses the [grouped pair calculation](combined.py). The [audit](audit.txt) enumerates 5,760 nominal choices, checks all 544 address projections per file and reconstructs 12,168 physical entries. It also checks the grouping conditions, the omitted supports and the compulsory prefixes in the shortened tests.

Across the six files there are 882 regional tests. Of these 154 use a group, including 31 with 330. There are 23 omissions and 24 shortened tests. The smallest normalized floor, in `G`, is **409424510** in the [fast](fast.txt) calculation and **409424511** in the [signed](signed.txt) calculation, in units of $10^{-15}$. Every floor is positive. Since a cover requires a nonpositive comparison, all four possible digits of 330 are excluded under the assumption $420\in R_1$. This proves the theorem.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
