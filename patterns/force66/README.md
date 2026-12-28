# An odd class at 66 is necessary

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and [the eight-word reduction](../joint0003/README.md). In every such cover **66 occurs with residue 3 or 5 modulo 6 and has a private point**. Moreover, the residues of 22 and 66 differ modulo 22.

In fact the only remaining words with 66 even or absent are `0100300` and `0100500`. We exclude these below, including their [four deferred geometries](../quarter66/README.md). A redundant class could be discarded, so 66 has a private point. The class at 6 already covers the third odd progression. Agreement with 22 modulo 22 would make 66 redundant. The [six remaining words](audit.txt) allow either progression of 66 when 88 is odd.

## Additional consequences

Work in the original coordinates.

* **For any admissible multiple $m$ of 22 other than 22 and 66, removing 22, 66 and $m$ leaves gaps in at least three residues modulo $m$.** Otherwise cover one such residue with 22 and the other with $m$, omitting unneeded classes. We may insert $m$ if absent. This leaves 66 out of a cover with the same fixed frame. In particular, if 88 is absent, the private points of 22 and 66 together occupy at least three residues modulo 88. Here the two classes are disjoint, so the gaps are precisely these private points.
* **If an admissible proper multiple $m$ of 66 is absent or has even residue, the private points of 66 occupy at least two residues modulo $m$.** Otherwise put $m$ on the sole such residue. If $m$ was even, cover its old class with an even class at 66. If it was absent, omit 66. This contradicts the theorem in either case. For $m=198$ this forces at least two of the three lifts of 66.
* If 88 is absent or even, the [earlier result](../joint0003/README.md) locates 66 in the progression of 42 and gives a private point of 22 there. In particular, if 66 lies in the progression of 30, then 88 is odd and has a private point. Otherwise we could remove a redundant 88 without moving 66.

## The two small regions

Use the [same 35 geometries](../loss0100/README.md#geometry) and the [joint placements and binary savings](../joint0003/README.md#joint-placements). Charge 10, 22, 28, 40, 70 and 88 on both large regions. Charge 30 and 60 in region 0, and 42 in region 1. The class at 66 pays in region 3 or 5, with a nominal small destination available for an absent class. A nominal destination never creates an additional compulsory length here.

For **every geometry** the first three cases use `N`, `A` and `C` of the joint placement table, allowing both small placements of 66 in each. For clarity, `N` does not put 150 in region 0. In `A` the class at 150 is in region 0 and 100 is on the small parity. In `C` the class at 150 is in region 0, 100 is on the large parity and 250 on the small one.

The remaining case `F` puts 150 in region 0 and both 100 and 250 on the large parity. Use a single destination for 198. An absent class may be charged outside region 1. For `333D`, `333T`, `555D` and `555T` use the [binary quarters](../quarter66/README.md). In the other 31 geometries the first digit of the prefix gives the destination of 66. The letter `x` puts 198 outside region 1, `y` puts it in region 1 and `F` leaves it unrestricted. There are three unrestricted files, `3F-00`, `3F-01` and `3F-331B`. Every remaining combination of geometry and small region has separate `x` and `y` files. The label at 198 remains in the list of 517 mixed labels. The location restriction applies after summing all weighted prices.

## Exhaustion and verification

Count the 2,048 tuples at 108, 162, 486, 96, 192 and 256, the sixteen triples at 100, 150 and 250, the two destinations of 66 and the four of 198. Of these 262,144 assignments, 262,112 are handled here and 32 are deferred. The [integer replay](replay.txt) groups cases with identical restrictions, maximizing over any free destinations. Its 226 files use 12,015 tests and 34,777 shape records in 1,105 comparisons. The [independent rational calculation](confirm.txt) uses the combined maxima within each file. The minimum normalized margins in units of $10^{-15}$ are 760571657 and 760571658, both in `3y-555B`. They are positive, as are [all deferred margins](../quarter66/confirm.txt). A cover would require a nonpositive margin in one of these comparisons.

The [audit](audit.txt) also enumerates the 1,024 physical orientations of the deferred assignments before the binary normalization and checks 717,696 cases for the bounds in binary quarters. Across the two folders there are 280 files and 16,611 regional tests. This excludes both words and proves the theorem under the stated assumptions.

## Reproduction

Use the [two external directories](../choice389/README.md#replay) and run both verifiers here and in [quarter66](../quarter66/README.md#verification) before the audit. The `check.py` and `audit.py` commands accept `--fast` with the Note 25 integer helper. The `confirm.py` commands use a [separate optional accelerator](../loss0100/FAST.md) for `--fast`. The last line is an optional numerical search with the [solver dependencies](../priorities/README.md#replay).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 6
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu audit.py "$NOTE25" "$UPDATE"
python3 -Bu ../loss0100/search.py "$NOTE25" "$UPDATE" /tmp/new-66 --force66 N-333T C-1S 3y-555B 5x-10
~~~
