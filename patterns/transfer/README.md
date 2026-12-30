# Four certificate lists for twelve positions of 88 and 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Under the [hypotheses of the parity comparison for 280](../even280T/README.md), four of the [stored lists](../even280T/weights.gz) suffice for all twelve normalized positions. This gives another verification of that comparison. It adds no excluded configurations.

| Quarter of 88 | Source list | Region and half of 420 checked with this list |
|---:|---|---|
| 0 | `0-00` | 00, 01, 10 |
| 0 | `0-11` | 11 |
| 1 | `1-00` | 00, 01, 10, 11 |
| 3 | `3-00` | 00, 01, 10, 11 |

Keep all test choices, orders and integer multipliers of the source list. For each target check its own projected addresses and physical positions. Changing the position of 420 changes marks at 7. The retained supports of 150 and 210 and the bands determined by the individual lengths at 5 stay fixed. The [verifier](check.py) checks equality of the complete mixed price requests, test by test, before reusing the computed prices. It recomputes the target's weighted comparison, including the pure and high terms, the permitted residues for the price maxima and the additional credit. Every target must have its own strictly positive floor.

The minimum in units of $10^{-15}$ occurs at `0-11` and equals 1360860624 in [fast mode](fast.txt) and 1360860625 in [signed mode](signed.txt). The number of mixed price requests, deduplicated within each source and then summed, drops from 1062 to 395. The number of regional tests counted across all targets increases from 1062 to 1137. These counts do not measure elapsed time.

Use [the same inputs and evaluators](../even280T/README.md) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -B check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
