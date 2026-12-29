# Can the original 555T weights be reused?

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Experiment

In the [twelve-pair frame](../trim88/README.md#conditional-theorem) take word `0101100`. Start from the [two distinct digits comparison for 70 and 210](../unionR1L/README.md). The labels [100](../odd100L/README.md), [150](../loc150allL/README.md) and [210](../finish210L/README.md) have the required locations across geometries. Both [traces of 70](../trace70allL/README.md) have private points. Take the two files `111D` and `111E` with the smallest positive margins in that comparison.

Keep the original orders, caps and integer weights. Recompute domain sizes, prices, eligible addresses and the high bound for each of the 19 geometries with the same two full large regions of 81 rows each, using the [usual row and column restrictions](../other210L/README.md). The digit and width comparisons in regions 0 and 1 therefore require no change. Here the suffix D or E of a weight file specifies the third of 198 relative to 126, independently of any suffix in the name of the geometry.

Both [fast](fast.txt) and [signed](signed.txt) give a positive floor only in the original geometry. For example, with 256 moved to the large parity in `555D`, the two fast floors fall from 694082309 and 205307080 to −57746194149 and −78046192513 respectively, in units of $10^{-15}$. A negative floor means the particular comparison fails. It gives no evidence that a covering exists. Reoptimizing the weights changes the result.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
