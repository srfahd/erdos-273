# Forcing 250 when 88 is absent or even

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **If 88 is absent or has an even residue, 250 has an odd residue and a private point.** If in addition 750 is absent or even, 250 has private points in both $R_0$ and $R_1$, and the residues of 250 and 150 differ modulo 50.

We exclude case `C`, in which 88 and 250 are both absent or even. Removing a redundant 250 would give that case. To see the second assertion, suppose 750 is absent or even and every private point of 250 is in just one of $R_0,R_1$. The third odd progression is already covered by 6. Put 750 on the intersection of 250 with that one progression. This is a single class modulo 750, and 751 is prime. Put 250 over the old even class of 750 or omit 250 if 750 was absent. All nonprivate points of the old 250 remain covered by unchanged classes since the old 750 missed them. This contradicts the exclusion of `C`. Finally [150 lies in the progression of 30](../close150/README.md). Agreement of 250 and 150 modulo 50 would put every point of 250 in $R_0$ inside 150.

## Assignments

Use the [six necessary placements](../case250/README.md) and [two remaining orientations](../quarters250/README.md) in `C`. The latter give 4,096 tuples. In the transformed coordinates put $q=\lfloor x/2\rfloor\bmod 8$, so a quarter is given by $q\bmod4$. The first four digits following the hyphen are `1010` or `1110`. Thus 40 is on quarter 1, 100 in the odd half of $q$, 28 in the even half and 270 in region 0. The second digit $h$ gives the half of 60.

The fifth digit describes 112. If it is absent, give it a nominal small destination. For a large destination we may interchange quarters 0 and 2, then the two eighths within each quarter. These operations preserve every binary prefix partition and all the conditions above. No fixed condition in the small parity changes. The rows already deleted from a large region have full binary width. Thus the even half of $q$ needs only representative 0, and the odd half requires only representatives 1 and 3.

| Fifth digit | Allowed assignments of 112 |
|---|---|
| 0, 1, 3 | The corresponding eighth on the large parity |
| 8 | Small parity |
| 7 | All except the even half of $q$ on the large parity |
| 9 | All |

Use suffix `90` after the first four digits except in the following table. Final digit 0 omits the extra saving at 5. Final digits 1 and 3 refer to the alternatives proved below.

| Grid | First four digits | Suffixes |
|---|---|---|
| `333D` | `1010` | `00`, `70` |
| `333T` | `1010` | `00`, `10`, `30`, `80` |
| `333T` | `1110` | `01`, `03`, `10`, `30`, `80` |
| `555T` | `1110` | `91`, `93` |

## Three discounts at once

Use the [quarter comparisons](../close150/README.md#prices) with 150 in region 0 and 250 on the small parity. If 250 is absent, actually add it at an even residue before making these comparisons. This preserves the frame and the assumptions defining `C`. On the small parity it gives length $8/1000$ at 5 at every physical point, since $250=2\cdot5^3$. Apply the corresponding constant discount at 5 there, using the [rank-zero rule](../loss0100/README.md#constant-term-at-rank-zero).

In either large region $z$ number the nine rows modulo 27 by $y=0,\ldots,8$, with thirds given by $y\bmod 3$. In region 0 label the row of 270 by 0. In region 1 put the third of 126 at 0. By permuting the other two thirds and the rows within thirds the row of 378 can be put at $x=0$ or $1$. Write $j$ for the third of 198 and $r$ for the half and third of 396, encoded as three times the half plus the third. Allow all $2\cdot3\cdot6$ choices of $(x,j,r)$. These indices describe the complete rows before deletion. The bounds below allow arbitrary deletions of the specified count.

Use the following compulsory sums of lengths at $5,7,11$ respectively. Let $I$ be one exactly when the fifth digit is 0, 1 or 3 and equals $q$.

```math
1000a=200+240[z=0]+200[z=0,\ q\equiv h\bmod 2]+40[q\text{ odd}]+200[q\equiv1\bmod4]+200[z=0,\ y=0],
```

```math
7b=[q\text{ even}]+I+[z=1](1+[y\equiv0\bmod3]+[x=y]),
```

```math
11c=1+[z=1](1+[y\equiv j\bmod3]+[3(q\bmod2)+(y\bmod3)=r]).
```

The contributions at 5 come from 10, 30 and 150, 60, 100, 40 and 270. Those at 7 use 28, 112 when fixed on the large parity, 42, 126 and 378. Those at 11 use 22, 66, 198 and 396. For $p=5,7,11$ put $w_p=a,b,c$ respectively and use

```math
 H_p=\min(1-\gamma_p/p,\ \gamma_p(w_p-\delta_p)_+),\qquad
 \gamma_p=1/(1-\delta_p).
```

As in the [pair flow](../rows180/README.md#a-second-discount-from-the-pair-flow), fix the point at 5. Enlarge the separately deleted sets at 7 and 11 **both** to their respective full sums of individual lengths capped at one. This preserves the cut inequality on both sides. Let $L_7,L_{11}$ be the scaled lengths remaining after deletion. Then $\min(1,L_p)\le1-H_p$ for both primes. By the joint and marginal density bounds, total mass is at most the minimum of $1,L_7,L_{11},L_7L_{11}$, which equals the product of the two minima. On a cylinder of positive depth at just one of the two primes, use its marginal bound and also its joint bound integrated over the remaining length on the other axis. This gives the usual positive-depth bound times the minimum on the other axis. On two positive-depth cylinders the old joint density bound suffices.

Thus the [rectangle insertion argument](../high389/README.md#two-low-coordinates) applies with whole-axis bounds $1-H_7,1-H_{11}$ and unchanged positive-depth bounds. They are nonincreasing because of the caps in $H_p$. Both discounts hold independently of the point at 5. Applying the same one-axis comparison at 5 removes $H_5$ from its rank-zero mass as well. This gives a product of the three high factors. At a positive indicator the factor is $\gamma_p$ and at a zero indicator it is

```math
 \frac{p-\gamma_p-pH_p}{p-1}.
```

The pure factor is $\prod_p(1-H_p)$. Mixed costs use only the ordinary rank-zero saving at 5. Unlisted prices prime to 5 use the minimum saving there. Unlisted prices divisible by 5 need no saving.

## Sorting on retained rows

A test of binary depth $l$ and address $u$ uses $q\equiv u\bmod 2^{l-1}$. On each row form the product of the three high factors before sorting the eligible eighths in decreasing order, as in the [weighted comparison](../rows180/README.md#from-physical-positions-to-prices). The first entry goes to binary ranks at least four, the second to rank three, the next two if present to rank two, and the remaining four if present to rank one. Take the average within each band. This averaging can precede the ternary sorting since the binary labels after compression are constant on the indicated band for ranks one through three. At higher ranks the weight uses only one entry.

For any one band let $v_1\ge\cdots\ge v_9$ be the sorted values on the nine rows. Each value originally occurs nine times at resolution 243. At $n$ retained rows use $v_1$ for ternary ranks at least two. For ternary rank one take

```math
 \frac{9\sum_{k=4}^9v_k-(81-n)v_9}{n-27}.
```

Indeed $77\le n\le81$. Removing the smallest $81-n$ values maximizes every remaining order statistic. The first 27 positions have already been assigned to higher ranks. This argument allows the three largest values to differ.

For pure labels of binary valuation $d$, take the average of the largest $2^{4-\max(l,\min(4,d))}$ eligible products on each row. Take the largest row value if $9\mid m$, and otherwise the average of the largest $n$ values with multiplicity nine. In these high and pure bounds maximize separately over $(x,j,r)$. Neither these maxima nor the three discounts change the common high functional or its binary increment inequalities. For the mixed costs the [ordinary sorting rule](../close150/README.md#prices) still applies since 270 adds a common length on its rows. At least $n-72$ rows of 270 remain.

## Additional saving in 1110

In quarter 1 of the marked rows of 270 the five coarse labels 10, 30, 40, 60 and 270 contribute 1 at 5, and the finer labels 100 and 150 each contribute $40/1000$. Use the [ordinary excess correction](../rows180/README.md#the-physical-lengths) of 80 thousandths on $n-72$ marked rows. There is also one of the following savings, expressed in thousandths before multiplication by $\gamma_5$.

* **Final digit 1.** If two coarse digits coincide, the union has length at most $880/1000$ in this cell. This saves another 120 on each marked row of quarter 1. If all five are distinct but either finer label has the digit of 40, it loses 40 in quarter 1 on every unmarked row. There are at least $n-9$ such rows and $40(n-9)\ge120(n-72)$. Thus the same additional integral is available.
* **Final digit 3.** Otherwise both finer digits belong to the four coarse digits other than that of 40. In quarter 3 of each marked row both finer cylinders are contained in the four coarse cylinders. This saves 80 on each such row in that quarter.

These savings subtract from the singleton cost before compression. In each relevant cell the new upper bound on the compulsory union is at least $800/1000$. Add all other individual lengths unchanged. Since $\delta_5\le 800/1000$, the upper bound on the singleton loss falls by $\gamma_5$ times the indicated reduction, using the trivial bound one when needed. The compulsory lengths already saturate the rank-zero discount and the target suppression uses no spare capacity here. Thus the other bounds remain valid. A saving of $s$ on $n-72$ rows of a quarter contributes $s(n-72)/(24\cdot81(1000-d))$ to absolute demand for each test containing that quarter, where $d=1000\delta_5$.

## Verification

The [exact replay](replay.txt) and the [second calculation](confirm.txt) give minimum margins 188664657 and 188664655 in units of $10^{-15}$ in `333D-111090`. The latter uses all nine positions of 378 after placing 126 and computes the factors relative to the ordinary high coefficients. It rounds up the individual mixed prices before subtracting lower bounds on savings. The 79 certificates contain 5,972 tests, 11,466 shape records, 19,217 increment inequalities and 8,721 signed coefficients. The [audit](audit.txt) enumerates the extensions by the address of 112 and the two alternatives and checks all 78,125 assignments of the seven digits at 5.

Use the [two external directories](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast` after the worker count for the optional [mixed accelerator](../loss0100/FAST.md). The second accepts `--fast` after both paths for the optional [Note 25 helper](../case375/README.md#replay).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -B audit.py
~~~
