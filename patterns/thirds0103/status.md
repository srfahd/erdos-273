# What remains of 0100103

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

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
* The [two small destinations](../smallpair/README.md) of 96 and 108 differ. The [comparison for 162](../extend355/README.md) puts it beside 108. The [six W comparisons](../extend355/vertical.md) and [five further comparisons](../extend355/pairs.md) put 192 beside 96. Each of the four classes has a private point and the four are pairwise disjoint.
* In region 3, [108 and 162 must use the wide rows](../wide33/README.md), while [96 and 192 must have original residue 10 modulo 16](../wide33/ten16.md) whenever they are there.
* **[256 must occur and have a private point](../private256/README.md).** If 256 is [odd](../pairs550/others.md), 486 lies with 108 and 162, has a private point and is disjoint from all four classes above. If 486 is absent or outside the region of 108, then 256 has even residue and a private point. The private points of each of 108 and 162 then occupy at least two residues modulo 243.
* In `1010Y`, [100 cannot share the digit of 70](../mark100/README.md) modulo 5. This comparison shortens the events of 70 and 210 together in region 1.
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
| 162 outside the region of 108 after the preceding exclusions | 9 | [355T](../t355/joint.md), [eight remaining tuples](../extend355/README.md), [the last orientation of 1111 in 313T](../m396/README.md) and [the six final cells of 1010Y](../fine70/README.md) |
| 192 in region 1 with 256 on the small parity | 6 | [Six W comparisons](../extend355/vertical.md) |
| Other surviving locations of 192 outside the region of 96 | 5 | [Two pairs](../extend355/pairs.md) |
| 486 in region 0 with 256 on the large parity | 2 | [330D and 550D](../fine70/short.md) |
| 108 in region 5, with 486 in region 0 or with 486 in region 1 and 256 on the large parity | 2 | [550T and 551D](../pairs550/README.md) |
| The other three placements of 486 away from 108 with 256 on the large parity | 3 | [331D, 553D and 335D](../pairs550/others.md) |
| **Total** | **2,039** | **9 remain** |

The [six-coordinate check](../opposite/coverage.py) enumerates the [nine tuples](../opposite/coverage.txt) after taking the union. They have the simple form

```math
(x,x,z,8-x,8-x,t),\qquad t=0\implies z=x,\qquad z=0\implies x=3.
```

Here $x$ is either small region, $z$ is any of the four regions and $t$ is 0 for large parity (`D`) or 3 for small parity (`T`). Five tuples remain for $x=3$ and four for $x=5$. Only one projection onto the other five labels admits every nominal destination of 486. For 256 there are two such projections.

| Region of 108 | Large parity of 256 | Small parity of 256 |
|---|---|---|
| 3 | `333D` | `330T`, `331T`, `333T`, `335T` |
| 5 | `555D` | `551T`, `553T`, `555T` |

For a finer count, append the normalized quarter of 40 relative to 28, the halves of 60 and 100 and the destinations of 198 and 270. A swap of the two quarters in a half gives two normalized choices for 40. There are $8\cdot4^2=128$ extensions per tuple. Use the [fourteen keys](../join210/README.md#omission-in-one-region) as a partition of these extensions, weighted by their actual multiplicities. In particular `1013` and `1113` each allow both small destinations of 270 and all four destinations of 198.

The [union calculation](remaining.py) takes the positive full-charge bounds at [40](../more40/README.md#results), [60](../private60/more/README.md#exclusions-with-the-full-class-of-60) and [70](../more420/restore.txt) and the [excluded locations](../more420/projections.txt) of 420. None of the earlier full exclusions removes an additional normalized assignment among the nine tuples. This leaves **1,152 of the initial 262,144**. Distinguishing region and half of 420 gives 9,216 before the individual projections and **7,016 of the initial 2,097,152** afterwards. See [the complete table](remaining.txt).

These are counts on stated projections of the search space. They do not measure progress on the full problem. They do not assert that every listed tuple admits compatible choices of the other digits. Restrictions involving other coordinates, such as the half of 112 or the conditional joint comparison of 180 and 240, are left out of the count.

## An obstruction

The [original failed comparison in 355T](../t355/probe.txt) now succeeds with [a sharper overlap bound](../t355/joint.md). The [original negative margins in 551D](../trials355/README.md#additional-information-from-180-and-240) become positive with the [support bound for unlisted moduli](../tail355/README.md). In `333D-1111` the [transfer of 331D weights](../lift331/transfer.txt) succeeds in fifteen of 24 comparisons. The three positions `000`, `110` and `111` have negative margins for all three tested parity strings. These signs concern the specified weights.

In those nine cases a [second comparison](../g333/README.md) forces 60 to use $G$. Five branches survive that comparison. Position `000` remains for `ELL`, `ESL` and `ESS`, with [two digits left for 180](../g333/README.md#the-digit-of-180-in-000). Positions `110` and `111` remain for `ESL`. This count only concerns these three parity strings of `333D-1111`.

The [local example](example.md) extends the old `555T` whole-region point to 557 congruences meeting the indicated private-point and digit conditions. Its first uncovered nonnegative integer is 21. The all-cap result for that point uses the [earlier whole-region price rules](../quarters1103/octaves.md#a-limit-to-whole-region-tests-even-after-this-saving). Whether `555T-1110Y` can be excluded by combining finer comparisons is open here.

The [inventory](status.txt) counts 8,212 archived certificates and 610,716 regional tests, including alternative proofs. The inventory excludes the failed weights in `trials355` and the separate JSON comparison in `t355`. In the three indexed archives `more40`, `more70` and `more420` a test reference is counted once each time it is used.


## Reproduction

Use the [two external directories](../choice389/README.md#replay). Build the [Note 25 helper](../case375/README.md#replay), the [mixed helper](../loss0100/FAST.md) and the [special price helper](../digit210/README.md#exact-checks). From this directory the following commands compare the archive with new exact calculations and recount the tests. The individual stage pages give commands without accelerators.

~~~sh
python3 -Bu ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100103 --parallel 4
python3 -B status.py | diff -u status.txt -
~~~

To recheck the placement comparisons and their union, append `--placements-only` to the first command. This includes the new address, overlap and width calculations, the signed experiments and the combined count. It uses archived results for the earlier inputs to the count.

The [rank-one calculation at 100](../mark100/README.md#verification) is an additional independent check. Run it separately from `--placements-only`.

Run the additional independent price comparisons separately for [distinct digits](../digit210/README.md#exact-checks), [a shared digit](../join210/README.md#reproduction) and [nested events](../third420/README.md#reproduction), on both `333T` and `555T`.
