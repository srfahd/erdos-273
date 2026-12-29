# Removing an eighth from the support of 70

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-ESL` suppose that 40 and 100 differ from 28 modulo 4. In the progression of 30 modulo 6 (region 0) consider the half of 28. **The following situations are impossible.**

* Code `001` with 240 in this half of region 0.
* Code `110` with 240 in this half of region 0 and 600 in quarter 2 or 3 of region 0.

Write $x=2q$ on the transformed large parity, with 112 in octant zero and 40 in quarter 1. A quarter specifies $q$ modulo 4 and an octant specifies $q$ modulo 8. The indicated half has even $q$. Use the [two codes](../next180Y/transfer.md) of 180. Let $Y$ be the ninth of 270 and $C,D,G$ the distinct digits modulo 5 of 40, 100 and 70 respectively. Use $F$ for the three children of $D$ modulo 25 other than the two children of 100 and 150.

## Common calculation

Use [750 in region 0](../away750Y/README.md), [400 in an odd octant and 600 in region 0](../first600Y/README.md) and [the halves of 196 and 396](../next196Y/README.md). Mark 196 on even $q$ and, only in `110`, mark 396 on odd $q$ in region 1 with all possible thirds. Follow [the comparison with 400 and 600](../move600Y/README.md) with 336 at each even octant $j$ of region 1. In `001` leave 600 unrestricted and omit its length. In `110` use each of its two stated quarters. Let $p$ be the octant of 400.

For 240 at octant $v$ of region 0 take its transformed price address congruent to zero modulo 3 and $2v$ modulo 8. Add 200 thousandths at 5 on this octant, since $240=16\cdot3\cdot5$. Include this increment before computing the mixed discounts and high and pure bounds. It causes no excess on even $q$ since 180 and 270 have disjoint supports. Retain the [credits on odd quarters](../move600Y/README.md#credit-on-the-odd-half-of-region-0).

For the [count outside the common digit](../full331/README.md#an-additional-discount-off-the-common-digit) in region 0 use three whole digits on $Y$ or the support of 180. Indeed 10 and 30 occur throughout, and [270](../G270Y/README.md) and [180 in this region](../G180Y/README.md) use $C$ or $D$. Elsewhere count

$$
2+[q\equiv1\bmod4]+\frac{1+[q\text{ odd}]}{5}+\frac1{25}
$$

whole digits. This counts 10, 30, 40, 150 and 100 where active, and one leaf in $F$ from [250 or 750](../next180Y/transfer.md). Keep the previous bound in region 1.

## Two possibilities at 240

**N.** If the digit differs from $G$, the [private point of 240](../parityY/README.md) leaves only $C,D$ since 10 and 30 divide 240. On octant $v$ in $Y$ there is overlap of at least 48 thousandths. When the two digits at 240 and 270 agree, they repeat a whole digit. When they differ, the one using $D$ covers the child of 150 and the leaf in $F$. For `001` the same argument applies on all three ninths of the third of 180, disjoint from $Y$. Each credited cell has nominal length at least 856, so the [truncation rule](../odd180Y/README.md#compatibility-with-the-price-bounds) applies. For each region 0 test containing $v$, multiply the [quarter coefficient](../next180Y/transfer.md#updating-the-signed-bounds) by 24 per credited ninth since the octant occupies half a quarter.

**G.** Suppose 240 uses $G$. On odd $q$ the whole digit is already covered by 60, and on octant $v$ it is covered by 240. Thus only three even octants can require 70 in region 0. No extra overlap credit on even $q$ is used. Use [initial interval compression](../rederive339/README.md#compression-and-one-hand-calculation) in the binary direction first. The remaining support is constant over the ternary rows. In a whole test or even half test its length is three eighths of the region. All other binary intervals have dyadic endpoints. Between one quarter and one half of the region their indicators are constant. Consequently the integral on every prefix equals the average for two endpoints at 70, one half and one quarter. These use binary depths 2 and 3. In an even half test the ordinary depth 1 already gives the full tested half. For the quarter containing $v$ the support is exactly one octant, giving depth 4. Tests missing $v$ use the previous comparison.

The [rank-zero correction](../loss0100/README.md#sorting-the-discount) omits 70, and actual price addresses stay fixed. On the excluded cells the measure at 5 avoids $G$, so all high and pure bounds using 70 on $G$ remain valid. Round up each endpoint cost and then their mean.

## Exhaustion

Fix $p=1$ or 3. Replacing $p$ by $p+4$ exchanges two octants inside the same odd quarter. All binary tests contain both or neither, the address of 400 is unchanged, and the other marks in these comparisons are constant on the pair. Thus each sorted band, ordinary excess and correction is unchanged.

Test all four even octants each for $j$ and $v$. In `001` use both digit alternatives for both values of $p$. In `110` use both for $p=1$ and G for $p=3$, since [the other calculation](../even240Y/README.md) excludes N for $p=3$. The [160 margins](replay.txt) are positive. Each contradicts the required nonpositive bound for a cover.

## Further uses of the verifier

For subsequent comparisons the same [code](verify.py) also allows 240 in region 1, adding 200 on its octant only in that region, or outside the large regions with no added length. For 240 in quarter 1 of region 0 use only ordinary excess. For 240 in quarter 3 of region 0 use the following additional credits on top of ordinary excess. There is ordinary excess in the marked octant of quarter 3 on $Y$, and none in the other octant or off $Y$ in this quarter.

* When 270 uses $C$, retain the previous quarter 1 improvement. Option B further credits $52-20[p=v]-20[u=3]$ in quarter 3, where $u$ is the marked quarter of 600 and the last indicator vanishes if unmarked. Indeed if 240 uses $C$ the repeated digit gives 200 on $Y$ in its octant against ordinary excess $96+40[p=v]+40[u=3]$. Divide the difference by two. If 240 uses $D$, take 80 on each of two other ninths of that octant from 100 and 150, which suffices. Other digits of 240 are excluded by its private point since 10, 30 and 60 cover them there.
* When 270 uses $D$, on $Y$ in the octant without 240 it covers 100 and 150. Every leaf at 250 or 750 outside $C$ repeats one of the four whole digits there. If 240 uses $C$, count any remaining leaves in its octant on a different ninth where they repeat that digit. This gives 96 in octant units. When $u=3$, add 40 for 600 on the first cell if outside $C$, or on the second if on $C$. If 240 uses $D$, the 80 from 100 and 150 on each of two other ninths in its octant already suffices for the entire claim. Thus use **48** in quarter units, increased to **68** when $u=3$. Every credited cell retains at least 800 thousandths. In particular with 600 marked in this quarter the nominal length is at least 936 in both cells used for the 136.

As before, take the smaller of the two totals for the two digits of 270 after summing across the tests. In these later applications simultaneous exchange of the two octants of an odd quarter must move **both** 400 and 240 if they occur there.

## Reproduction

Four files give 18,240 regional tests, including 6,400 grouped events. The minimum normalized lower bound rounded down at scale $10^{15}$ is **5,290,775,021**. Each row gives the code, $j,p$, quarter of 600, half of 396, $v$, digit alternative, tests, grouped events and margin. A value $-2$ at 600 or $-1$ at 396 leaves the mark unused.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
