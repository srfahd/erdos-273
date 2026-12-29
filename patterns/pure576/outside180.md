# Forcing the digits of 180 and 270 in the two D tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Suppose `333D` or `555D` has orientation `1010Y`. Then **180 lies in the half opposite 28 and agrees modulo 5 with 270, 70 and 210**. In the notation of the [physical cases](first.md#the-physical-cases) only `011-G` remains. More precisely, the five distinct digits modulo 5 are

* the digit of 10,
* the digit of 30,
* the common digit of 40 and 60,
* the common digit $G$ of 70, 180, 210 and 270,
* the common digit of 100 and 150.

Moreover 100 and 150 differ modulo 25.

## Proof

By [the regional comparison](whole180.md) and [the exclusion of coincident bands](inside180.md), 180 belongs to region 0 and its third $T$ misses the ninth $Y$ of 270. Take the cases `001` and `011` in [the first profile argument](first.md#the-physical-cases). Their partition uses only the positions of 180 and 270 and the digit restrictions. Use the original D grids with full prices for 432 and 576. In both tuples 330, 336, 378 and 396 lie in region 1 with [336 in the half of 28](../all336/README.md). Use the same widths with 378 and the same restrictions on the four low charges, leaving the octant of 336 free within this half.

For `001` use T, F or A. In F we may additionally take the overlap credit in quarter 1 on $Y$. Indeed 150 uses $G$ and 100 does not, so in the absence of overlap these two classes could not both occupy the one digit left by 10, 30, 40 and 270. This is the [simultaneous credit and shortening](odd180.md#a-split-at-5) with the credit on the intersection with each test. The nominal sum is at least $448/1000$ throughout the region. The truncated measure on the credit cell has mass at most $19\gamma_5/125$, which is at most $4\gamma_5/25$. Elsewhere 150 excludes one child of $G$. The bound for the shortened event therefore holds even for whole-region tests.

For `011` use T or Y as before. The only other possibility has 180 and 270 on $G$. In this case separately test for an overlap of at least $1/25$ in either of the two cells of $Y$. These are the comparisons H0 and H1. Use [the same intersection counts](first.md#credits-and-prices) with only the even octants for H0 or only the octants of quarter 1 for H1. Keep the G shortening in each comparison. In the credit cell the measure is supported on the complement of the singleton union, so 270 leaves no mass on $G$. Everywhere else the coverage by 180 or 270 on the specified portions still permits omission of 70. This proves compatibility.

All seven comparisons are positive for every parity string in each D tuple. Hence `001` is excluded. In `011` both 180 and 270 use $G$ and neither overlap on $Y$ reaches $1/25$. The whole digits in each cell are distinct. At 150 the fifth digit left by 10, 30, 60 and 270 must also be the fifth digit left by 10, 30, 40 and 270. This forces 60 and 40 to agree modulo 5. At 100 the fifth digit is the same as at 150, but coincidence modulo 25 would itself give the prohibited overlap.

## Verification

The [verifier](outside180.py) evaluates [56 vectors](outside180/) on the original grids. The [transcript](outside180.txt) records 5,726 tests including 1,925 double events, and 121 sets of ordinary widths in region 0. The smallest normalized lower bound, multiplied by $10^{15}$ and rounded down, is **7,729,064,541**.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags for direct checks of the virtual prices.

~~~sh
python3 -Bu outside180.py "$NOTE25" "$UPDATE"
~~~
