# Three failed weight choices in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Use [the placement of 270 in 555T](../demand270/README.md) under the additional assumption that 70 has no private point in the progression of 30. The trials below concern orientation `111` with 250 on the large parity. We use the [grouped prices for 70 and 210](../demand270/README.md#proof) in region 1, omitting 70 locally in region 0.

| Trial | Placement | [Fast floor](fast.txt) | [Signed floor](signed.txt) |
|---|---|---:|---:|
| L0 | 270 in region 1 on ninth 0, with 126 on third 0 | −89971040030 | −89971040030 |
| R | 270 in region 0 on ninth 0 | −118742852881 | −118742852880 |
| R0 | Same as R with 112 on binary eighth 0 | −97093840876 | −97093840875 |

In L0 add the length $1/5$ at 5 on the indicated ninth of region 1. In R and R0 use the [overlap correction](../other0100/README.md#cases) in region 0. For the last trial also mark one condition at 7 on the prescribed eighth of both large regions and retain that eighth in the mixed comparison. We impose no additional location constraint on 180, 330, 336, 396 or 420.

These floors in units of $10^{-15}$ are exact for the saved weights. They show that the three attempted comparisons fail to give the positive sign needed for exclusion. They give no upper bound on the best attainable margin and no evidence that a covering exists. The [subsequent comparisons](../close270/README.md) cover these placements and the other relative third of 270 in region 1.

## Reproduction

Use the [external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Run with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
