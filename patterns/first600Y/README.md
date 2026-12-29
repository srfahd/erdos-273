# Locating 400 and 600 with 180 in region 0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T-ESL` suppose 750 and 180 both belong to the progression of 30 modulo 6. Then **400 differs from 28 modulo 4 and 600 also belongs to the progression of 30 modulo 6**.

Together with [the calculation for code 110](../move600Y/README.md), this gives the same conclusion for either position of 180 under the other assumptions.

## Proof

Use [the position of 180](../next180Y/transfer.md) giving code `001`. By [the large parity calculation](../large600Y/README.md), 400 and 600 have odd residues. Since [600 has a private point](../parityY/README.md), it avoids the progression at 6 and thus belongs to region 0 or 1. In the transformed large parity $x=2q$ the half of 28 uses even $q$.

Apply [the two physical marks](../move600Y/README.md#physical-lengths-and-price-addresses) with their mixed prices, high and pure terms and [overlap credits](../move600Y/README.md#credit-on-the-odd-half-of-region-0). Use 180 on even $q$ in a third disjoint from the ninth of 270. Take the following comparisons.

1. For 400 in each even octant $p=0,2,4,6$, leave 600 unmarked. Distinguish all four even octants $j$ of 336. This gives 16 positive comparisons, excluding even $p$.
2. Consider 600 in region 1 in each of quarters 0, 2 and 3. Use neither the mark of 400 nor that of 336. Retain the half restriction on 336 with its charge at one of the two transformed addresses 4 or 16 modulo 24. This gives three positive comparisons.
3. For 600 in region 1 in quarter 1, use all four odd octants $p$ of 400 and all four even octants $j$ of 336. This gives another 16 positive comparisons.

In all steps the positive lower bound contradicts the required nonpositive margin for a cover in the corresponding case.

## Reproduction

The [verifier](verify.py) uses eight vectors in [35 comparisons](replay.txt) with 4,254 regional tests and 1,380 grouped events. It recomputes all prices and widths even when a vector is reused. Each line gives the code for 600 ($10$ plus its quarter in region 1), $p$, $j$, the regional test count, grouped event count and normalized lower bound rounded down at scale $10^{15}$. Values $-2$ at 400 or 600 indicate unmarked labels, and $-1$ at 336 indicates that only the half is fixed. The minimum is **1,251,211,709**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
