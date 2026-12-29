# Private points at 330 in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In all nine tuples **330 and 198 differ modulo 11** and **private points of 330 occupy at least two residues modulo 990**. A private point belongs to just one class of the cover.

For the following twelve entries, all three lifts of 330 modulo 990 contain private points. The letters give the choices at 112, 352 and 448 as in [the digit comparisons](../digit1110Y/README.md).

| Tuple | Strings with all three lifts |
|---|---|
| 333D | ELS, ESS |
| 555D | ELL, ELS, ESS |
| 331T | ELS |
| 335T | ELS |
| 551T | ELL, ELS, ESS |
| 553T | ELS, ESS |

## Common calculation

By [the regional theorem](../loc1110Y/README.md), the orientation is `1110Y`. Use comparison **F** of [the digit result](../digit1110Y/README.md) with its physical lengths, grouped event in region 1, overlap credit, ternary domain and tail estimate. In particular 60 shares the digit of 70 in region 0. Keep the restrictions of 198, 330, 378 and 396 to region 1, the progression of 42 modulo 6. By [the placement of 336](../why336Y/README.md), also restrict the final charge of 336 to a single residue modulo 24 in region 1 in the half of 28. In transformed coordinates this allows exactly 4 and 16. Use no additional length from 336.

Change only the mixed prices in region 1 as follows. There are $n=80$ retained ternary rows in this region in `331T` and `551T` and $n=81$ otherwise. Each test has the same binary width in each of these rows. In particular the [three support comparisons](../lifts330/README.md#omitting-lifts-with-no-private-point) apply with the same mixed labels and the same grouped event as before. The lifts of 330 according to the ternary thirds in region 1 are precisely its three lifts modulo $\operatorname{lcm}(330,9)=990$.

* In the table, use **triple**. If one lift contains no private point, omit 330 in that third. The remaining support on at most 54 rows costs at most $(27A+(n-54)C)/(n-27)$, where $A$ denotes the ordinary mixed price vector and $C$ assigns ternary depth two to 330. Thus a positive margin forces all three lifts. Agreement with 198 modulo 11 would imply agreement modulo 66 since both classes are in region 1. Then 198 would already cover a lift, which is impossible.
* Everywhere else use **single** and **same** separately. If at most one lift contains private points then 330 only needs up to 27 rows, so use $C$ in **single**. If 330 and 198 agree modulo 11, use [the single indicator](../lifts330/README.md#separating-the-supports-of-198-and-330) of the third of 198 in **same**. This switches from the conditional restriction of 330 at 11 outside the third to the full restriction of 198 inside it. The price bound is $A+B-C$, where $B$ omits 330 everywhere. The indicator can be padded to 27 rows even if the deleted row lies in that third. Indeed its marginal is nonnegative, as shown in the cited proof. In both comparisons the remaining $n-27$ rows have ternary rank one, so the endpoint calculation still applies with 53 outer rows.

## Verification

Run the [verifier](verify.py) in this directory with [the two external inputs](../choice389/README.md#replay).

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [transcript](replay.txt) uses `--fast --paired` for the integer accelerators. Use `--cross` with these flags to compare the modified mixed prices with the direct calculation as in [the first application](../lifts330/README.md#verification). At 80 rows **single** and **same** always use the direct calculation. Every line gives the tuple, string, comparison, number of regional tests, grouped tests and normalized lower bound rounded down at scale $10^{15}$.

All 60 comparisons are positive. They use 48 vectors, with 35 reused from the digit calculation and 13 supplied here. There are 5,653 regional tests including 2,164 grouped events. The minimum normalized lower bound at this scale is **915,367,379**. In each comparison the positive bound contradicts the nonpositive bound required of a cover under the tested hypothesis.
