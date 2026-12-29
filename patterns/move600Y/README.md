# Locating 400 and 600 with 180 in region 1

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose 750 belongs to the progression of 30 modulo 6 and 180 to that of 42. Then **400 differs from 28 modulo 4 and 600 belongs to the progression of 30 modulo 6**.

The [remaining positions](../next180Y/transfer.md) give code `110` with 750 in region 0. By [the large parity comparison](../large600Y/README.md), 400 and 600 both have odd residues. Both have [private points](../parityY/README.md), so 600 cannot lie in the progression of 6. The half of 28 uses even $q$ on the transformed large parity $x=2q$.

## Physical lengths and price addresses

Use the [joint comparison](../next180Y/README.md) with 750 in region 0. Keep the four even octants $j$ of 336 in region 1 separate. Optionally mark 400 at octant $p$ or 600 at quarter $h$ in region $w$. The following changes also apply in code `001`, where the ternary third of 180 misses the ninth of 270 in region 0.

* As $400=16\cdot25$, it contributes $1/25$ at 5 on $q\equiv p\bmod8$ in both large regions. Sum its mixed prices at transformed address $2p\bmod8$.
* As $600=8\cdot3\cdot25$, it contributes $1/25$ at 5 on $q\equiv h\bmod4$ in region $w$. Sum its prices at the unique address modulo 24 congruent to $2h$ modulo 8 and to $w$ modulo 3.

For each mark use these lengths in the mixed discounts and in the high and pure terms before sorting, keeping the previous counts outside the common digit. For an unmarked class retain its unrestricted charge and omit its length. The two marks are constant in the ternary direction within each region, so neither the earlier symmetry for `001` nor the 81 relative placements considered in `110` change.

The verifier also supports an optional mark at 196 for subsequent comparisons. The parameter $-2$ leaves it unmarked, as in all 44 comparisons here. The parameter $-1$ tests the original even parity by maximizing over the odd transformed addresses modulo 4 with no added length. Otherwise, for $d=0,1$, take the address $2d$ modulo 4 and add $1/49$ to the sum at 7 in both large regions on $q\equiv d\bmod2$, since $196=4\cdot49$. Use this term only in the high and pure bounds.

## Credit on the odd half of region 0

Write $Y$ for the ninth of 270. The ordinary excess occurs only on $Y$ in quarter 1. Its mean there in thousandths is

$$
e=96+20[p\equiv1\bmod4]+40[w=0,\ h=1],
$$

where each indicator is zero if its mark is unused. The factor 20 arises because 400 uses only one of the two octants in that quarter. Off $Y$ the sum in quarter 1 is at most $896+80=976$. On even $q$ in `001`, 180 and 270 never contribute on the same row, so no additional excess can arise.

Use the [two possible digits of 270](../G270Y/README.md). Take the lesser of the following two total additional credits over tests in region 0. As in the previous comparison multiply each stated amount by $9v/(24\cdot81\cdot(1000-i))$ for a test of weight $v$ and cap $i/1000$ at 5.

* For the digit of 40 the repeated whole digit gives a credit of 200 throughout quarter 1 on $Y$. Add $200-e$ if the test contains this quarter.
* For the digit of 100 the two distinct children at 100 and 150 are covered in quarter 3 on $Y$. Add 80 if the test contains that quarter, replacing 80 by **96** when the test contains the entire odd half. Indeed each of 250 and 750 supplies a leaf of length 8 throughout region 0. A leaf outside the digit of 40 is covered by a whole digit on $Y$ in quarter 3. A leaf with the digit of 40 is covered in quarter 1 on a fixed other ninth. These are separate contributions to the sum of lengths minus the length of the union, even if the leaves coincide. The cells used for the latter saving lie outside the ordinary excess.

All credits leave at least 800 thousandths in the credited cells, as required by [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds). In particular quarter 3 on $Y$ has at least 896 before subtraction and quarter 1 on $Y$ has at least 1096. The marks can only increase these nominal sums.

## Verification

The [verifier](verify.py) first considers $p=0,2,4,6$ with 600 unmarked. This excludes every even octant at 400. It then tests 600 in each quarter of region 1. Only for quarter 1 does it distinguish the four odd octants at 400. The [44 positive margins](replay.txt) contradict the required nonpositive bounds.

Each row gives $10w+h$ for 600, the octant $p$ for 400, the octant $j$ for 336, regional tests, grouped events and normalized margin at scale $10^{15}$ rounded down. The code $-2$ denotes an unmarked label. Seven vectors give 4,652 regional tests including 1,272 grouped events. The minimum margin is **2,361,764,662**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
