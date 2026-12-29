# Exclusion of the first profile in 333D-1010Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. In `333D-1010Y` **432 cannot be on narrow rows of region 3 with 576 in region 5**. This excludes the first of the [six physical profiles](profiles.md#the-lower-profiles). In particular all [thirteen triples](next.md#conditional-theorem) of destinations of 768, 1152 and 1296 are excluded on this profile, including `553` and `555`.

Keeping the [three deletions simultaneously](triple.md#repricing-the-eight-profiles) had given negative lower bounds with the earlier weights. Here we retain their full prices after deleting 432 and 576. We obtain a contradiction for every placement of the three classes by locating 180.

## The physical cases

Suppose such a cover exists. By [the location of 180](odd180.md), it has a class of 180 in region 0. Write $x=2q$ on the large parity. Let $h$ give the parity of $q$ at 180. Let $T$ be its third of the 81 rows of region 0, and $Y$ the ninth of 270. Take the index of $Y$ to be zero. Use $t=0$ if $Y$ is in $T$, and $t=1$ otherwise. Both thirds missing $Y$ give the same physical counts by permutation. The code is `0ht`.

Use the [ordinary position calculation](../third180/README.md#the-nine-positions) for 180, leaving 240 unrestricted. In particular at 5 add $1/5$ to the sum of singleton lengths in the indicated half on $T$. For `000` and `010` this already gives the saving from the sum in excess of one on $Y$ in the relevant binary cell. Use no other saving for either of these codes.

For `001` and `011` we use the following alternatives. The common digit at 5 of 70 and 210 is $G$. It differs from the digits of 10, 30 and 40, and from those of [60](../third180/README.md#three-alternatives-at-5) and [100](../mark100/README.md). We say there is overlap if the sum of lengths exceeds the length of the union by at least $1/25$.

| Code | Method | Condition used |
|---|---|---|
| 001 | T | Overlap on $T$ in the even half |
| 001 | F | 150 has digit $G$ |
| 001 | A | 180 has digit $G$ |
| 011 | T | Overlap on $T$ in quarter 1 |
| 011 | Y | Overlap on $Y$ both in the even half and in quarter 1 |
| 011 | G | 180 and 270 both have digit $G$ |

To check that these suffice, apply the [two overlap tests](../fine70/README.md#two-tests-for-overlap) on $T$ with 180 in place of 270. In `001` the four full digits at 10, 30, 60 and 180 must be distinct in the absence of overlap. The digit of 150 must be the fifth. This leaves 180 or 150 for $G$.

In `011`, in the absence of overlap on quarter 1 of $T$, the four digits of 10, 30, 40 and 180 must be distinct. Both 100 and 150 must be on the remaining digit, which differs from $G$. Hence 180 uses $G$ and 150 does not. If 270 does not use $G$ either, neither of the two cells on $Y$ can avoid overlap. In the even half none of 10, 30, 60, 270, 150 uses $G$. In quarter 1 none of 10, 30, 40, 270, 100, 150 uses $G$. This proves the alternatives.

An [independent partition check](partition.py) normalizes 10, 30 and $G$ to 0, 1 and 2, respectively. It tests [100,000 assignments per half](partition.txt) of the digits for 40, 60, 180 and 270 and the two children for 100 and 150. It ignores 250 when testing for overlap, which can only lower the estimated loss. T takes priority when the smaller list already contains an overlap of size at least $1/25$. To reproduce this check run `python3 -B partition.py` in this directory.

## Credits and prices

For T and Y the physical sum $a$ on the cell is $106/125$ in the even half or $111/125$ in quarter 1. In either case $a-1/25\ge 4/5$. The [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) therefore adds the credit $\gamma_5/25$ on the cell while retaining the ordinary width bounds. In particular the required mass on the complement of the union is at most $\gamma_5/5$. The two cells of method Y have disjoint binary coordinates.

A test in region 0 uses a set $B$ of octants of $q$ and all nine ninths. Write $i=1000\delta_5$. Before multiplying by the test area, the extra demand is
```math
 \frac{40 c}{9\lvert B\rvert(1000-i)}.
```
For T count in $c$ three times the number of octants of $B$ in the specified binary cell. For Y count once each octant of $B$ with $q\not\equiv3\bmod4$. This includes whole-region tests and partial intersections of the test with the cell.

In F use [the shortened event at 5](../fine70/README.md#when-100-and-150-have-digit-g) with one child, 150, at every cap $i\le448$. The list 10, 30, 150, 250 has nominal length $448/1000$ throughout region 0 independently of 180. Take a quarter of the kernel with 70 at depth two at 5 and three quarters of its full kernel. At higher caps keep its full price.

In A omit 70 on $T$ only for tests contained in the even half. In G omit it on $Y$ in every test and additionally on $T$ in tests contained in the odd half. These points of 70 are covered by 180 or 270. As in the [compression for a single ninth](../fine70/README.md#when-270-has-digit-g), each omitted ninth throughout a test replaces one sixth of the mixed kernel by the kernel with 70 at ternary depth two. Indeed the remaining length is at least 45 rows, and the 54 rows after the first 27 have constant indicators for all the other labels at any fixed binary position. The rank-zero correction omits 70. This gives fractions $3/6$ or zero for A, and $4/6$ or $1/6$ for G. Both calculations keep the original high and pure bounds and use no overlap credit.

## The octant of 336

Use [the physical widths with 378](companions.md#the-second-comparison) in region 1. Restrict the weighted prices of [330, 336 and 396](../pair330/README.md#conditional-theorem) and [378](companions.md#conditional-theorem) to region 1, with 336 in the half of 28. For G, also mark the octant $s$ of 336 in this half. Its factorization $336=16\cdot3\cdot7$ adds exactly one singleton length $1/7$ to the sum at 7 for $q=s\bmod8$ throughout this region. Use the same capped width rule as for 378, including when digits coincide. Maximize the resulting coefficients over the nine possible ninths of 378.

At 336 the low charge uses the residues $r$ modulo 24 with $r\equiv4\bmod6$ and $r\equiv0\bmod4$. When $s$ is marked require $r\equiv2s\bmod8$ as well. The verifier calculates $s=0,2,4,6$ separately. It reuses the weights of 2 for 6.

## Verification

The [verifier](first.py) uses [40 vectors](first/) in [44 comparisons](first.txt) covering the four parity strings ELL, ELS, ESL and ESS. It checks 4,539 tests, including 1,555 double events. It also checks the ordinary physical widths in region 0 for 196 parameter sets. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **2,298,935,853** in `ESL-010`. All cases give a positive margin, which is impossible for a cover.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to compare the virtual prices with the direct calculation.

~~~sh
python3 -Bu first.py "$NOTE25" "$UPDATE"
~~~
