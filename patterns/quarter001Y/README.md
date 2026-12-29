# Quarter restrictions with 180 in region 0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose that 180 belongs to the progression of 30 modulo 6 (region 0).

Write $x=2q$ on the transformed large parity, with 112 in octant zero and 40 in quarter 1. A quarter specifies $q$ modulo 4 and an octant specifies $q$ modulo 8. Write $v,p$ for the octants of 240 and 400 respectively, and $u$ for the quarter of 600.

* **240 is in quarter 3 of region 0 and 600 is in quarter 0, 2 or 3 of that region.**
* If $u=0$ or $2$, **396 has odd $q$** in region 1.
* If $u=0$, then **$p=v+4$ modulo 8**.

## Proof

Use the [code `001`](../next180Y/transfer.md) of 180, the [location of 750](../away750Y/README.md), the [positions of 400 and 600](../first600Y/README.md), [the even half at 196](../next196Y/README.md) and [the odd half at 240 in region 0](../out240Y/README.md). In particular $p$ is odd. The earlier [locations](../loc1110Y/README.md) put 396 in region 1. Let $j$ be the even octant of 336 in region 1.

Apply the following comparisons, each of which gives a positive lower bound for a margin that must be nonpositive in a cover.

1. For $v=1,5$ use [the ordinary comparison X](../short240Y/README.md#further-uses-of-the-verifier) with the length of 240 and ordinary excess. Do not mark 400 or 600, and keep only the previous regional and half constraints on 396 and 336 respectively. These two comparisons force $v=3$ or $7$.
2. Suppose 396 has even $q$. Use [the marks of 400 and 600](../move600Y/README.md#physical-lengths-and-price-addresses) without marking 240. Include the [additional marks of 196 and 396](../next196Y/README.md), using the even half at each, with all possible thirds of 396. Take every $j$, every odd $p$ and each $u=0,1,2$. These 48 comparisons exclude even $q$ at 396 for these three values of $u$.
3. Suppose 396 has odd $q$. Mark 240 as well, using [comparison B](../short240Y/README.md#further-uses-of-the-verifier). For $u=1$ take all four $j$, all four $p$ and both $v=3,7$. For $u=0$ do the same except for the cases with $p=v+4$ modulo 8. This gives another 32 and 24 comparisons respectively. Together with step 2 this excludes $u=1$ and proves the restriction on $p$ for $u=0$.

## Reproduction

The [verifier](verify.py) uses 13 files for [106 comparisons](replay.txt), with 11,258 tests and 3,210 grouped events. The minimum normalized lower bound is **159,731,994**. Each row lists $j,p,u$, the half of 396, $v$, the vector name, the test and grouped event counts and the normalized lower bound rounded down at scale $10^{15}$. Values $-1$ at 336 or 396 omit the octant or half mark respectively, and $-2$ at 400, 600 or 240 leaves that label unmarked.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags for the direct price check.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
