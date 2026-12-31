# An additional event at seven on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the digit table](../chain101W/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, that of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**The class of 420 cannot lie in $R_1$ on the half $H$ of 28.** Its digit at 5 is unrestricted.

## Positions

Assume this location, so $x\equiv4\bmod12$ in the transformed coordinates $x=2t$. Use [the common quarter of 240 and 352](../outside352W/README.md#conditional-theorem). Put 40 on quarter 1, 352 on sixteenth 3, 112 on eighth 0 and 240 in $R_0$ on eighth $e=3$ or $7$. Eighths 2 and 6 can still be exchanged. Thus 336 is on eighth $i=0,2$ or $4$ in $R_1$. Both quarters of $H$ are allowed for 280. Leave 400 and 600 unrestricted.

Put $x\equiv z+3j\bmod27$ on $R_z$. Normalize 270 to ninth 0 in $R_0$ and 126 to third 0 in $R_1$. In $R_1$ take $h$ for the half of 396, with 0 for $H$, and $y,p$ for the thirds of 198 and 396 respectively. The [placements](../unionThree/README.md) permit these choices. Swap thirds 1 and 2, if needed, to make the first nonzero entry in $(y,p)$ equal to 1. When $y=p=1$ distinguish whether the ninth of 378 lies in third 0. If so, move this ninth to 0 while preserving that third. Each permutation transports all descendants.

The tags `eihypuq` use 9 for an unrestricted field. Here $q=9$ leaves both even quarters for 280. The special code $u=8$ means that the ninth of 378 lies outside third 0. The value $u=0$ places it on ninth 0.

| $e$ | $i$ | $h$ | $ypu$ |
|---|---|---|---|
| 3 or 7 | 9 | 0 | `099`, `199` |
| 3 or 7 | 9 | 1 | `009` |
| 3 or 7 | 0, 2 or 4 | 1 | `019`, `109`, `129`, `118`, `110` |

Keep the [common cut on 70 and 280](../outside352W/README.md#a-common-cut-and-five-increments) in $R_0$. In $R_1$ use the same pricing for disjoint supports as in [the complementary calculation](../end420KW/README.md). When $p$ is specified and $y\ne p$, the conditions of 198 and 396 at 11 have disjoint support in each test contained in half $h$. In these tests charge their union at 198, with ternary length $2/9$ and price zero at 396. For $u=8$ combine 126 and 378 at 7 in all tests of $R_1$, charging length $4/27$ at 126 and zero at 378. These combinations never occur together. In either case the lower and upper endpoints are $1/9,1/3$. The fractions on the upper endpoint are $1/2,1/6$ respectively, with a common order of the other labels. The strip coefficients for the enlarged union of 70 and 210 are constant in the ternary direction.

For the physical bounds use the [counts in the test for 352](../outside352W/README.md#the-ten-comparisons), marking 352 on sixteenth 3. Count 336, 198 and 396 at their indicated positions when specified. Count 378 only for $u=0$. Stop the compulsory count $b$ at 7 at five, and write $c\le6$ for the count at 11. The physical computation uses their original supports even when prices are combined.

## A third event with arbitrary overlaps

Keep [the union and rectangle comparison](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes). Only on $R_1\cap H$ with $b\le4$ make the following addition, called `U` in the verifier. Write $a,d$ in thousandths for the compulsory length and cap at 5. Set

```math
r=\gamma_5/5,\quad v=\gamma_7/7,\quad w=\gamma_{11}/11,\quad
U=1-H_5(a/1000),\quad T=\min(U,2r),\quad
M=\frac{200-\min(160,(d-a)_+)}{1000-d}.
```

Let $E,L,P$ be indicators for the enlarged union of 70 and 210 at 7, the mark of 330 at 11 and the new mark of 420 at 7. Use the [ordinary suppression order](../six/events.md#suppression-order-and-events) among the targets outside the union, placing 420 first on the full physical list. Thus at selected mass $m\le U$, the first two events have masses $\min(m,T),\min(m,r)$ and the third has mass at least $\min(m,M)$ after enlargement. Indeed its actual width uses the true length at 5, at least $a/1000$. This comparison allows all eight patterns of the three indicators.

Write $B_i=h_7((b+i)/7)$, $C_j=h_{11}((c+j)/11)$ and $D=B_1-B_0$, $F=C_1-C_0$. By convexity $B_0+(E+P)D\le B_{E+P}\le1-v$. The second inequality follows from $b\le4$. Likewise $C_L\le1-w$. For $s=0,1$ put $Y=1-B_0-sv$, $Z=1-C_0-sw$. Use the constants $k_0,k_E,k_L,J$ of the cited comparison, including the reduction of $k_E$ there. The proposed affine bound is

```math
A_s=YZ-k_0-E(ZD+k_E)-L(YF+k_L-DF+J)-P D(Z-F).
```

Here $s=0$ gives the pure bound and $s=1$ the signed bound for the joint zero ranks. The extra subtraction uses the first increment $D$, which applies even where $P=1,E=0$. We justify the bounds by an exact finite verification as follows.

For each occurring profile and each possible indicator triple, [event.py](event.py) evaluates the [pair maximum](../rederive339/README.md#pair-loss) with $b+E+P$ and $c+L$ individuals and the single rectangle of 462. The maximum is attained on the nine corners of the four rectangles cut out by $w,v$, since the objective is bilinear on each. Let $Q^*$ be this maximum less $B_{E+P}C_0+B_0C_L-B_0C_0$. This is the [improved pair loss](../pair555T/product.md#local-bound) on this sublist. It is increasing in the remaining inputs. The verifier checks

```math
A_0\ge\max(0,1-Q^*).
```

Here is also an algebraic check. Write $V=B_0$, $W=C_0$, $X=V+(E+P)D$ and $Y'=W+LF$. The [lower bound for the intersection loss](../charge462V/README.md#reducing-the-selected-mass) allows these weaker discounts, and $k$ at the full counts is at least $k_0+E k_E+L k_L$ by increasing differences. Substitution gives

```math
A_0-(1-Q^*)\ge L(DF-J)+P DF\ge0.
```

The minimum of $A_0$ occurs when all three indicators are one. There its value is
$(1-V-2D)(1-W-F)-k_0-k_E-k_L-J$.
The two factors are at least $1-B_2\ge v$ and $1-C_1\ge 4w$ since $c\le6$ and the largest cap at 11 in the $R_1$ tests is $364/1000$. Moreover $k_0+k_E+k_L\le vw$ and $J\le DF\le vw$. This proves nonnegativity as well.

Thus the conditional measure may be trimmed to mass at most $A_0$. Use the weaker discounts $X=B_0+(E+P)D$ and $C_L$ on the two axes. As in the [joint zero ranks](../charge462V/README.md#the-joint-zero-ranks), charge the constant separately, reducing the rectangular bound by $R=((1-X)(1-C_L)-A_0)_+$. The verifier also checks

```math
(1-v-X)(1-w-C_L)-R\le A_1.
```

In fact $A_1-(1-v-X)(1-w-Y')=A_0-(1-X)(1-Y')$ by expansion, which gives this inequality with the indicated positive part. These checks allow the trimming to depend on the full indicator triple. They require no unused budget in the coefficient of $E$.

The two affine bounds decrease in each indicator. For the integral at mass $m$ use the three respective lower bounds on their masses. This gives a convex function of $m$ on $[0,U]$ with value zero at zero. Use the larger endpoint, clipping at zero after the [rank-zero subtraction](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes) for $s=1$. The upper coefficient before the subtraction is $(YZ-k_0)_+$ at $s=1$. Thus the additional subtrahend in each joint bound at $U$ is $MD(Z-F)$. When only 11 has positive rank, the additional subtraction before normalization is $MD(1-w)$. All other ranks keep their previous bounds. The endpoint calculations and all normalized coefficients are checked in the same file.

## Verification

The mixed calculation uses the [ordinary intersection increments](../fiveGainW/README.md) with the two-digit union of width $T$ in $R_1$ and the single mark of 70 off ninth 0 in $R_0$. The initial credit in $R_1$ is $C_0(B_0U+DT)+B_0rF$. Retain 420 among the individual increments since this initial credit leaves it uncounted. Omit 280, 336 and 352 from the [list of 296](../all296DV/README.md). In the pricing of combined supports each original condition is counted only where it was present. The union gives the same individual count at each point before compression. In particular its members do not contribute separate optional increments.

The [verifier](check.py) uses [twelve lists](weights.gz) in 36 comparisons and 5,957 regional tests per mode. The least margin at scale $10^{-15}$ occurs at `7411189`, with floors 4139704213 in [fast mode](fast.txt) and 4139704215 in [signed mode](signed.txt). The positive margins contradict coverage.

The [physical audit](audit.py) checks [10,368 placements, 1,132,992 projections and 81,666 cells](audit.txt), including 166 profiles and 840 endpoints in the event calculation. An [independent integration](fees.py) checks [6,308 integrals and 616,500 address minima](fees.txt) for the 293 individual increments. The [price review](review.py) checks the [mixed prices](review.txt) with literal cuts at the compressed lengths. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B fees.py | diff -u fees.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
