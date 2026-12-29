# Excluding four full O geometries for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering with word `0101100` cannot have geometry `333O`, `335O`, `553O` or `555O`.**

## Geometry

Use the [transformed regions](../routes389/README.md#proof) and write the three digits of each [geometry](../loss0100/README.md#geometry) as $z,z,t$. The classes at 108 and 162 occupy small region $z$ and 486 occupies small region $t$. Suffix O places 96 in region $8-z$ and 192 outside that region. Hence 192 may be charged in 0, 1 or $z$. Keep both parities for 256. These give six nominal choices for each geometry.

Apply the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns). Remove twelve of the widest rows in region $z$ and one in $t$, cumulatively if $z=t$. In region $8-z$ the condition at 96 fixes a residue modulo 32 and therefore costs at most eight columns modulo 256 in each retained row. Discard these columns after removing rows. Overlapping deletions only increase the available widths. Omit 108, 162, 486 and 96 from the remaining prices. The table gives the counts of rows modulo 243 at each width, listed as count times width. Both large regions keep all 81 rows of width 128.

| Geometry | Region 3 | Region 5 |
|---|---|---|
| `333O` | $14\times48+27\times16$ | $54\times40$ |
| `335O` | $15\times48+27\times16$ | $53\times40$ |
| `553O` | $26\times40+27\times8$ | $42\times48$ |
| `555O` | $27\times40+27\times8$ | $41\times48$ |

## Proof

By the [common digit theorem](../unionPortfolio/README.md), 70 and 210 agree modulo 5 and differ modulo 7. The word and the [restrictions on the large regions](../unionPortfolio/README.md#proof) are unchanged from the analysis of `555D`. Thus the [joint high and pure bounds and the grouped mixed prices](../common555D/README.md#joint-bound) apply there. On the small regions use their actual retained widths.

For files marked `a` apply the [orientation and location split](../common555D/README.md#proof). The seven orientations other than 111 and branches A, B and C of 111 give ten comparisons. In D and E classify 270 as S, L or R. A small or missing 270 gives S. In L the ninth of 270 in region 1 has three representatives. Together S and L give another eight comparisons. In R put 270 in ninth 0 of region 0. Keep 198 in region 1 and discard its compulsory length, which allows D and E to be handled together. Files marked `b` use the [seven refinements by 112 and 88](../finish555D/README.md#the-last-seven-comparisons). The binary permutations act on the large parity alone and preserve the permitted regions of 192 and both choices of parity for 256. The ternary permutations are within a large region and preserve these same permissions. No such permutation changes the small regions.

The [verifier](check.py) uses 19 files for `333O` and 19 for `553O`. The two choices of $t$ share weights except for `bQ2` in `335O` and `bS`, `bQ0`, `bQ2` and `bQ3` in `555O`, which have separate files. The weighted demand, pure, mixed, unlisted and high charges and the address maxima are computed for each geometry. Only the weights are reused.

## Verification

@@CHECKS@@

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
