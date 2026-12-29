# Seven further geometries with 270 in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$ and 270 in $R_1$.

**At least one of 40, 60 and 100 agrees with 28 modulo 4** in each of the seven [geometries](../loss0100/README.md#geometry) in the table below. This extends the [exclusion of orientation `111` in `555T`](../last270/README.md).

## Proof

Suppose all three disagree with 28. Use exactly the placements and the twelve representatives of the [joint ninths comparison](../last270/README.md). Replace the grid, pure list, prices and test multipliers for each geometry. Keep the high, pure and mixed discount factors of that comparison.

Indeed **region 1 is intact in all seven cases**. In region 0 every surviving row has full binary width. All 81 rows remain except in `330` and `550`, where the class at 486 removes one. The physical lengths in region 0 are independent of the ternary row because 126, 270 and 378 all lie in region 1. This also applies to the joint correction on the common digit of 70 and 210. Thus every binary strip has the same factors on each retained row of region 0. No correction for a change in the proportions of the nine groups is needed. The [compressed profiles](../columns1100/README.md#simultaneous-rows-and-columns) and pure charges themselves use the surviving row counts throughout.

For suffix `D` put 256 on the large parity when maximizing its price. Suffix `T` has already removed 256 from the price list. Use the usual small-region prices in each of the seven geometries. This gives the following normalized margins rounded down in units of $10^{-15}$.

| Geometry | Tests | [Note 25 kernel](fast.txt) | [Signed kernel](signed.txt) |
|---|---:|---:|---:|
| `333T` | 58 | 27080768641 | 27080768643 |
| `333D` | 47 | 86389877067 | 86389877070 |
| `555D` | 78 | 142679963798 | 142679963800 |
| `335T` | 47 | 101459705426 | 101459705428 |
| `553T` | 69 | 163745729495 | 163745729497 |
| `330` | 54 | 98133912952 | 98133912954 |
| `550` | 59 | 125297070238 | 125297070240 |

The [checker](check.py) uses 412 regional tests and 2,471 further records. All margins are positive, contradicting the nonpositive comparison required for a cover. The [audit](audit.txt) checks the width profiles, changes to the pure lists and ternary invariance of the widths in region 0.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
