# Using the eighth of 400 in both progressions

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the joint calculation](../batchDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**Only nine of the fourteen tags from the joint calculation remain possible by these comparisons.** Use its [notation](../batchDKX/README.md#normalization-and-physical-coefficients) `qXLihsr` and write $e$ for the eighth of 400. Here $x=2t$ on the large parity and the eighth is $t\bmod8$.

| Tags | Possible $e$ |
|---|---|
| `0XL0042`, `0XL0046` | 1, 3, 5, 7 |
| `0XL2006`, `0XL2046`, `0XL2106`, `0XL2146` | 1, 3, 5, 7 |
| `3XL0172`, `3XL0174`, `3XL0176` | 0 through 7 |

In particular if 88 lies on the half of 28, then 400 must be on the opposite half. Otherwise 352 and 240 occupy different eighths inside the same quarter.

## Proof

Use [all 65 support restrictions and the fourteen remaining tags](../batchDKX/support.txt). For 540 keep only [transformed residues 0 and 11 modulo 12](../right540X/README.md). Each tag gives eight possibilities for the address of 400, which has a private point on the large parity. Append the digit $e$ to the tag and fix the transformed residue of 400 to $2e$ modulo 16. Test every possibility outside the displayed table. There are five tags to test in full and six tags to test on the four even eighths only.

Keep the [physical counts of the joint calculation](../batchDKX/README.md#normalization-and-physical-coefficients). Since $400=16\cdot25$, it imposes a condition of length 40 thousandths at 5 on its whole eighth in either large progression.

* In $R_1$ add this length throughout the eighth, as in [the proof separating 112 and 336](../meet336X/README.md#proof). The total length in this region is at most 488 thousandths. Recompute the intersection credit.
* In $R_0$ use this mark only if $e$ is even. The new lengths on the marked eighth, including the eight thousandths at 250, are 488 and 688. Use the same [ordinary physical coefficients](../grouped40V/README.md) at these lengths. The [two clipped prefixes](../supportDKX/README.md#a-second-clipped-prefix) remain unchanged since both lie on odd eighths.

This uses individual sums, so no additional disjointness of the residues at 5 is needed. Retain the full mixed price of 400 and recompute the bands. Use the second list of the corresponding tag in every comparison. The resulting 64 margins are positive and the table follows.

## Verification

The [verifier](check.py) reuses the [integer lists](../batchDKX/weights.gz) and checks 9,296 regional tests per mode. The least margin occurs at `3XL01322` with floor 110444192 in units of $10^{-15}$ in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [2,014,208 projected addresses and 145,440 cells](audit.txt) together with the complement of the 64 placements. The [direct integration](review.py) checks [7,755 prices on 15 distinct clipped tests](review.txt).

Reproduce [the 65 restrictions](../batchDKX/README.md#verification) and [the exclusion for 540](../right540X/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
