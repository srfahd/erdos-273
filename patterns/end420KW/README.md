# Excluding 420 on the half of 100 in the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the digit table](../chain101W/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, that of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**The class of 420 cannot lie in $R_1$ on the half of 100.**

## The 49 comparisons

Suppose it does. With $x=2t$ in [transformed coordinates](../routes389/README.md#proof) this means $x\equiv10\bmod12$. Let $H$ and $K$ be the halves of even and odd $t$ respectively. Apply [the digit table](../chain101W/README.md), [the placement of 352](../outside352W/README.md), [the support comparison](../support101W/README.md#the-seven-comparisons) and [the placements in the progression of 42](../unionThree/README.md). In particular 70, 270 and 280 agree modulo 5. By [the three-digit exclusion](../union420W/README.md) the digit of 420 is one of the two digits of 70 and 210.

Put 40 on quarter 1 of $t$. Then 88, 240 and 352 are on quarter 3. Normalize 112 to eighth 0 and 352 to sixteenth 3 by permuting the even quarters, sibling eighths and sibling sixteenths as needed. Carry all descendants with them. Thus 240 is on eighth 3 or 7 in $R_0$. The eighth of 336 in $R_1$ is even and the remaining exchange of 2 and 6 preserves all specified addresses including the quarter of 280. Put $x\equiv z+3j\bmod27$ on $R_z$. Within $R_0$ take 270 on ninth 0. Independently take 126 on third 0 in $R_1$.

Write the seven fields of a [comparison tag](signed.txt) as `eihypuq`. They give the eighth of 240, the eighth of 336, the half of 396, the thirds of 198 and 396, the ninth of 378 and the quarter of 280. The digit 9 leaves that refinement unused. Keep 600 unrestricted.

* Take $e=3,7$. For $h=0$ use `ih=90`, and for $h=1$ use `01`, `21`, `41`.
* If 378 lies outside the third of 126, move its ninth to 1 by exchanging the two other thirds and permuting siblings. Use suffix `9919`.
* Otherwise take 378 on ninth 0. Exchanging thirds 1 and 2 reduces the ordered pair $(y,p)$ to `01`, `10`, `12`, `00` or `11`. For unequal thirds omit the mark of 378 and use `0199`, `1099`, `1299`. For equal thirds use `0009` or `1109`.
* Split `7211109` alone into `7211100` and `7211102`, the two even quarters of 280. This gives $8\cdot6+1$ comparisons.

Begin with [the physical counts](../support101W/README.md#the-seven-comparisons) for `L30i`. Use $a,b/7,c/11$ for compulsory individual lengths on the axes 5, 7 and 11. Add $1/5$ to $a$ on eighth $e$ in $R_0$ for 240. Add one to $c$ at $t\equiv3\bmod16$ for 352 in both regions. In $R_1$ add one to $c$ on third $y$ for 198 and one on the intersection of third $p$ and half $h$ for 396. Add one to $b$ on ninth $u$ for 378. Omit marks whose field is 9. Use $\min(b,5)$ as the base count in the physical bounds and lower estimates of savings. At a sixth condition use the weaker physical deletion while retaining the whole list and its mixed price. We have $c\le6$. For the prices of 396 retain only the half and region, for 352 its eighth, and for 198 and 378 only the region.

## Nested events

Write $\gamma_p=1/(1-\delta_p)$ and use

```math
\begin{aligned}
r&=\gamma_5/5,&v&=\gamma_7/7,&w&=\gamma_{11}/11,\\[2pt]
B(i)&=\gamma_7((b+i)/7-\delta_7)_+,&
C(i)&=\gamma_{11}((c+i)/11-\delta_{11})_+,\\[2pt]
U&=\min(1,\gamma_5(1-\min(a,4/5))),&
W(s)&=\gamma_5(1/5-\min(4/25,(\delta_5-s)_+)).
\end{aligned}
```

In $R_0$ omit both 70 and 280 on ninth 0 because 270 covers them there. Elsewhere mark 70 at 7 and, in the two split cases on the indicated quarter of 280, also mark 280 on the same event. There is no suppression since $\delta_5\le448/1000\le a$. Take $T=0$ on ninth 0 and $T=r$ elsewhere. Put $M=T$ where 280 is marked and zero elsewhere. Use [the ordinary event bounds](../six/events.md#high-and-pure-bounds) with total deduction $T(B(1)-B(0))+M(B(2)-B(1))$ on the pair of axes 5 and 7. A repeated digit on 7 is harmless because these losses use individual sums of lengths.

In $R_1$ set $T=\min(U,2r)$ and put $M=W(a)$ on $K$, zero on $H$. Keep [the enlarged union, 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes). For selected mass $m\le U$, enlarge the two-digit union of 70 and 210 to an event $E$ of mass $\min(m,T)$, imposing one condition at 7. Enlarge the event $L$ of 330 to mass $\min(m,r)$ with one condition at 11.

On $K$ suppress 420 first among the remaining eligible targets of low type $5\cdot7$, which have interchangeable order in [the suppression rule](../six/events.md#suppression-order-and-events). The actual digit of 420 is inside $E$. With actual individual length $A\ge a$ at 5, enlarge its event **within** $E$ to an event $I$ of mass $\min(m,W(A))$. This is possible since $W(A)\le r\le T$. Impose a second condition at 7 there, retaining the actual condition wherever present. Auxiliary coordinates split atoms if needed. The ordinary mixed price of 420 remains in force. Only after bounding the integrated losses from below do we use $W(A)\ge M$. On $H$ take $I$ empty.

Write $V=B(0),\thinspace Z_0=C(0)$ and $D=B(1)-V,\thinspace F=C(1)-Z_0$. Put $G=B(2)-B(1)$ on $K$ and zero otherwise. The 7-discount is at least $V+D[E]+G[I]$ by nesting, with $V+D+G\le1-v$ because on $K$ there are at most three initial marks at 7. Also $Z_0+F\le1-w$.

Use [the cap for 462](../charge462V/README.md#a-nonnegative-cap-on-pair-mass). Write $k_0=k(b/7,c/11)$, $k_L=k(b/7,(c+1)/11)-k_0$ and take

```math
\begin{aligned}
R&=(1-V-D-G)(1-Z_0-F)-k_0-k_L,\\[2pt]
J&=\min((D+G)F,R),\\[2pt]
k_E&=\min(k((b+1)/7,c/11)-k_0,R-J).
\end{aligned}
```

Thus $k_0+k_L+k_E+J$ fits the available mass. Use $\eta=J/((D+G)F)$ if the denominator is positive and 1 otherwise. For pure charges put $Y=1-V,\quad Z=1-Z_0$. At the two zero ranks of 7 and 11 for high charges subtract $v,w$ respectively from these two widths. Expanding the cap in either case gives the upper bound

```math
YZ-k_0-(ZD+k_E)[E]-ZG[I]-(YF+k_L-(D+G)F+J)[L].
```

Indeed the remaining product $(1-\eta)(D[E]+G[I])F[L]$ is bounded above by $((D+G)F-J)[L]$. All three subtracted coefficients are nonnegative. Put

```math
P(X)=\max\{0,(YZ-k_0)X-(ZD+k_E)T-ZGM-(YF+k_L-(D+G)F+J)r\}.
```

Integrating the affine bound gives a convex upper bound in $m$ after substituting $\min(m,T),\min(m,M),\min(m,r)$ in the subtractions. The endpoints $0,U$ suffice. Use $P(U)$ for pure charges. By [the constant term argument](../charge462V/README.md#the-joint-zero-ranks) use $P(U-r)$ at zero rank of 5 and $(YZ-k_0)_+$ at positive ranks of 5 before normalization. If only 11 has a positive indicator, deduct $TD+MG$ from $(U-r)Y$ before clipping. If only 7 has a positive indicator, deduct $rF$ from $(U-r)Z$. The remaining ranks keep their separate factors. A vanishing reference width uses separate factors throughout.

## Mixed prices and intersection savings

In $R_0$ [compress both shortened supports together](../outside352W/README.md#a-common-cut-and-five-increments) to height $8/27$. Both 70 and 280 use ternary exponent one with weight $5/6$ and two with weight $1/6$, respecting their separate binary depths.

In $R_1$ use [the two strips of the union](../union250/README.md#the-union-across-ninths) with coefficients $U-T,T-r$. They depend only on binary position and are nondecreasing in $U$. Sort each separately. For each of these terms and the positive ranks, use [disjoint supports and simultaneous compression](../end0DDV/README.md#mixed-prices-in-the-two-progressions) as follows.

* For `9919`, 126 and 378 give one condition at 7 on four ninths. Merge at 126, pricing at ternary exponent two with weight $5/6$ and one with weight $1/6$.
* For unequal specified thirds, in each test wholly in half $h$, 198 and 396 give one condition at 11 on six ninths. Merge at 198, with equal weights at exponents two and one.
* Otherwise retain ordinary prices.

In each merge both sources span the test in the binary direction. Move the absorbed label to the end of the price order, charging it zero. At fixed binary rank the strip coefficients and the other compressed inputs are constant through the outer six ninths, so these means evaluate the new height at every prefix. Use the same order for both endpoints and round upwards before and after averaging.

Take the [intersection saving on the full comparison intervals](../fiveGainW/README.md#saving-on-the-comparison-intervals) before sorting and pricing the original upper bound. With the convention $z=0,1$ on $R_z$, the two conditions at 7 on nested initial intervals and the mark of 330 yield at least

```math
C(0)\Big(UB(0)+T(B(1)-B(0))+M(B(2)-B(1))\Big)+zB(0)r(C(1)-C(0)).
```

This uses the constant term once. In particular the interval of 420 has length at least $M$ in the comparison. The saving on the physical list is independent of the later merges.

Use [the 296 additional labels](../all296DV/README.md#increment-for-one-more-label) except 280, 336, 352 and 420. For each active label of low type $5^d p^k$ use length $\ell=U$ if $d=0$, $W(a)$ for exact type $5\cdot7$, and $\gamma_5/5^d$ otherwise. Write $s=p^{1-k}$ and $\Delta_s B(x)=B(x+s)-B(x)$, similarly for $C$. Use the additional saving

```math
\begin{cases}
C(0)\big(t\Delta_s B(1)+(\ell-t)\Delta_s B(0)\big),
 &p=7,\quad t=\min(\ell,T),\\[2pt]
B(0)\big(t\Delta_s C(1)+(\ell-t)\Delta_s C(0)\big),
 &p=11,\quad t=\min(\ell,zr).
\end{cases}
```

Convexity of the untruncated functions permits ignoring the second condition at 7 in these further increments and adding all 292 lower bounds simultaneously. Apply [the consistent-address rule](../all296DV/README.md#summing-at-a-consistent-address) with physical residues in both progressions. Round increments down at scale $10^{24}$, take the minimum over compatible lifts before adjusting each address, and include zero for absence when maximizing the adjusted price.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) for 9,324 regional tests with multiplicity per mode. It rounds the normalized base, initial saving and each additional gain separately down in units of $10^{-15}$. All 49 sums are positive, contradicting coverage. The minimum occurs at `7211102`, with 353034159 in [fast mode](fast.txt) and 353034161 in [signed mode](signed.txt).

The [audit](audit.txt) covers 10,368 placements, 1,542,128 projected addresses and 120,240 physical cells with multiplicity. It checks the sorted strips and uses [direct pair maxima](event.py) on 220 event profiles and 1,164 endpoints. The [price review](review.txt) integrates the actual cut heights directly. A [further check](fees.txt) recomputes 8,132 integrals and 839,076 address minima for the 292 labels.

Use the [same inputs and evaluators](../batchDistinctV/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
python3 -B fees.py | diff -u fees.txt -
~~~
