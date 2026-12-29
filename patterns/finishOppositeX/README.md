# Exclusion of 35X and 53X for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering with word `0101100` admits neither geometry `35X` nor geometry `53X`.**

## Proof

Use [the transformed regions](../routes389/README.md#proof). In both [geometries](../rows103/README.md#the-remaining-word), 108 and 162 occupy opposite small regions. Their destinations are the first and second digits respectively. Keep 486 unrestricted. Before pricing the remaining labels, [discard nine rows for 108 and three rows for 162](../rows103/README.md#removing-rows-including-nested-classes), always taking the widest rows in the prescribed region. Lift the binary coordinate to modulus 256 and the ternary coordinate to modulus 243. Both large regions retain 81 rows of width 128. The small regions now have the following shapes.

| Geometry | Region 3, width 48 | Region 3, width 16 | Region 5, width 48 |
|---|---:|---:|---:|
| `35X` | 18 | 27 | 51 |
| `53X` | 24 | 27 | 45 |

No column is removed. Retain all four prices for 96, 192, 256 and 486, maximizing each over its possible addresses after summing the weighted tests. For the remaining pure labels bound the occupied area in each region by intersecting the initial rectangle for the label with that region's diagram. Use the [small-region profile](../columns1100/README.md#simultaneous-rows-and-columns) on the resulting widths.

By [agreement at 5](../unionPortfolio/README.md), 70 and 210 share a digit at 5 and differ at 7. The two full large regions and the placements of the mixed labels allow the following comparisons to be applied directly in each geometry.

1. Use [the binary orientations and the split of 111](../common555D/README.md#proof). The prefix `a` marks the first seven orientations and the cases `111A`, `111B`, `111C`, `S` and `L`. In S and L, 126 and 198 both lie in region 1. Compare equal thirds and unequal thirds separately. In L also compare all three possible thirds for 270, fixing its ninth within the third by permutation. This gives 18 comparisons. Use [the joint correction and grouped mixed prices](../common555D/README.md#joint-bound) in these comparisons.
2. It remains to treat `111` with 270 in region 0, 250 on the large parity and 126 and 198 in region 1. Use [the seven cases at 112 and 88](../finish555D/README.md#the-last-seven-comparisons), marked with prefix `b`. Keep 198 in region 1 and omit its physical length at 11, so both relations to the third of 126, equal and different, are covered by the same calculation. Use [the stated widths and prices](../finish555D/README.md#widths-and-prices) with the actual shapes and lists of pure labels above.

The two stages exhaust the orientations and locations. In particular S and L in the first stage use one file each per geometry, with all physical widths recomputed for the indicated thirds. The regional costs, high comparisons and address maxima use the actual geometry throughout.

## Verification

The [verifier](check.py) reads 38 files containing 3,110 regional tests. With multiplicity the 50 comparisons use 4,222 tests, including 995 grouped tests. The [audit](audit.txt) checks the split, both grids, all remaining pure prices, 1,580,100 projected residues and 80,460 physical cells.

| Geometry | Minimum [fast](fast.txt) | Minimum [signed](signed.txt) | Case |
|---|---:|---:|---|
| `35X` | 9324627626 | 9324627626 | `a111C` |
| `53X` | 21415152457 | 21415152457 | `a111C` |

The normalized floors are in units of $10^{-15}$. Each comparison contradicts the nonpositive bound required for a cover. This proves both exclusions.

## Index for the whole word

The [geometry index](index.py) counts 2,048 nominal choices of the locations of 108, 162, 486, 96, 192 and 256. It checks the 420 indices of the common-digit comparisons and the final tables of the [fifteen exclusions](index.txt) in both modes. Proofs of the intermediate implications are in the individual directories. The fifteen excluded geometries contain 892 nominal assignments. The remaining twenty contain 1,156. These counts do not measure progress on the full problem.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled. The last integer sets the number of workers.

~~~sh
python3 -B index.py | diff -u index.txt -
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
