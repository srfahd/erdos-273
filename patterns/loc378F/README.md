# Locating 378 in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates **378 has a private point and lies in the progression of 42 modulo 6**. It differs from 42 modulo 7 and from 126 modulo 126.

## Proof

Use [the 36 assignments](../loc198F/README.md) with 198 in region 1 and 270 in region 0. By [the condition at 60](../end100F/README.md) the nine assignments `1000Y` are impossible. This leaves `0100Y`, `0110Y` and `1100Y` on each tuple. Also [330 lies in region 1](../loc330F/README.md).

Keep [the same physical lengths and parity rules](../loc330F/README.md#proof). Do not use any further restriction on 112. Leave 352 and 448 unrestricted. At 330 and 378 the address modulus is 6. Compute their two charges separately by first summing the weighted prices for each address.

* At 330 replace the unrestricted maximum by the sum at transformed address 4, in region 1.
* At 378 take the maximum over the addresses of regions 0, 3 and 5, allowing a nominal address for absence or no active points.

No length from 330 or 378 is included in the physical bounds. All 27 comparisons have positive margin. They exclude every alternative to region 1. Deleting a redundant 378 would preserve all hypotheses and has just been excluded. The two differences follow from containment since both 42 and 126 divide 378, and the class of 378 agrees with 42 modulo 6.

## Reproduction

The [verifier](verify.py) uses 27 vectors with 2,044 regional tests including 672 grouped events. The [transcript](replay.txt) lists tuple, key, tested regions of 378, regional and grouped counts, and normalized margin rounded down at scale $10^{15}$. The minimum is **56,528,625,757**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
