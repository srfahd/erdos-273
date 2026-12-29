# A private point of 280 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` and `555T-1010Y` suppose 180 lies in region 0, the progression of 30 modulo 6. Then **280 has a private point in region 0 and agrees with 28 modulo 4**. Its digit modulo 5 is either the common digit of 70 and 210 or that of 100 and 150. It differs from 28 modulo 7. In the first alternative it also differs from 70 modulo 7.

## Proof

Use [the comparison at 240](../last240T/README.md). In transformed coordinates $x=2q$ label the half of 28 by even $q$. Fix 112 at octant zero and 40 at quarter one. Mark 750 throughout region 0, 240 at octant 3 or 7 of that region and 336 at any of the four even octants of region 1. Leave 400 and 420 unrestricted. Use the same physical sums, shortened support of 70 and full prices for 432 and 576. No overlap credit is taken.

Suppose 280 is absent, is on the small parity, occupies odd $q$, or has no private point in region 0. For the last possibility we need to consider only the remaining case of even $q$ on the large parity. We may then drop 280 from region 0 alone, since each point of that part is already covered. The mixed bounds use the ordinary kernel. Give 280 zero charge in region 0 for this last case by using only the other labels in each prefix there. With the label dropped the other increments are bounded by those computed in its presence by [increasing differences](../rederive339/README.md#compression-and-one-hand-calculation). The correction for labels prime to 5 ignores 280. None of the physical singleton sums or high and pure bounds needs 280.

More explicitly, a weighted charge uses a single residue $r$ modulo $\gcd(280,24)=8$. For $r$ odd or $r=2,6$ use every compatible test. For $r=0,4$ retain every compatible test outside region 0. Take the maximum of the eight totals. This allows absence by a nominal choice.

All margins are strictly positive. Hence 280 has the required private point. The digits of 10, 30 and 60 are forbidden by that point, since 60 acts in the half of 28 there. The [five digits](../last240T/README.md#reduction-and-comparisons) leave just the two asserted choices. Agreement with 28 modulo 7 would make 280 redundant, as would agreement with 70 modulo 7 in the first alternative.

The [eight vectors](verify.py) give [64 comparisons](replay.txt) over both octants of 240, the four even octants at 336 and the four parity strings at 112, 352 and 448 on each grid. The 5,216 tests include 2,128 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **19,438,304,542**.

Use [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check virtual prices against the Python implementation.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
