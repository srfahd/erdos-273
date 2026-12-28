# The first 31 certificates for 355T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

The last triple is now excluded both by [a stronger overlap estimate and a joint address check](joint.md) and by [splitting the binary coordinate of 112](aligned/README.md). Together with either argument the first 31 certificates exclude the entire tuple.

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the six destinations](../opposite/locations.md#conditional-theorem) in the order 108, 162, 486, 96, 192, 256. Here `355T` means exactly $(3,5,5,5,5,3)$. This was one of two surviving tuples of `35X`.

**The only possibility left by the tests below is `1110Y-LSL`.** The halves of 40, 60 and 100 are all opposite the half of 28. The classes at 270 and 198 lie in regions 0 and 1 respectively. The parities of 112, 352 and 448 are large, small and large. These are transformed coordinates, so 352 has an even residue in the original coordinates.

In particular 112, 352, 448, 198 and 270 all have private points. If any one were missing, it could be charged at an excluded nominal destination with the other placements fixed. A redundant class could be deleted. In the case of 198 or 270 choose a region different from its forced region, using the [orientation partition](../more70/README.md#comparison).

**The class at 88 also has a private point.** If it is absent or redundant, remove it if present and replace 352 by the unique class at 88 containing the old 352. This covers all its points because $88\mid352$. The new 88 is even, so the hypotheses and the six destinations remain valid. This contradicts the necessity of 352. In particular 88 and 352 are disjoint, as are 112 and 448, since intersections would make the larger class redundant.

## Verification

Use the [same row and column deletions, prices and parity convention](../opposite/locations.md#comparisons-with-two-small-ternary-destinations). In region 3 remove nine rows for 108. In region 5 remove three rows for 162 and one for 486. On each remaining row remove one column in region 3 and thirteen in region 5 for the specified binary deletions. The small-region areas are $18\cdot47+27\cdot15=1251$ and $50\cdot35=1750$. The two large regions each have 81 rows.

The [verifier](check355.py) checks that the 31 files cover every pair of an orientation and a parity triple exactly once, with the single stated exception. A missing parity letter leaves that parity free. In `1110Y` the file `S` covers all four triples starting with `S`. The files `LLL`, `LLS` and `LSS` cover three others. The [exact replay](replay.txt) checks 2,449 regional tests including 1,001 double events and audits 916 sets of widths. The smallest normalized margin, multiplied by $10^{15}$ and rounded down, is 458,133,289 in `1110Y-LLL`.

The fourteen orientations have unequal multiplicities. Only one of the 128 normalized choices for the halves, quarter and two ternary destinations belongs to `1110Y`. This first step removes 127 choices for this tuple. The [combined count](../thirds0103/remaining.py) now uses the exclusion of the last choice as well.

## Failed comparison and reproduction

For the remaining triple the [probe](probe.py) recalculates the signed margin of [155 tests with fixed integer weights](failed/355T-1110Y-LSL.json). The [margin](probe.txt) in the same units is $-4457855630$. Here `PASS` verifies that the attempted comparison fails. The inventory counts only the compressed certificates, using the binary split for this triple. The [stronger comparison](joint.md) succeeds even with this same vector. It gives no bound on what other tests or weights can achieve.

Use the [two external inputs](../choice389/README.md#replay) and run from this directory. Both commands also accept `--fast --paired` for the optional integer accelerators.

~~~sh
python3 -Bu check355.py "$NOTE25" "$UPDATE"
python3 -Bu probe.py "$NOTE25" "$UPDATE"
~~~
