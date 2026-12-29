# An odd class at 270 throughout the twelve pairs when 88 is absent or even

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates **270 has a private point and lies in the progression modulo 6 of 30 or of 42**. In particular its residue is odd.

## Proof

If 40 and 28 agree modulo 4, apply [the comparison with 112 on either half](../small270F/README.md). Otherwise [100 agrees with 28](../end1110Y/README.md) and [112 is in the half of 28](../allT/README.md). The two keys are `1002` and `1102` according to the half of 60.

For each of the nine tuples take the [T](../allT/README.md#reduction-and-comparisons) or [D](../bothD/README.md#proof) calculation for that key. Suppose 270 is absent or on the small parity. Replace the last digit by 3. As in the preceding comparison, this changes only its maximum charge, now taken over transformed odd addresses modulo 6. The physical length of 270 is unused and the charge of 198 is unrestricted. In particular the unrecorded ternary digits of these two classes require no separation.

We can reuse [earlier vectors](../nextFour/README.md) from tests in which 112 was in the opposite half. The vector specifies tests, orders and multipliers. Its former numerical margin is discarded. Recompute every charge with 112 in the half of 28, including [its physical length at octant zero](../t355/aligned/README.md#address-of-112). The four parity pairs at 352 and 448 include nominal choices for missing classes. All 72 margins are positive. As before, 270 is necessary, removing a redundant class would preserve all hypotheses, and a class in the progression of 6 could not have a private point.

## A consequence for private points

The [exchange at 270](../allT/exchange.md#exchanging-a-class-with-two-larger-moduli) now applies regardless of the positions of 40, 60, 100, 198 and 256. Changing 270, 540 and 810 preserves the hypotheses here. The forbidden projections modulo 270 include all even residues.

* If 540 is absent or even, the private points of 270 meet both odd classes modulo 4.
* If 810 is absent or even, the private points of 270 meet at least two residues modulo 81.
* If both are absent, or all those present project to the same even residue modulo 270, then in each odd residue modulo 4 the private points of 270 meet at least two residues modulo 81.

Indeed, a single row or column containing all private points would allow the corresponding larger modulus to take its place, moving 270 to the forbidden projection if necessary. In the last case one row together with one column cannot cover all private points by the same exchange using both moduli.

## Reproduction

The [verifier](verify.py) uses 20 archived vectors in [72 comparisons](replay.txt). Each line lists the tuple, key, string at 112, 352 and 448, source vector and normalized lower bound at scale $10^{15}$ rounded down. The minimum is **48,361,406,759**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
