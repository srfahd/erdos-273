# What remains of 0100103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and suppose 88 is absent or even. The [previous reduction](../quarters1103/README.md) leaves only `0100103`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **Of the four placements of 150, 210 and 250 in the first table, only `F1` remains.** This does not exclude the word. The [other three words](../../README.md#latest-results) have 88 odd.

## What is forced in all 35 geometries

1. [126 lies in region 1](../force126/README.md) and [100 is odd](../force100/README.md). These two earlier comparisons leave 16,384 tuples.
2. [Locating 150, 210 and 250](../locate210/README.md) refines these tuples by the destination of 210. Of the 65,536 resulting tuples, 57,500 are excluded. The rest lie in `P`, `F0`, `C` and `F1`.
3. In `P`, [locate five further classes](../case150/README.md) and [exclude the remaining placements](../close150/README.md) with 30,272 binary and regional extensions. This puts 150 in $R_0$.
4. [Exclude `F0`](../close210/README.md) on all 65,536 extensions of its 2,048 tuples. This puts 210 in $R_1$. Both 70 and 210 have private points there.
5. In `C`, [exclude 198 in region 0](../case150/README.md) and [force six placements](../case250/README.md). The [quarter comparison](../quarters250/README.md) leaves 4,096 tuples with 270 in $R_0$ and two possible orientations. The [final comparison](../strong250/README.md) uses 112 and three simultaneous discounts to exclude them. This forces 250 odd.

All three classes at 150, 210 and 250 have private points. If 750 is absent or even, 250 has a private point in each of $R_0,R_1$.

## Restrictions throughout F1

All statements here still assume the twelve pairs, the external estimates and 88 absent or even.

* [70 and 210 agree modulo 5 and differ modulo 7](../more210/README.md). Their common digit $G$ differs from those of 10 and 30. The class of [70 has a private point in the half of 28 in region 0](../more70/README.md). Thus 420 must occur and have a private point. The [quantitative bounds](../more70/density.md) concern projections of private points.
* The [two lifts of 40](../more40/README.md) occur among its private points in each large region. The digits of 10, 30, 40 and 70 modulo 5 are all distinct. The [three lifts of 60 and nine of 30](../private60/more/README.md) also occur. In particular 180, 240 and 270 must occur with private points.
* If 420 is in region 1 in the half opposite 28, [its digit at 5](../more420/README.md) is $G$. There are also [restrictions from exchanging 30 and 60](../more70/exchange.md).
* The [two small destinations](../smallpair/README.md) of 96 and 108 differ. Both [162 and 192 lie outside region 0](../opposite/locations.md). Each of the four classes has a private point. If 162 is outside the region of 108, then 256 and 486 also have private points.
* In `333T` and `555T`, in cases `1010Y` and `1110Y`, [112 has a private point in the half of 28](../force112/README.md) and differs from 28 modulo 7. The [joint ternary comparison](README.md) gives a further exclusion in `333T` with the additional hypotheses stated there.

## Counting the remaining assignments

There are $4^5\cdot2=2048$ nominal assignments for 108, 162, 486, 96, 192 and 256. The first five have destinations 0, 1, 3 or 5. The last has a parity. The small regions are 3 and 5. A missing label may be given any nominal destination.

| Disjoint exclusion | Removed | Argument |
|---|---:|---|
| 162 in region 0 and 486 in a large region | 256 | [00](../by112/00/README.md) and [01](../by112/01/README.md) |
| 108 and 162 in the same small region, 96 outside the opposite small region | 192 | [Four geometries](../full331/README.md) and [the other four comparisons](../by112/README.md) |
| 108 and 162 in opposite small regions, 96 in a large region | 128 | [35X and 53X](../small96/README.md) |
| 108 large and 162 small | 512 | [LSX](../by112/LSX/README.md) |
| 162 large on the four remaining bases, with 108 or 96 large | 576 | [Union of two comparisons](../small96/large108/README.md) |
| 108 and 162 in opposite small regions with 96 beside 108 | 64 | [Row and column comparison](../opposite/README.md) |
| 162 large on the four remaining bases, 108 and 96 small, excluding only the stated placements | 186 | [Simultaneous comparison](../smallpair/README.md) |
| 162 small with 108 and 96 in opposite small regions, excluding only the stated placements | 98 | [52 comparisons](../opposite/locations.md#comparisons-with-two-small-ternary-destinations) |
| **Total** | **2,012** | **36 remain** |

The [six-coordinate check](../opposite/coverage.py) enumerates the [36 tuples](../opposite/coverage.txt) after taking the union. Six have 162 in region 1, three have 162 in the region of 96, and 27 have 162 in the region of 108. None has 162 or 192 in region 0. Only four projections onto the other five labels admit every nominal destination of 486. For 256 there are eleven such projections.

For a finer count, append the normalized quarter of 40 relative to 28, the halves of 60 and 100 and the destinations of 198 and 270. A swap of the two quarters in a half gives two normalized choices for 40. There are $8\cdot4^2=128$ extensions per tuple. Use the [fourteen keys](../join210/README.md#omission-in-one-region) as a partition of these extensions, weighted by their actual multiplicities. In particular `1013` and `1113` each allow both small destinations of 270 and all four destinations of 198.

The [union calculation](remaining.py) takes the positive full-charge bounds at [40](../more40/README.md#results), [60](../private60/more/README.md#exclusions-with-the-full-class-of-60) and [70](../more420/restore.txt) and the [excluded locations](../more420/projections.txt) of 420. A case is removed once. After the first six coordinates $36\cdot128=4608$ assignments remain. The full bound for 40 removes eight in `331O-1013`. The bounds for 70 remove eight each in `335O-1013`, `551O-1013` and `553O-1013`. This leaves 4,576. The [single remaining orientation in 355T](../t355/README.md) removes a further 127, giving **4,449 of the initial 262,144**. This subtraction applies to just one of the two `35X` tuples. Distinguishing region and half of 420 gives 35,592 before the individual projections and **26,552 of the initial 2,097,152** afterwards. See [the complete table](remaining.txt).

These are counts on stated projections of the search space. They do not measure progress on the full problem. They do not assert that every listed tuple admits compatible choices of the other digits. Restrictions involving other coordinates, such as the half of 112 or the conditional joint comparison of 180 and 240, are left out of the count.

## An obstruction

In `355T` the [only remaining triple](../t355/README.md) has 112 and 448 on the large parity and 352 on the small parity in `1110Y`. The [fixed-weight experiment](../t355/probe.txt) still has a negative margin. This rules out that particular choice of weights.

The [local example](example.md) extends the old `555T` whole-region point to 557 congruences meeting the indicated private-point and digit conditions. Its first uncovered nonnegative integer is 21. The all-cap result for that point uses the [earlier whole-region price rules](../quarters1103/octaves.md#a-limit-to-whole-region-tests-even-after-this-saving). Whether `555T-1110Y` can be excluded by combining finer comparisons is open here.

The [inventory](status.txt) counts 6,935 archived certificates and 488,419 regional tests, including alternative proofs. In the three indexed archives `more40`, `more70` and `more420` a test reference is counted once each time it is used.


## Reproduction

Use the [two external directories](../choice389/README.md#replay). Build the [Note 25 helper](../case375/README.md#replay), the [mixed helper](../loss0100/FAST.md) and the [special price helper](../digit210/README.md#exact-checks). From this directory the following commands compare the archive with new exact calculations and recount the tests. The individual stage pages give commands without accelerators.

~~~sh
python3 -Bu ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100103 --parallel 4
python3 -B status.py | diff -u status.txt -
~~~

To recheck just the placement comparisons in `by112`, `small96`, `smallpair`, `opposite`, `t355`, `large192`, `zero192` and `large256` along with the count, append `--placements-only` to the first command. This uses the archived results for the earlier inputs to the count.

Run the additional independent price comparisons separately for [distinct digits](../digit210/README.md#exact-checks), [a shared digit](../join210/README.md#reproduction) and [nested events](../third420/README.md#reproduction), on both `333T` and `555T`.
