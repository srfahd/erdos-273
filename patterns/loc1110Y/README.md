# One orientation left when 40 and 100 differ from 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose that 40 and 100 **both differ** from 28 modulo 4. Then

* **60 also differs from 28 modulo 4.**
* **270 lies in $R_0$.**
* **198, 330, 378 and 396 lie in $R_1$.**

Each of these six classes has a private point. The conclusion holds on all [nine tuples](../thirds0103/status.md#counting-the-remaining-assignments). The only key still possible under the extra condition on 40 and 100 is `1110Y`. The argument does not eliminate that key.

## The binary choices and the two progressions

The [orientation theorem](../allT/README.md) fixes 112 in the half of 28 and locates 270 in $R_0$ or $R_1$. Both [60 and 270 are necessary](../private60/more/README.md). If 60 agreed with 28, [the exclusion of 1010Y](../common180T/conclusion.md) would put 270 in $R_1$. This would be `1011`. In this case [198 is in region 1](../zero1011/README.md), the [first seven tuples](../one1011/README.md) are impossible and [the last comparison](../finish1011/README.md) eliminates the two others. This proves the assertion about 60.

Suppose 270 is in $R_1$. This gives `1111`. The [D exclusions](../bothD/README.md) eliminate both tuples with odd 256. In all seven T tuples [198 lies in region 1](../zero1111/README.md) and [330, 378 and 396 do too](../loc1111/README.md). Now use the following partition.

1. For `330T`, `331T`, `335T`, `551T` and `553T` the [six alternative positions at 180](../odd1111T/README.md) and [position 000](../even1111T/README.md) exhaust all choices.
2. In `333T` and `555T` the [digit of 60](../twins1111/README.md) is that of 70. In `555T` [the half of 396](../last555T/README.md) eliminates the last possibility.
3. In `333T` [180 must lie in the half of 28 in region 0](../oddTwins1111/README.md). The [remaining addresses](../evenTwins333/README.md) leave sixteen pairs of octants of 336 and 400. For each pair [the ninth of 540](../ninth540/README.md) gives a contradiction, including absence and both coincident and distinct ninths in region 1.

This proves that 270 lies in $R_0$. The [earlier result for 198](../allT/README.md) puts 198 in $R_1$ with a private point.

## Three further classes

In `1110Y` use the [D grids](../bothD/README.md) and [T grids](../allT/README.md) with 112 at octant zero. Thus in transformed coordinates $x=2q$ the half of 28 is even $q$, 40 uses quarter 1 and 60 and 100 use odd $q$. Keep the ordinary full price of 70 and the double event for 70 and 210 in region 1 when admissible. Use [the overlap bound in region 0](../t355/joint.md#recovering-the-overlap-at-5) on its 81 rows except in `330T`. In `330T` use only the ordinary excess of 88 thousandths on the intersection of quarter 1 and the ninth of 270, retaining eight rows there as in [the one-row reduction](../allT/README.md#reduction-and-comparisons). Keep the [support bound for unlisted labels](../tail355/README.md). Leave the charges of 180, 240, 336, 352, 420 and 448 unrestricted.

Apply [the regional maximum](../loc1111/README.md#proof) successively at 330, 378 and 396. For each, consider absence or a placement in regions 0, 3 or 5. Maximize its price after summing across all tests at each compatible residue modulo the greatest common divisor with 24, respectively 6, 6 and 12. In `333T` and `555T` consider the three regions separately at 396. Previously located classes are restricted to region 1. No further physical length from these labels is used.

Each resulting lower bound is positive, which contradicts a cover. If the class were absent or met no free points, one could use any tested nominal position. If it were redundant, removing it would preserve the hypotheses. This proves the remaining assertions.

## An exchange at 270

The [two-lift argument](../allT/exchange.md#exchanging-a-class-with-two-larger-moduli) for 270 now has the stronger forbidden set consisting of **every residue outside $R_0$**. Its hypotheses on 40 and 100 survive changes at 270, 540 and 810.

In particular, **if 540 is absent or outside $R_0$, the private points of 270 meet both halves modulo 4 and 270 differs from 60 modulo 5**. Otherwise, if all private points met just one half, move 540 to that half of 270. Remove 270 if 540 was missing, or move 270 to the projection of the old 540. The old classes were disjoint in the latter case. This gives a cover contradicting the location of 270. Finally, agreement with 60 modulo 5 would put the entire half of 270 opposite 28 inside 60, since both classes lie in $R_0$.

## Reproduction

The [verifier](verify.py) checks 31 vectors with 2,813 regional tests, including 820 double events. It checks 376 sets of width parameters. The smallest normalized margin in the [transcript](replay.txt), multiplied by $10^{15}$ and rounded down, is 13,834,338,743.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use the [combined replay](../thirds0103/status.md#reproduction) for the preceding results.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
