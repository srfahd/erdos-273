# The final comparisons for 001 on 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` **180 cannot lie in the progression of 30 modulo 6**.

Suppose it does. By [the first exclusion](../next180Y/transfer.md) use code `001`. Write $p,v$ for the octants of 400 and 240 in the [quarter restrictions](../quarter001Y/README.md), $u$ for the quarter of 600 in region 0 and $j$ for the even octant of 336 in region 1. Thus $p$ is odd, $v=3,7$ and $u=0,2,3$.

## Proof

Use [comparison X](../short240Y/README.md#further-uses-of-the-verifier) with 196 on even $q$ and the three marks of 400, 600 and 240. Leave the half of 396 free except when $u=2$, in which case mark 396 on odd $q$ with every possible third. Its region is 1 throughout. Take all four $j$ for every row of the following table.

| $u$ | Restriction on $p,v$ | Treatment of 810 | Comparisons |
|---|---|---|---:|
| 0 | $(3,7)$ or $(7,3)$ | Separate inside and outside region 0 | 16 |
| 2 | All eight pairs | Lesser saving | 32 |
| 3 | $(3,7)$ or $(7,3)$ | Lesser saving | 8 |
| 3 | Other six pairs | Unrestricted | 24 |

For $u=0$ the two indicated pairs suffice by the [quarter restrictions](../quarter001Y/README.md). In every comparison the two alternatives at 270 give additional credits of $104-20[p\equiv1\bmod4]$ in quarter 1 or $48+20[u=3]$ in quarter 3. Use the smaller of the two totals over the tests. These are additions to the ordinary excess. We next justify combining them with the indicated savings from 810.

### An extra twenty-seventh

Use [the position charge at 810](../odd540Y/README.md#using-the-charge-of-810). When outside region 0 replace its unrestricted charge by the maximum over nonzero transformed addresses modulo 6. When inside, take address zero and add a credit of $32b_1+16b_3$ with the [quarter coefficients](../next180Y/transfer.md#updating-the-signed-bounds). Use the lesser saving when testing both possibilities with the same weights.

Indeed, 810 contributes a length of 200 thousandths on one twenty-seventh of the ternary coordinate. In quarter 1 and in octant $v$ of quarter 3 the nominal length before this addition is at least 896. Its addition permits 96 more credit by ordinary excess wherever the old credit was just ordinary excess. The twenty-seventh has a third the weight of a ninth, and octant $v$ covers half a quarter.

To check the additional credits, write $Y$ for the ninth of 270.

* When 270 has the digit of 40, the previous total credit on quarter 1 in $Y$ is 200 per cell. Even if 810 meets that ninth, $1096+200-200-96=1000$. Thus the nominal sum minus both credits is still at least 1000 on the intersection. In particular ordinary excess suffices there.
* When 270 has the digit of 100, the new credit at 810 in quarter 3 is taken only in octant $v$. The credit from 270 in the other octant is disjoint. Choose any supplementary ninths for repetitions against 240 outside both $Y$ and the ninth containing the twenty-seventh of 810. At most two such supplementary ninths are needed, and at least seven are available.

This uses [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds) with no change in mixed discounts or high and pure bounds for 810. The [80 margins](replay.txt) are all positive, contradicting the nonpositive bound required of a cover.

## Reproduction

The [verifier](verify.py) uses seven files with 8,856 regional tests and 2,520 grouped events. The minimum normalized lower bound rounded down at scale $10^{15}$ is **1,169,754,631**. Each row gives $j,p,u$, half of 396, $v$, treatment of 810, tests, grouped events and margin. A half of $-1$ omits the half mark of 396. For 810 the values $-1,0,1,2$ give respectively the unrestricted case, inside, outside and lesser saving.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
