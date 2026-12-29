# Locating 330 throughout the twelve pairs when 88 is absent or even

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates **330 lies in the progression of 42 modulo 6 and has a private point**. Its digit modulo 11 differs from those of 22 and 66.

## Proof

The [regional partition](../loc198F/README.md) leaves 36 nominal assignments. On every tuple these are `0100Y`, `0110Y`, `1000Y` and `1100Y`. The first three bits give disagreement with 28 modulo 4 at 40, 60 and 100. In all four, 270 lies in region 0 and 198 in region 1.

Use the comparisons for [010 and 011](../one198F/README.md), [100](../large100F/README.md) and [110](../large1102/README.md) on the same nine tuples. Include the length of 270 on its ninth in region 0. Keep the ordinary excess of 48 in `1100Y` and no excess in the other three. Restrict the address of 198 to region 1. Use 112 on the large parity when the first bit is zero, and in the half of 28 at normalized octant zero including its physical length when the first bit is one. Leave 352 and 448 unrestricted.

Suppose 330 is missing or outside region 1. For each of its six addresses $r$ modulo $\gcd(24,330)=6$, sum the weighted charges for 330 over tests containing that address. Replace the maximum of the six sums by the maximum over addresses for which $3(r\bmod 2)+(r\bmod 3)$ belongs to the indicated set. No physical length of 330 is used.

* In `333T` with `0100Y` or `0110Y`, and in `555T` with `0110Y`, use separate sets `0` and `35`.
* In the other 33 assignments use `035` in one comparison.

These choices exhaust the possible destinations of 330 outside region 1 that hit free points. A missing class, or one missing all free points, can be given a nominal destination in these sets. Every bound is positive, contradicting the nonpositive bound required of a cover. Removing a redundant class at 330 would preserve the hypotheses. Finally, 330 is divisible by 22 and 66, and its location gives agreement with 66 modulo 6. Either equality of digits modulo 11 would therefore imply containment.

This proof does not distinguish the digits of 198 and 330 modulo 11.

## Reproduction

The [verifier](verify.py) uses 39 vectors containing 2,438 tests and 830 grouped events. The [transcript](replay.txt) lists tuple, key, set of locations at 330, regional tests, grouped events and normalized lower bound rounded down at scale $10^{15}$. The minimum is **19,769,709,907**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
