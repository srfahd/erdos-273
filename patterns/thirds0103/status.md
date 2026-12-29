# Proof guide for the exclusion of 0100103

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and suppose 88 is absent or even. The [previous reduction](../quarters1103/README.md) leaves only `0100103`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Only `F1` survives the first partition at 150, 210 and 250. The [final proof](../finish0103/README.md) excludes `F1` and hence the entire word. This forces 88 to have an odd residue and a private point. The [other three words](../../README.md#latest-results) remain open within this family.

The intermediate statements below describe necessary conditions under the assumption that 88 is absent or even. They are used inside the proof by contradiction.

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
* [112 has an odd residue and a private point](../allT/README.md). If 40 agrees with 28 modulo 4 then 60 differs. If 40 differs, then 112 agrees with 28 modulo 4 and differs from 28 modulo 7. The [exchanges with two larger moduli](../allT/exchange.md) give conditional lower bounds on the number of different residues occupied by private points.
* If 256 is odd, [432 and 576 have even residues](../pure576/README.md). Their private points occupy at least 109 and 73 residues modulo 62,208 respectively. Of the [six and seven pairs of lower row profiles](../pure576/profiles.md), [two in 555D are excluded](../pure576/narrow.md).
* In `333T` and `555T` the [earlier calculation at 112](../force112/README.md) applies to `1010Y` and `1110Y`. The [joint ternary comparison](README.md) gives a further exclusion in `333T` with the additional hypotheses stated there.

### When 40 and 100 both differ from 28 modulo 4

* Only [`1110Y`](../loc1110Y/README.md) remains. Thus 60 differs from 28 modulo 4 and 270 lies in region 0. Each of 198, 330, 378 and 396 has a private point in region 1. In that region [112 and 336 have private points](../why336Y/README.md) in the half of 28. Also [330 differs from 198 modulo 11](../lifts330Y/README.md), with private points in at least two of its three lifts modulo 990.
* [The five distinct digits of 10, 30, 40, 70 and 100](../digit1110Y/README.md) determine the digit of 60 as that of 70 and the digit of 150 as that of 100. The classes at 100 and 150 are disjoint modulo 25. The digit of [270 is that of 40 or 100](../G270Y/README.md).
* [The parity comparisons](../parityY/README.md) require 26 classes with private points. In particular 180, 420 and 750 are on the large parity. In region 0, [180 agrees with 28 modulo 4](../odd180Y/README.md) and [uses one of the same two digits as 270](../G180Y/README.md). In region 1, [180 differs from 28 modulo 4](../even180Y/README.md). The [exchange involving 540](../even180Y/exchange.md) gives a disjunction for their private points.
* The [joint comparison of 180, 270, 336 and 750](../next180Y/README.md) excludes `333D`, `555D`, `551T` and `553T`. Thus 256 is even, and in the case of 108 in region 5 the class of 486 also lies in region 5.

* [The remaining five exclusions](../end1110Y/README.md) now give a contradiction in this orientation. In particular [at least one of 40 and 100 agrees with 28](../end1110Y/README.md) modulo 4 throughout `F1`.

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

The [union calculation](remaining.py) takes the positive full-charge bounds at [40](../more40/README.md#results), [60](../private60/more/README.md#exclusions-with-the-full-class-of-60) and [70](../more420/restore.txt) and the [excluded locations](../more420/projections.txt) of 420. None of these earlier full exclusions removes an additional normalized assignment among the nine tuples.

The [seven T comparisons](../allT/README.md) and [two D comparisons](../bothD/README.md) remove the same six keys in every tuple. The keys `0002` and `0012` have weight 16 each, `1010N` and `1110N` have weight 3 each, and `1013` and `1113` have weight 8 each. Thus they remove $9(32+6+16)=486$ assignments. The two D tuples lose four more each by the exclusion of `1111` in [333D](../all1111/README.md) and [555D](../all1111/twin.md). The [exclusion of `1010Y`](../pure576/oct400.md) removes one more from each D tuple. That key fixes the locations of both 198 and 270 as well as the three binary choices. All eight nominal positions of 420 had remained for each of the two assignments. The [four comparisons on the T grids](../common180T/complete.md#exhaustion) exclude `1010Y` in `330T`, `331T`, `335T`, `551T` and `553T`. The first three had eight choices of 420 each and the last two had six each, so this removes a further 36 assignments when 420 is recorded. The [last two T exclusions](../common180T/conclusion.md) remove one normalized assignment each from `333T` and `555T`, with all eight choices of 420 still available in each. Thus the seven T exclusions remove 52 assignments when 420 is recorded.

The [first seven exclusions in `1011`](../one1011/README.md) and the [last two](../finish1011/README.md) remove $9\cdot4=36$ assignments. For `1111` on the seven T tuples, [locating 198](../zero1111/README.md) removes 21. The remaining seven fall to [five exclusions](../even1111T/README.md), [`555T`](../last555T/README.md) and [`333T`](../ninth540/README.md). These steps take the previous 649 down to 585. The [four further exclusions in `1110Y`](../next180Y/README.md) remove one assignment each.

The five remaining instances of `1110Y` have weight one. The [exhaustion of this orientation](../end1110Y/coverage.txt) leaves four keys of weight 16 per tuple. In `0102`, `0112`, `1002` and `1102` the first three bits give disagreement with 28 modulo 4 at 40, 60 and 100. The fourth symbol allows all 16 pairs of destinations at 198 and 270. The [complete count](remaining.txt) uses the older label `330` for `330T`.

| Stage | Assignments left |
|---|---:|
| Nine tuples before the binary restrictions | 1,152 |
| Before excluding `1110Y` | 585 |
| First four exclusions in `1110Y` | 581 |
| [Disjunction at 40 and 100](../end1110Y/README.md) | 576 |
| [198 in region 1 and 270 in region 0](../loc198F/README.md) | 36 |
| [60 opposite 28](../end100F/README.md) | 27 |
| [First three quarters of 112](../quarter112F/README.md) and [last quarter](../last112F/README.md) for 40 in the half of 28 | 9 |
| [40 in the other half](../end110F/README.md) | **0** |

The last two rows use the locations of [330](../loc330F/README.md), [378](../loc378F/README.md) and, where required, [396](../loc396F/README.md). The [separate index audit](../finish0103/audit.txt) includes the four unnormalized quarters of 40, the address of 112 and the parities of 352 and 448. It finds no remaining choice among 73,728. All these counts concern `0100103` only.

## Limits of earlier comparisons

The [original failed comparison in 355T](../t355/probe.txt) now succeeds with [a sharper overlap bound](../t355/joint.md). The [original negative margins in 551D](../trials355/README.md#additional-information-from-180-and-240) become positive with the [support bound for unlisted moduli](../tail355/README.md). In `333D-1111` the [transfer of 331D weights](../lift331/transfer.txt) succeeds in fifteen of 24 comparisons. The three positions `000`, `110` and `111` have negative margins for all three tested parity strings. These signs concern the specified weights.

In those nine cases a [second comparison](../g333/README.md) forces 60 to use $G$. Five branches survive that comparison. The [split by 198, 330 and 336](../odd333/README.md) now excludes `110` and `111` in `ESL`. For `000` the [count modulo 25](../case000/README.md) excludes `ELL`, `ESL` and `ESS` as well as `ELS`. This completes the [exclusion of 1111 in 333D](../all1111/README.md). The [other D assignment](../all1111/twin.md) also excludes `1111`.

In the first profile of `333D-1010Y`, [thirteen triples](../pure576/next.md) survived an earlier comparison. In particular `553` and `555` survived both alternatives at 5 and all four parity strings. [Keeping their three physical addresses together](../pure576/triple.md) gives negative lower bounds with the earlier weights. The [first profile argument](../pure576/first.md) now excludes all thirteen triples. The [same weights on ten other profiles](../pure576/remaining.md) fail to settle any one of them.

Using new weights on the original grids, the [location](../pure576/whole180.md), [ternary separation](../pure576/inside180.md) and [digit](../pure576/outside180.md) of 180 leave only `011-G` in the D tuples. The [comparison for 555D](../pure576/G180.md) excludes it. In `333D` the [restrictions on 352 and 750](../pure576/G333.md) enable the [last comparison at 400](../pure576/oct400.md). On four T tuples a [conditional test of two fixed octants](../transfer400/README.md) gives three positive and five negative bounds. The [new T comparisons](../common180T/complete.md) cover `335T` and `553T` in full for `1010Y`. The two fixed octants alone do not settle `333T` or `555T`. The [full comparison](../common180T/conclusion.md) excludes both after separating the placements of 280, 540 and 810. In `1011` all [23 transfers to E](../next1011/README.md) give negative lower bounds. [Splitting by 198](../zero1011/README.md) and [the final digit comparison](../finish1011/README.md) now exclude that key.

In `1110Y` the [36 F comparisons](../digit1110Y/replay.txt) are negative with the original weights. The [joint tests](../next180Y/README.md#exhaustion-and-obstruction) give 64 positive margins on four tuples. In `333T-ESL` all 24 margins with the original credit are negative. The [union on 125 points](../next180Y/transfer.md) now excludes `000` in that string and limits `001` and `110`. The [joint positions of 250, 400, 600 and 750](../leaves600Y/README.md) restrict the remaining codes. The [octants of 240 and the shortening of 70](../short240Y/README.md), the [ninth of 540](../odd540Y/README.md) and the [charge at 810](../opposite810Y/README.md) now [exclude both codes](../finishESL/README.md). The [index check](../finishESL/coverage.txt) covers 72,576 nominal positions in this string. The other strings of `333T` are [excluded separately](../last333Y/README.md).

The [local example](example.md) extends the old `555T` whole-region point to 557 congruences meeting the indicated private-point and digit conditions. Its first uncovered nonnegative integer is 21. The all-cap result for that point uses the [earlier whole-region price rules](../quarters1103/octaves.md#a-limit-to-whole-region-tests-even-after-this-saving). The [final comparison at 810](../end555Y/README.md) excludes `555T-1110Y` using finer tests.

The [inventory](status.txt) counts 10,723 archived vectors and 840,289 stored regional tests, including alternative proofs and signed tests in the listed stages. A weight file reused in multiple comparisons contributes its stored tests once. The inventory excludes the eight diagnostic vectors in [transfer400](../transfer400/README.md), the failed weights in `trials355` and the separate JSON comparison in `t355`. In the three indexed archives `more40`, `more70` and `more420` a test reference is counted once each time it is used.


## Reproduction

Use the [two external directories](../choice389/README.md#replay). Build the [Note 25 helper](../case375/README.md#replay), the [mixed helper](../loss0100/FAST.md) and the [special price helper](../digit210/README.md#exact-checks). From this directory the following commands compare the archive with new exact calculations and recount the tests. The individual stage pages give commands without accelerators.

~~~sh
python3 -Bu ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100103 --parallel 4
python3 -B status.py | diff -u status.txt -
~~~

To recheck the placement comparisons and their union, append `--placements-only` to the first command. This includes the new address, overlap and width calculations, the signed experiments and the combined count. It uses archived results for the earlier inputs to the count.

The [rank-one calculation at 100](../mark100/README.md#verification) is an additional independent check. Run it separately from `--placements-only`.

Run the additional independent price comparisons separately for [distinct digits](../digit210/README.md#exact-checks), [a shared digit](../join210/README.md#reproduction) and [nested events](../third420/README.md#reproduction), on both `333T` and `555T`.
