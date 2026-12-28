# Locating the digit of 420 opposite the half of 28

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or even, in geometry `333T` or `555T`. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. In both [`333T`](../join210/README.md) and [`555T`](../join210/555T/README.md) the classes at 70 and 210 have a common digit $G$ modulo 5 and distinct digits modulo 7. The digit $G$ differs from those of 10 and 30.

**The class at 420 has a private point. If it lies in $R_1$ in the half modulo 4 opposite 28, its digit modulo 5 is $G$, and its digit modulo 7 differs from those of 42, 70 and 210.**

We exclude 420 in the indicated position with a digit $D$ modulo 5 outside both $G$ and the digit of 10. This also excludes an absent or redundant 420, since we could then insert it in the excluded position. The insertion leaves all six destinations defining the geometry unchanged. A class at 420 in that position with the digit of 10 would be redundant too. Finally, with digit $G$, agreement modulo 7 with 42, 70 or 210 would imply containment in the corresponding class.

## Physical comparison

Use the [fourteen orientations and placements](../join210/README.md#omission-in-one-region), including both splits by 198 and all choices of 180 and 240. In each geometry there are 256 assignments before normalization. The large regions use the same quarters $q$, ninths $y$ and [lengths](../digit210/README.md#the-physical-lengths) $a,b,c$ at 5, 7 and 11. Keep the 88 thousandths of excess in `1110`. The transformed quarter of 420 is unrestricted within the odd half of $q$ in region 1. Its binary depth is two, so it meets that whole half. In these comparisons charge 70 in both regions.

Write $\gamma_p=1/(1-\delta_p)$ for the density bound at prime $p$. Use the [simultaneous discounts](../strong250/README.md#three-discounts-at-once) $H_5,H_7,H_{11}$ evaluated at $a,b,c$. In particular

```math
 H_p(x)=\min(1-\gamma_p/p,\gamma_p(x-\delta_p)_+).
```

Put $v=\gamma_5/5$, $U=1-H_5$ and $\Delta_i=H_7(b+i/7)-H_7(b+(i-1)/7)$. In the [high and pure formulas](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds) take the following discounts $B$.

| Location | Discount |
|---|---|
| Region 0 | $\Delta_1(U-2v)_+$ |
| Region 1 in the half of 28 | $(\Delta_1+\Delta_2)(U-3v)_+$ |
| Region 1 in the half of 420 | $`\Delta_1(U-2v)_+ + \Delta_2(U-3v)_+`$ |

Indeed on $G$ one additional requirement at 7 is active in region 0 and two in region 1. In region 0 both 10 and 30 exclude distinct digits outside $G$, leaving mass outside $G$ at most $2v$. In region 1 only 10 is used in this argument, leaving at most $3v$ outside $G$. On the half of 420 there is also a single requirement at 7 on the second digit $D$. Thus the width at rank zero of 7 can be split into its minimum everywhere, a layer of width $\Delta_2$ off $G$ and a layer of width $\Delta_1$ outside both digits. The mass in this last set is at most $2v$ since 10 excludes a third digit. Apply the initial interval comparison at 5 to each layer separately. The whole-axis bounds $\min(U,2v)$ and $\min(U,3v)$ are at least $v$, so only the rank-zero term of 5 changes. Form the products before sorting the same binary and ternary bands as in the previous comparisons.

## Two nested events in the mixed prices

Use the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) in region 1 for $1000\delta_7\le714$ and ordinary mixed prices elsewhere, with one refinement below. For the mixed discount at 5 use $H=H_5(a)$, except that in region 1 with 270 fixed there, use $H=H_5(\min(a,3/5))$. In particular whenever $\delta_5\le3/5$ in region 1 we have $0\le H\le1-2v$. This follows also when 270 is unassigned since the compulsory sum then does not count it. For unlisted groups prime to 5 use the least such discount in the test.

Refine the double event only on tests **entirely in the half of 420 in region 1**, with $\delta_5\le3/5$ and $1000\delta_7\le714$. Both 70 and 210 are active on digit $G$ and 420 is active on digit $D$. At 7 each contributes an individual length $1/7$. The [pair loss](../rederive339/README.md#pair-loss) depends only on these lengths. Use one target on the union of the two digits and a second target on $G$ alone.

Let $A$ be the current sum of singleton lengths in a prefix of optional labels and $n$ the number of other targets of type $5\cdot7$. Put

```math
 \lambda=4/25,\qquad w=\gamma_5\lambda,\qquad L=(\delta_5-A)_+/\lambda,\qquad s=w\min(1,L).
```

Spend the first $s$ of spare capacity on $G$, then spend any remainder on the other targets in the [usual way](../rederive339/README.md#singleton-loss-and-spare-capacity). As before, only the strongest restriction per digit is needed. The loss of capacity from all reductions is at most $\gamma_5(\delta_5-A)_+$ and hence permitted. The union now has upper mass $2v-s$, and $G$ has upper mass $v-s$. These bounds apply even if an optional label uses a compulsory digit.

Insert the nested events as initial intervals. Each has mass at least $\gamma_5/25$, so all ranks at least two of 5 include both targets. The union covers every positive rank and extends by $v-s$ into rank zero. Let $C,C^+$ be the pair loss from the labels prime to 5, without and with one extra target respectively. The rank-zero term becomes

```math
 (1-H-2v+s)C+(v-s)C^+ .
```

Here the full physical discount is used on the complete list. In the proof of increasing differences it is treated as a fixed coefficient on sublists. Both coefficients are nonnegative. At rank one let $f$ interpolate the pair loss in the number of targets. The rank-one charge is

```math
 w f\big(1+(n+1-L)_+\big).
```

For $L\le1$ the second target occurs on a fraction $1-L$ of this rank, with all other targets present. For $L>1$ it is absent from rank one and further suppression affects the $n$ ordinary targets. The union target remains throughout rank one.

### Why these charges have increasing differences

At fixed $A$ use the ordinary argument for the rank-one charge with $f(1+x)$, and the two nonnegative coefficients at rank zero. When $A$ increases, the interpolated count increases weakly, as do the increments in $n$ and in each other pair input. At rank zero the coefficient on $C^+$ increases and that on $C$ decreases by the same amount, so the pair increments again increase weakly.

For convexity in $A$, add the singleton loss $\gamma_5(A-\delta_5)_+$. While $L>1$ the rank-zero term is constant and the rank-one term is convex. As $A$ rises through the transition at $L=1$, its slope can only jump upwards. The new slope divided by $\gamma_5$ is

```math
 C^+-C+f(n+2)-f(n+1).
```

This is bounded by $2\gamma_7/7\le1$. Thus the change to slope one in these units at $L=0$ is also valid. The other ranks are unchanged. This proves increasing differences for all optional labels. Only the term $-HC$ involves the varying discount, so the [same sorting argument](../loss0100/README.md#sorting-the-discount) applies with maximum discount $1-2v$ on the refined tests. Telescope the optional labels in their stored order and put the constant from the three compulsory labels on 70. All three are present throughout each refined test.

## Simultaneous projections of private points

Assume now that the original 420 lies in one of the large regions. Take a common period divisible by all moduli and all powers used by the tests. Let $\xi=(x_2,x_3,x_5)$ denote its three indicated prime-power coordinates, including all their digits. Write $x_7=y+7t$ with $0\le y<7$. Use normalized counting measure on the full product. Let $S$ be the support of 420 with the 7-coordinate forgotten. This is a class modulo 60, of measure $1/60$.

**At least the following fractions of $(\xi,t)$ with $\xi\in S$ admit a private point of 420 with those coordinates. If the digit of 420 modulo 5 is $G$, the same pairs also admit a private point of 70, and of 210 as well in region 1.** The higher-prime coordinates of the witnesses may differ, as may the first digit modulo 7. The entries are rounded down in parts per million.

| Region | Half relative to 28 | `333T` | `555T` |
|---|---|---:|---:|
| 0 | Same | 20461 | 94811 |
| 0 | Other | 21787 | 101695 |
| 1 | Same | 21299 | 98721 |
| 1 | Other | 20461 | 94811 |

### A comparison with exceptions

Retain the assignments and bounds for the original cover. Move 420 to the excluded location with digit $D$ and allow the resulting family to have uncovered points. Let $X$ be any set of $(\xi,x_7)$ whose cylinder contains all those points. In each [test inequality](../rederive339/README.md#2-a-test-and-its-loss-inequality) add the mass of this exceptional cylinder on the domain of the test to the right side. This is the same union bound, since all points outside the cylinder are covered. The exceptional term is at most the uniform measure of the restricted cylinder times $\gamma_5\gamma_7$. Indeed the binary and ternary coordinates start with restricted uniform measure, the singleton has density at most $\gamma_5$, the conditional row marginal at 7 has density at most $\gamma_7$, and the subsequent primes preserve those marginals. The high labels and their common reference estimates have not changed. No necessary condition for ordinary covers is applied to the modified family.

Take $X$ supported over $S$. Let $z,h$ be the region and binary half of the original 420. Normalize the `p` weights $w_i$ of the certificate to sum to one. Write $m$ for the floor in the replay times $10^{-15}$. Every exceptional point contributes to tests only in its region and in domains containing its quarter. Hence

```math
 m\le B\mu(X),\qquad B=\max_{q\in\{h,h+2\}} \sum_{i:\,z_i=z,\ q\equiv u_i\bmod 2^{l_i-1}}w_i\gamma_{5,i}\gamma_{7,i}.
```

Taking $X$ to be the projection of all original private points of 420 gives the first assertion. Indeed $420\mu(X)$ equals the conditional fraction in question, since the first digit $y$ for a witness is prescribed. The [calculation](density.py) minimizes $420m/B$ over the orientations using exact fractions.

### Redistributing forbidden rows

Suppose 420 has digit $G$. On $S$ the earlier targets are 70 in region 0, and 70 and 210 in region 1. Let $k$ count these targets. Together with 420 their first digits at 7 are pairwise distinct since otherwise 420 would be redundant or 70 and 210 would have the same digit there.

For $\xi\in S$ remove these $k+1$ restrictions temporarily. Let $\Gamma_\xi$ be the projection of the resulting gaps onto the full 7-coordinate. Within this fibre the removed classes are disjoint, so the gaps are precisely their private points. For each of the $k+1$ classes let $A_{j,\xi}$ be the set of higher digits $t$ occurring in its private points over $\xi$. Then

```math
 7\mu_7(\Gamma_\xi)=\sum_j\mu_t(A_{j,\xi}).
```

Instead of restoring the earlier targets on their original rows, assign them disjoint sets of rows, each of normalized length $1/7$, covering as much of $\Gamma_\xi$ as possible. This can be done separately at every $\xi$ by counting rows. Elsewhere leave the earlier targets fixed. Insert 420 at the excluded location as before. Take the exceptional set $X$ to consist of the remaining rows of $\Gamma_\xi$ at each $\xi$, of conditional length

```math
 e(\xi)=\left(\mu_7(\Gamma_\xi)-k/7\right)_+ .
```

These row assignments are used solely in the comparison. Once the full coordinates $\xi$ are fixed, each of the earlier targets deletes only rows in the [pair flow](../rederive339/README.md#pair-loss). Its contribution uses just the deleted length $1/7$. The joint and marginal density bounds and the available widths for the high and pure terms use just the same lengths. Before conditioning on 5 each activation still has precisely its original support in the 2, 3 and 5 coordinates. Thus the spare capacity, nested events, compression and prices of every label remain valid. All other classes keep their ordinary cylinders, so the later stages and the unlisted bounds apply without alteration.

Finally the union bound on the complements gives

```math
 \mu_t\left(\bigcap_j A_{j,\xi}\right)
 \ge \left(\sum_j\mu_t(A_{j,\xi})-k\right)_+=7e(\xi).
```

Averaging over $S$ gives at least $420\mu(X)\ge420m/B$, which proves the simultaneous assertion.

### A consequence for the half of 210

If all private points of 210 lie in one half modulo 4, then 420 lies in region 1 with digit $G$ **in that same half**. Indeed 420 and 210 were disjoint, since intersection would imply containment. Put 420 on the half containing all private points of 210 and put 210 over the former 420. This gives an ordinary cover with unchanged geometry. Its new 210 has to lie in region 1 with digit $G$ by the earlier comparison. Thus the original 420 was there with digit $G$. The simultaneous assertion for the original cover supplies a private point of its 210 in the half of that 420. In particular if 210 agrees with 28 modulo 7, then 420 lies in region 1 opposite 28 with digit $G$.

## Reproduction

Set the [two external paths](../choice389/README.md#replay) and run in this directory with assertions enabled. Append `--555T` to each command for the second geometry. The first command optionally accepts `--fast --paired` with the [ordinary](../loss0100/FAST.md) and [shared-digit](../digit210/README.md#exact-checks) accelerators compiled. The new nested prices always use Python integers.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
python3 -Bu cross.py 2
python3 -B density.py
~~~

| Geometry | Tests | Nested tests | Price requests | Nested requests | Minimum margin in units of $10^{-15}$ |
|---|---:|---:|---:|---:|---:|
| [333T](replay.txt) | 1464 | 179 | 655 | 96 | 12325597814 |
| [555T](555T/replay.txt) | 1314 | 177 | 551 | 99 | 59752611016 |

Both minima occur in `1010Y`. The [width audit](audit.py) checks [670](audit.txt) and [601](555T/audit.txt) sets of coefficients, including all nine choices for the location of 270 when counted in region 1. The projection calculations use the respective replays and certificate weights, giving [333T](density.txt) and [555T](555T/density.txt).

The [nested kernel](nested.py) removes 420, inserts 70 and 210 before all optional labels and sets the depth of 210 at 5 to zero. This supplies one target at every rank and one subject to the ordinary suppression. It is exact at all positive ranks. At rank zero start with $(1-v)C^+$ and subtract $HC$ and $(1-2v+s)(C^+-C)$ at each prefix before taking differences. The resulting term is the one above. An integer scale makes intermediate rounding exact. The [second calculation](cross.py) evaluates the rank-zero and rank-one formulas directly. All [49,632](cross.txt) and [51,183](555T/cross.txt) nested prices agree.
