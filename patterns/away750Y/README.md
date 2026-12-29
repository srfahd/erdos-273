# Locating 750 and a private point of 250 in 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` **750 lies in the progression of 30 modulo 6, and 250 has a private point in this progression**. In particular 250 and 750 both differ from 150 modulo 50.

The [earlier comparison](../next180Y/transfer.md) leaves codes `001` and `110` for 180. The [private point of 750](../parityY/README.md) and its odd residue put it in one of the two regions of 30 and 42, denoted by 0 and 1. Suppose it is in region 1.

## Adding two physical lengths

Use the [joint comparison of 180, 270, 336 and 750](../next180Y/README.md#physical-calculation). At 336 keep the maximum of the two compatible charges at transformed addresses 4 and 16 modulo 24, with no physical mark. At 750 use the single transformed address 4 modulo 6. At 400, which has a [private point](../parityY/README.md), take the following alternatives.

* If the original residue is even, use the maximum over odd transformed addresses modulo 8, and write $o=-1$.
* Otherwise put $x=2q$ on the transformed large parity and fix the octant $q\equiv o\bmod 8$, with $0\le o<8$. Take the price at $2o\bmod8$ since $\gcd(400,24)=8$.

Compute each charge after summing prices across all compatible tests. Retain the previous lengths except for two increments at 5. Since $750=6\cdot125$, add 8 thousandths on every cell of region 1. Since $400=16\cdot25$, add 40 thousandths on octant $o$ of both large regions when $o\ge0$. Use both increments in the mixed discounts and in high and pure bounds before sorting. The previous bounds on the mass outside the common digit remain valid. The increments are independent of the ternary coordinate. The two disjoint thirds in `001` still give the same lists. In region 1 allow all 81 choices for the relative positions of 378, 198 and the third of 180.

## Credit in region 0

Write $Y$ for the ninth of 270. No test distinguishes the two octants of a given quarter. The ordinary excess at 5 occurs only on quarter 1 of $Y$. In thousandths its mean over the quarter is

$$
e=88+20[o\equiv1\bmod4].
$$

Indeed the unmarked sum there is 1088 and only one of the two octants can receive the 40 from 400. Off $Y$ the sum on this quarter is at most 928. In quarter 3 it is at most 928 even on $Y$. On even $q$ the 180 and 270 marks never meet and the sum is at most 688.

Use the [previous two alternatives](../next180Y/README.md#saving-on-the-ninth-of-270) with the following additional credit.

* For 270 on the digit of 40 the repeated whole digit gives 200 on quarter 1 of $Y$. Add $200-e$ in tests containing this quarter.
* For 270 on the digit of 100 take 80 on quarter 3 of $Y$ from 100 and 150. When the test contains the whole odd half take 88 instead. The extra 8 comes from 250 in quarter 3 on $Y$ if its digit differs from that of 40, or in quarter 1 on a different ninth otherwise.

These credits leave at least 800 thousandths in each credited cell. The new length at 400 can only increase the nominal sum there. Thus [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds) applies. Multiply by $9v/(24\cdot81\cdot(1000-i))$ for each applicable test of weight $v$ and cap $i/1000$ in region 0. Take the smaller of the two additional totals. All [18 margins](replay.txt) are positive, contradicting the nonpositive bound required of a cover.

## An exchange

The old 250 and 750 classes are disjoint since 250 divides 750 and 750 has a private point. If 250 had no private point in region 0, all its private points would lie in region 1, since 6 covers the remaining odd progression. Put 750 on the intersection of 250 with region 1, a single class modulo $\operatorname{lcm}(250,6)=750$. Put 250 on the projection of the old 750. Every nonprivate point of the old 250 remains covered by an unchanged label by disjointness. This preserves the frame, tuple, string and hypotheses on 88, 40 and 100. The new cover has 750 in region 1, which was just excluded. Thus each of 250 and 750 has a private point in region 0. Agreement with 150 modulo 50 would put such a point in the class of 150, since $\operatorname{lcm}(6,50)=150$.

## Reproduction

The [verifier](verify.py) uses two previous vectors and one new vector, with 1,844 tests and 538 grouped events across the 18 comparisons. The columns give the code, octant or $-1$, weight file, tests, grouped events and normalized margin at scale $10^{15}$ rounded down. The minimum is **5,972,135,262**. A [second calculation](physical.py) expands the individual cells with integer survival numerators. Its [transcript](physical.txt) checks 433 sets of parameters in region 0 and 527 in region 1.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags to check the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
python3 -Bu physical.py
~~~
