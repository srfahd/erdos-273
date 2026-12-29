# Excluding four full B geometries for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering with word `0101100` cannot have geometry `333B`, `335B`, `553B` or `555B`.**

## Geometry

Use the [transformed regions](../routes389/README.md#proof). Write the three digits of each [geometry](../loss0100/README.md#geometry) as $z,z,t$. The classes at 108 and 162 occupy small region $z$, and 486 occupies small region $t$. The suffix B places 96 outside region $8-z$. Thus 96 can be charged in 0, 1 or $z$. Keep both 192 and 256 without address restrictions. In particular 256 can use either parity.

In each small region remove the [widest rows](../rows103/README.md#removing-rows-including-nested-classes), twelve in $z$ and one in $t$, cumulatively if $z=t$. This leaves a valid domain even for nested deletions. The three removed labels are omitted from the remaining prices. The table counts rows modulo 243 of each width modulo 256. Both large regions keep all 81 rows of width 128.

| Geometry | Width 48 in region 3 | Width 16 in region 3 | Width 48 in region 5 |
|---|---:|---:|---:|
| `333B` | 14 | 27 | 54 |
| `335B` | 15 | 27 | 53 |
| `553B` | 26 | 27 | 42 |
| `555B` | 27 | 27 | 41 |

## Proof

The [common digit theorem](../unionPortfolio/README.md) applies to all four geometries. In transformed region 1, 70 and 210 therefore give two compulsory conditions at 7 on the same digit at 5. Use the [joint high and pure bounds and grouped mixed prices](../common555D/README.md#joint-bound) from the analysis of `555D`. Their large-region hypotheses hold here by the word, the [placement of 100](../odd100L/README.md), the [location of 150](../loc150allL/README.md), the [private points at 70](../trace70allL/README.md) and the [location of 210](../finish210L/README.md). Keep the small-region comparisons on the actual widths above.

Use [the same case split](../common555D/README.md#proof) with new weights. The files marked `a` cover the seven orientations other than 111, the three branches A, B and C of 111, and the cases S and L in each of branches D and E. In L the ninth of 270 in region 1 has three representatives. This gives $7+3+2+6=18$ comparisons per geometry. In R the ninth of 270 in region 0 can be normalized to zero. Retain the region of 198 and discard its physical length so that D and E can be treated together. The files marked `b` use the [seven refinements by 112 and 88](../finish555D/README.md#the-last-seven-comparisons) of R. All changes to the binary coordinates are made on the large parity and preserve the allowed regions of the geometric labels. For 96, 192 and 256 the comparison uses every address consistent with the region constraints above.

The [verifier](check.py) uses one file for each first digit and each of the nineteen labels. Weights are shared between the two possible choices of $t$. The verifier uses the retained rows and columns of each geometry to compute the weighted demand and all costs before maximizing over each label's allowed addresses.

## Verification

The [audit](audit.txt) covers 24 nominal geometric assignments per geometry. The case split considers 46,080 placements before the refinement of R. Its 324 nominal R placements give 5,184 refined choices after the additional binary decisions. The 38 files contain 3,232 regional tests. With multiplicity these give 8,612 tests, including 2,044 grouped tests. The audit reconstructs 165,096 physical entries and checks 3,158,400 residue projections.

The smallest normalized floors in units of $10^{-15}$ occur as follows.

| Geometry | Case | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---|---:|---:|
| `333B` | `a000` | 121401374164 | 121401374165 |
| `335B` | `bS` | 87103575452 | 87103575452 |
| `553B` | `bS` | 78544772709 | 78544772709 |
| `555B` | `a000` | 124229695666 | 124229695666 |

All 100 floors are positive, contradicting the nonpositive comparison required for a cover in each case.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 3 | diff -u "$mode.txt" -
done
~~~
