# Both lifts of 40 in all 35 geometries

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The private points of 40 meet both lifts modulo 16 of its residue modulo 8, separately in each of the progressions of 30 and 42 modulo 6. The digits of 10, 30, 40 and 70 modulo 5 are pairwise distinct. In particular 240 must occur and have a private point.**

The [initial comparison](../private40/README.md) proves the result on `333T` and `555T`. Apply the same three comparisons in each of the remaining 33 geometries, using the [common digit and regional private points](../more210/README.md). In particular we use no exclusion that relies on the conclusion about 40.

## Changes after row deletions

Use the [retained rows, placement constraints and sorting rule](../more210/README.md#changes-when-a-large-region-loses-rows). For each large region let $n$ be the number of retained rows, with $77\le n\le81$. Every retained row has full binary width before the test.

1. For `shared` suppose the digit of 40 equals the common digit $G$ of 70 and 210. In a test on the quarter of 40 the same [containments and vanishing extra discounts](../private40/README.md#excluding-a-shared-digit) hold on every retained row. Keep both target prices outside those tests as before.
2. For `without0` and `without1` retain just one lift of 40 in the indicated region. Forego the compulsory term of 40 and its contribution to the excess in this region. Since the lift occupies exactly 16 columns of **every** retained row, its [restored charge](../private40/README.md#restricting-40-to-one-octant) uses $16n$ cells, precisely the part of binary rank at least four. The earlier order and sublist argument applies without change. The verifier checks the histogram against the full test and the intersection predicate against the list of compatible positions.

For each cut use the [fourteen cases](../more70/README.md#comparison). The [verifier](check.py) requires exactly 462 files in each comparison. As in that calculation a `t` record indexes an order and test from the concatenated `p` records for the same key and comparison on `333T` and `555T`. The weights and all prices are evaluated for the current cut. There are 1,047,552 assignments before normalization for these 33 grids in each comparison.

## Results

The [replay](replay.txt) contains 86,108 regional tests in 1,386 files. Each line gives the comparison, case, number of tests, provisional floor, lower bound after restoring one lift and lower bound after restoring the full class. In `shared` the three numbers coincide. All margins are in units of $10^{-15}$.

| Comparison | Minimum after restoration of one lift | Case |
|---|---:|---|
| Common digit with 40 | 7,910,309,475 | `11-1110Y` |
| One lift in region 0 | 318,028,341,431 | `1S-1110Y` |
| One lift in region 1 | 50,804,997,431 | `1S-0112` |

These margins prove all three contradictions. The [insertion of 240](../private40/README.md#consequences) preserves every defining placement and applies verbatim.

In the last column of either restriction comparison, the full class is charged without taking the extra discounts it would allow. The weaker estimates remain valid and a positive bound rules out the entire case. This happens for 26 distinct cases, counting a case only once if both regions give a positive bound. Some also follow from other comparisons.

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run from this directory. The [optional accelerators](../digit210/README.md#exact-checks) allow `--fast --paired`.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
~~~
