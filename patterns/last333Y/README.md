# Finishing 333T in orientation 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In [tuple `333T`](../thirds0103/status.md#counting-the-remaining-assignments), **at least one of 40 and 100 agrees with 28 modulo 4**.

Suppose that both differ. The [orientation theorem](../loc1110Y/README.md) and [half of 112](../allT/README.md) leave `1110Y` with strings ELL, ELS, ESL and ESS at 112, 352 and 448. The [ESL calculation](../finishESL/README.md) eliminates ESL. In [the other three strings](../rest333Y/README.md) only `001` remains with 750 in region 0. Thus the third of 180 misses the ninth $Y$ of 270. Take the four even octants $j$ of 336 in region 1 separately as before.

## A uniform quarter credit

Use the [previous calculation](../rest333Y/README.md#credits-before-810), including the same saving at 810. Write $b_1,b_3$ for the coefficients of one thousandth on one ninth in quarters 1 and 3 of region 0. We can replace the additional credit from 270 by

$$
\min(104b_1,96b_3).
$$

For the digit $C$ of 40 at 270 the old argument gives $104b_1$. Suppose instead that 270 uses the digit $D$ of 100. Let $f$ count how many of the two leaves at 250 and 750 are in $D$ but outside both children of 100 and 150. Every value $0,1,2$ is allowed in this argument.

In quarter 3 of $Y$, count both children and these $f$ leaves against 270, giving $(80+8f)b_3$. In quarter 1 choose seven ninths distinct from $Y$ and from the ninth containing the twenty-seventh of 810 if present in region 0. By the [distinct digits](../digit1110Y/README.md), each remaining leaf repeats either a whole digit or one of the two children there. This adds $56(2-f)b_1$. These credits are on cells with no ordinary excess, the nominal length being 896 thousandths. At most 96 is subtracted on any cell, as required by [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds). None uses the quarter 1 credit at 810.

The sum is affine in $f$. At $f=0$ it is at least $104b_1$, and at $f=2$ it is $96b_3$. This proves the claimed minimum for all three choices.

## The two half marks

In ELS take neither mark below. In ELL and ESS use [necessity of 196](../parityY/README.md) and the [price and length formulas](../next196Y/README.md#proof) for 196 and 396. Those formulas do not require ESL. We make **no parity assumption** on either label.

* Test 196 on the small parity by keeping its maximum over odd addresses modulo 4. On the transformed large parity $x=2q$ test each half $q\equiv s\bmod2$ using address $2s$ modulo 4 and length $1/49$ at 7 on that half in both regions.
* Only when $s=0$, split by the half $h=0,1$ of 396 in region 1. Restrict its maximum over the two available addresses to $4+6h$ modulo 12. On this half in its third add $1/11$ at 11. Use all three choices of the third before maximizing each bound.

Both new lengths enter the high and pure bounds only. This gives one comparison per $j$ for ELS and four per $j$ for each of ELL and ESS. All margins are positive, contradicting the nonpositive bound required of a cover.

## Reproduction

The [verifier](verify.py) uses nine files for [36 comparisons](replay.txt) with 3,324 regional tests and 1,312 grouped events. Each row gives the string, the mark of 196 ($-2$ unused, $-1$ small or $s$), the mark of 396 ($-1$ unused or $h$), $j$, the test and grouped event counts and the normalized lower bound rounded down at scale $10^{15}$. The minimum is **274,680,292**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags for the direct price check.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
