# Excluding 270 in the progression of 42 with common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the common digit F](../even250FV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 is in the progression $R_0$ of 30 modulo 6, 210 is in the progression $R_1$ of 42, and 70, 100, 150 and 210 all use the same digit $F$ modulo 5.

**Then 270 cannot lie in $R_1$.** By [the location theorem](../exteriorFV/README.md) it must lie in $R_0$. No assumptions on the witness sets are needed.

## Twelve comparisons

Suppose 270 is in $R_1$. Use [the normalization and all 77 placement restrictions](../moreRightFV/README.md), in particular 88 on quarter 3, 112 on eighth 0 and 126 on third 0 of region 1. In B place 270 on ninth 0 and in C on ninth 1 of that region. Write $H$ for the half of 28. Both 336 and 420 lie in region 1 on $H$. The class at 280 is on $H$.

Let $i$ be the eighth of 336 and $q$ the quarter of 280. Both are even. Interchanging eighths 2 and 6 inside quarter 2 if needed leaves 112 fixed. Transport their finer descendants together. The [support table](../moreRightFV/support.txt) uses only divisors of 24, hence the interchange preserves every restriction in that table. There are now six pairs

```math
(i,q)\in\{0,2,4\}\times\{0,2\}.
```

The two comparisons for each pair have tags `3NBi q9` and `3NCi q9` with spaces removed. The final 9 leaves the ninth of 378 free. Include the restrictions $r\equiv 2i\pmod{16}$ for 336 and $r\equiv 2q\pmod8$ for 280 in the respective price maxima.

Use [the previous comparison](../moreRightFV/README.md#two-comparisons), including the lift reduction at 250, the clipping in quarter 1 of region 0 and every mixed price. No additional singleton credit or mixed intersection credit is taken. Only pure and high coefficients change. Work on physical cells before sorting. Increase the compulsory individual count $b$ at 7 by one on eighth $i$ in region 1, for 336. This gives $b\le5$. Let $a/1000,b/7,c/11$ be the three individual lengths. In region 0 outside quarter $q$ retain the previous coefficients unchanged. In the remaining cells $a\le648$.

## Additional marks at 7 and 11

Use the [enlarged events](../six/events.md#suppression-order-and-events) and [additional marks](../halves02/README.md#one-pair-and-additional-marks). In region $z$ first use 70 and, for $z=1$, 210 on their common digit. At 7 mark also 280 on quarter $q$ in either region and 420 on $H$ in region 1. Let $p$ count these two additional marks on the current cell. At 11 mark 330 throughout region 1.

Set $v_s=\gamma_s/s$ and $\alpha_s=1-v_s$ for $s=5,7,11$. Let $d=1000\delta_5$ and put

```math
\begin{aligned}
U&=1-H_5(a/1000), & B_j&=H_7((b+j)/7),& C_j&=H_{11}((c+j)/11),\\[2pt]
W_j&=\frac{200-\min(160,(d-a-160(j-1))_+)}{1000-d}.&&&&
\end{aligned}
```

For the first event use the width $T$ of [the preceding comparison](../moreRightFV/README.md#two-comparisons). Explicitly let $h$ indicate the half opposite $H$. If $d\le208+240(1-z)+h(40+200(1-z))$, put $T=v_5(25-r)/25$ where $r=1+5(1-z+h)$. Otherwise put $T=W_1$. Use $W_2,W_3$ in order for the additional events. When the lift reduction applies, $d\le a$ and both additional widths equal $v_5$. When it does not, suppress the common event first and the other marks in the indicated order, taking 280 before 420. The actual individual length can only increase the assigned widths. No distinctness between the extra digits is presumed. The event at 11 is never suppressed.

Keep effective multiplicities

```math
g=\min(1+z,6-b),\qquad n=\min(p,6-b-g)
```

for the first event and the number of additional events, respectively. If $b=5$, use only one of the two targets on the first event in the high and pure bounds. Keep the two grouped targets in the mixed comparison. Ignoring any excess marks in the former bounds is permitted by monotonicity. Define

```math
\begin{aligned}
D&=B_g-B_0+n(B_1-B_0),\\[2pt]
J&=T(B_g-B_0)+(B_1-B_0)\sum_{j=2}^{n+1} W_j,\\[2pt]
F'&=C_z-C_0 .
\end{aligned}
```

As in the [additional mark bound](../halves02/README.md#one-pair-and-additional-marks), convexity before truncation gives the required increments simultaneously for all event patterns since $b+g+n\le6$. In particular $0\le J\le v_5D$ and $D\le\alpha_7-B_0$.

## The rectangle of 462

The class at 462 is compulsory throughout region 1. Apply [the pair bound](../charge462V/README.md#a-nonnegative-cap-on-pair-mass) there. Write $k(i,j)$ for its function $k$ at lengths $(b+i)/7,(c+j)/11$. In region 0 take $k(i,j)=0$. Use the following [allocation](../charge462V/README.md#other-allocations-of-the-available-mass).

```math
\begin{aligned}
k_0&=k(0,0),&k_L&=k(0,1)-k_0,\\[2pt]
S&=(1-B_0-D)(1-C_0-F')-k_0-k_L,\\[2pt]
M&=\min(DF',S),&k_E&=\min(k(g,0)-k_0,S-M).
\end{aligned}
```

Indeed $S\ge0$ since $k_0+k_L\le v_7v_{11}$ and both remaining widths are at least their respective $v_s$. Thus the cross term $M$ and the reduced first increment $k_E$ fit the available mass. In region 0 both vanish.

The [joint zero ranks](../charge462V/README.md#the-joint-zero-ranks) use the positive part of

```math
(YZ-k_0)X-\big(Z-F'+M/D\big)J-k_ET-(YF'+k_L)v_5
```

with $M/D=0$ when $D=0$. For pure terms put $(X,Y,Z)=(U,1-B_0,1-C_0)$. For the high terms at three zero ranks subtract $(v_5,v_7,v_{11})$ and divide the positive part by $\alpha_5\alpha_7\alpha_{11}$. At a positive rank of 5 alone use $`((\alpha_7-B_0)(\alpha_{11}-C_0)-k_0)_+/(\alpha_7\alpha_{11})`$.

At a positive rank of 7 or 11 use the [ordinary event bounds](../six/events.md#high-and-pure-bounds). Here the rectangle terms vanish. At rank zero of 5 subtract $J$ if only 11 is positive or $v_5F'$ if only 7 is positive from the product of the two unnormalized zero-rank widths. Take the positive part and normalize by the product of the corresponding $\alpha_s$. For all remaining ranks use the separate factors. If a reference rank-zero width vanishes, use just the separate high factors throughout.

The twelve positive margins contradict the necessary nonpositive comparison for every possible placement.

## Verification

First reproduce the [support table](../moreRightFV/README.md#verification) used by the verifier. The six [integer lists](weights.gz) give twelve comparisons with 1,558 tests in total. The smallest normalized floor occurs in `3NB409` and is 1108063309 in [fast mode](fast.txt) and 1108063310 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks the addresses and coefficients. The [price check](review.py) performs a [separate integration](review.txt) of the unchanged prices.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
