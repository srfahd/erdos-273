# A shared digit of 70 and 210 in 555T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. **In geometry `555T` the residues of 70 and 210 agree modulo 5 and differ modulo 7.** Both classes have [private points in the progression of 42](../../close210/README.md), so they already differ modulo 70 and their odd residues both differ from that of 10 modulo 10. Assume for a contradiction that 70 and 210 differ modulo 5.

Use [the placement and price proof for distinct digits](../README.md) with the following change of domain. In transformed coordinates the classes at 108, 162 and 486 are charged as deletions in small region 5, the classes at 96 and 192 are charged as deletions in small region 3 and 256 is charged on the small parity. A nominal deletion for an absent class can always be made by trimming. In [the domain construction](../../columns1100/README.md#simultaneous-rows-and-columns), on the period $256\cdot243$ this leaves the following widths.

| Region | Retained rows and widths |
|---|---|
| 0, 1 | Each has 81 rows of width 128 |
| 3 | 27 rows of width 35 and 27 rows of width 3 |
| 5 | 41 rows of width 47 |

Indeed the debits on region 3 are at most $8+4+1$ columns on each row. Region 5 loses at most $9+3+1$ rows and one column on each remaining row. This is safe even if deletions overlap. Use [the same partial row refinement](../../trim162/README.md#improving-the-high-cost-on-partial-rows) and compute the pure prices on these widths. All tests on a given placement use the same domain. The full binary widths, ternary rows and compulsory lengths in both large regions are unchanged. In particular both relative positions of 270 with respect to the third of 126 are still considered when 270 is placed in region 1.

The [manifest](../manifest.py) partitions all 256 assignments into 13 cases just as for `333T`. The [exact replay](replay.txt) and the [audit](audit.txt) cover 1,266 tests, of which 414 use the union event. Of 571 distinct mixed price requests, 246 use it. The width audit checks 602 sets of coefficients. The minimum normalized margin is 28986003421 in units of $10^{-15}$ in `555T-1110`. It is positive, which proves the assertion. Consequently the [exchanges for a shared digit](../exchange.md) apply in this geometry as well.

## Reproduction

Use the [two external paths](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../README.md#exact-checks) are unchanged. When using them append `--fast` to the first and last commands.

~~~sh
python3 -Bu ../check.py "$NOTE25" "$UPDATE" 2 --555T
python3 -B ../audit.py --555T
python3 -Bu ../cross.py --555T
~~~
