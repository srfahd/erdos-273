# Excluding narrow rows for 576 in 555D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **In `555D`, if 576 lies in region 3, it occupies the wide block.** Thus five of the seven [row profiles](profiles.md#the-lower-profiles) remain. This is a restriction on physical addresses within this tuple.

## Comparison

By [the private-point bounds](README.md), 432 and 576 are present on the small parity and disjoint. In `555D` the classes of 96 and 192 are in region 3. Together they occupy twelve of its sixteen columns on the narrow rows. A 576 in this block takes all four remaining columns. In particular these rows disappear from the comparison. The [physical enumeration](profiles.py) leaves just two pairs of lower profiles for this event.

| 432 | 576 | Region 3 | Region 5 |
|---|---|---|---|
| 3w | 3n | 18×36, 9×20 | 41×48 |
| 5 | 3n | 27×36 | 32×48, 9×32 |

Remove both classes at their actual addresses, trim the small grids to these profiles and set both final pure charges to zero in **all** regions. The two large grids still have 81 full rows. For every other pure class in a small region, take the minimum of its previous upper bound and the [two counts for a single band](profiles.md#bounds-for-a-single-ternary-band) divided by the common period and rounded up. The preceding upper bound remains valid under deletion. For depths 0 and 1 simply use all remaining rows for the new count.

Use the [ordinary mixed calculation](../bothD/README.md#proof) with the new decreasing widths, retaining the full charge of 70. Recompute the [high coefficients](../trim162/confirm.py) and the [tail support](../tail355/README.md) on the same widths. Neither 432 nor 576 contributes to a singleton length at 5, 7 or 11. The mixed and high comparisons use the row lengths after sorting. The pure comparison also uses the band maxima before sorting. The lower profiles need only hold coordinate by coordinate, as the remaining grid may be trimmed to those lengths.

[The seven remaining keys](../bothD/README.md#proof) give 36 cells after distinguishing the halves of 112 and both parities of 352 and 448. For `0102` and `0112` allow either large half of 112 using L. For `1002`, `1010Y`, `1011`, `1102` and `1110Y` use E. The other parity letters are free. The [verifier](narrow.py) checks multiplicity one and strict positivity on both profiles.

## A failed transfer

The [diagnostic](transfer.py) first tries the previous `1010Y-ESS` weights on each of the thirteen profiles in `333D` and `555D`. The last two columns of the [signed output](transfer.txt) give the normalized margins for [H1 and G270](README.md#split-in-1010y) respectively. Both are negative in every row. The line `PASS` verifies these signs. It gives no feasibility conclusion. In particular `333D` with 432 on 3n and 576 in region 5 has margins of $-96{,}170{,}324{,}981$ and $-89{,}512{,}519{,}125$ on this scale.

In the two profiles of the theorem we instead use new weights and orders without the H1 or G270 refinement. The [first profile](wide/replay.txt) uses 806 tests, including 323 double events, and 415 sets of widths. The [second](strip/replay.txt) uses 813 tests, including 323 double events, and 418 sets of widths. The minimum normalized margins multiplied by $10^{15}$ and rounded down are 40,554,115,332 and 37,220,145,650 respectively.

Use [the two external inputs](../choice389/README.md#replay) and run here. Append `--fast --paired` for the optional accelerators.

~~~sh
python3 -Bu transfer.py "$NOTE25" "$UPDATE"
python3 -Bu narrow.py "$NOTE25" "$UPDATE" wide
python3 -Bu narrow.py "$NOTE25" "$UPDATE" strip
~~~
