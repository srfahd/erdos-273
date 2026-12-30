# Excluding 3FS0 by the joint placements of 180 and 198

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the compulsory placements](../bothDV/README.md). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 250 is even or absent.

**The normalized tag `3FS0` is impossible.** Here 88 is on quarter 3, 112 is on eighth 0 and 270 lies in $R_0$ with the common digit $F$ of 100 and 150 modulo 5.

Use stage C of [the placement theorem](../bothDV/README.md). In this tag 180 is in $R_0$ on the half $H$ of 28, while both 198 and 462 are in $R_1$. No digit of 180 modulo 5 is prescribed.

## Positions

Retain [the four-position comparison](../batch420DV/README.md#proof) with its earlier 39 address restrictions and distinct eighths of 112 and 336. Use its list `q` for `3FS0` throughout. The quarter $q$ of 280 is 0 or 2, the eighth $i$ of 336 is 2, 4 or 6, and the transformed address $r$ of 420 modulo 12 is 0, 4 or 10. Fix the transformed residues $2q$ modulo 8 at 280, $2i$ modulo 16 at 336 and $r$ modulo 12 at 420. Require 0 modulo 12 at 180 and 4 modulo 6 at 198 and 462.

In each large region use binary sixteenths $t$ and ternary ninths $j$ as before. The ninth of 270 in $R_0$ is 0. The third $u$ of 180 in this region can be taken as 0 or 1. In the latter case the two thirds off the ninth of 270 may be exchanged together with all descendants. This preserves the earlier restrictions, which involve no ternary digit beyond the region. The third of 126 in $R_1$ remains 0. We retain all three possibilities for the third of 198 in that region.

## The length at 5 in region 0

Start with the [existing deletion for 270](../leftCommon40V/README.md#lengths-in-the-progression-of-30) in case F. Add 200 thousandths to the individual length at 5 precisely for even $t$ with $j\equiv u\pmod3$, since $180=4\cdot9\cdot5$. The following table gives the length $a$ after deletion and the amount $s$ deleted, both in thousandths, on the half $H$.

| 180 active | 270 active | $a$ | $s$ |
|---|---|---:|---:|
| No | No | 440 | 0 |
| Yes | No | 640 | 0 |
| No | Yes | 600 | 40 |
| Yes | Yes | 800 | 40 |

Indeed 10, 30 and 150 give 440 on this half. On the ninth of 270 the lift of 150 is already covered. Any further repetitions can be retained in the individual count, since the deleted set on the 5-axis may be enlarged to the nominal length. Keep all labels in the mixed prices. For cap $d/1000$ take the [usual credit](../leftCommon40V/README.md#lengths-in-the-progression-of-30)

```math
\frac{(a+s-d)_+-(a-d)_+}{1000-d}
```

on this half. The other half, including [clipping on quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0), is unchanged.

At $a=800$ the rank-zero factor at 5 vanishes. Put $v_p=1/(p(1-\delta_p))$ for each cap $\delta_p$. The selected mass on the 5-axis is at most $v_5$, and every [enlarged event](../six/events.md#suppression-order-and-events) at 7 there has capacity $v_5$. All such events can therefore be taken to be the entire selected space, even with repeated digits. There is one mark for 70 and there are $p$ additional marks for the active labels among 280 and 420. With $b,c$ the individual counts at 7 and 11 before marking, $b+1+p\le5$. Hence the pure coefficient is at most

```math
v_5\min(1,(7-b-1-p)v_7)\min(1,(11-c)v_{11}).
```

For the high terms at positive ranks of 5 keep the separate factors for $b,c$ before marking. At all other lengths keep [the preceding coefficients](../batch420DV/README.md#proof) evaluated at the indicated length.

## A mixed intersection saving in region 1

Increase $c$ by one throughout the chosen third of 198 in $R_1$, using $198=2\cdot9\cdot11$. Use [the previous marks and the rectangle of 462](../markRightFV/README.md#additional-marks-at-7-and-11) for high and pure terms, with $T=W_1$ and the ordinary additional widths. Here $b+2\le6$, $c+1\le10$ and $2v_7\le1$ in every test. Keep both grouped targets 70 and 210 on their common digit at 5. The event at 11 for 330 is not suppressed.

In a physical cell set

```math
\begin{aligned}
B_j&=\frac{((b+j)/7-\delta_7)_+}{1-\delta_7},
& C_j&=\frac{((c+j)/11-\delta_{11})_+}{1-\delta_{11}},\\[2pt]
U&=1-\frac{(a-d)_+}{1000-d},
& W_1&=\frac{200-\min(160,(d-a)_+)}{1000-d}.
\end{aligned}
```

Apply the [mixed intersection term](../six/events.md#mixed-intersection-term) using just 70, 210 and 330 among the marks. This gives a saving

```math
C_0\big(U B_0+W_1(B_2-B_0)\big)+B_0v_5(C_1-C_0).
```

In fact $U\ge v_5\ge W_1$. On the comparison intervals the common target supplies two increments of length $1/7$ up to $W_1$, while 330 contributes $1/11$ up to $v_5$. Further marks can only increase the saving. This is the difference of the original mixed upper cost and the [intersection bound](../pair555T/product.md#the-saving-before-compression) on the full physical list. Take it once before compression. The [rectangle estimate](../charge462V/README.md#reducing-the-selected-mass) uses this same corrected pair loss for the high and pure terms. Its additional reductions do not enter the mixed credit.

For each choice of the third of 198, perform the ordinary physical averages and sorting separately. The mixed bands at 5 are identical because 198 changes only the count at 11. In each test take the largest high and pure coefficients entrywise and the smallest integrated saving over the three choices. This relaxes every concrete comparison, since the high and pure charges in this region are nonnegative and the saving is subtracted from the cost. The signed clipping in region 0 is unchanged.

## Verification

The [verifier](check.py) uses the single [existing list](../batchSmallDV/more.gz) for 143 regional tests in each of 36 positions. The singleton and mixed intersection credits are physical averages with weight $1/864$ per cell, rounded down separately after weighting. The smallest final margin is **591717502** in units of $10^{-15}$ in both [fast](fast.txt) and [signed](signed.txt) arithmetic. It occurs at $(u,q,i,r)=(1,2,4,0)$. Every margin is positive, contradicting the necessary comparison for coverage.

The [audit](audit.py) checks [1,132,992 projected addresses and 220,968 physical cells](audit.txt) with multiplicity. It integrates the mixed saving on the three subintervals of the 5-axis and checks that the envelope bounds each concrete third.

First reproduce the earlier placement results and [the underlying table](../markSmall60V/README.md#verification). Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --fast | diff -u audit.txt -
~~~
