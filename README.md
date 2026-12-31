# Large prime factors in shifted-prime covering systems

**Erdős #273 · Partial results · Fahd AfwAllah · Updated 31 December 2026**

[The question](https://www.erdosproblems.com/273) asks whether finitely many residue classes can cover all integers with distinct moduli of the form $p-1$ for primes $p\ge5$. Existence remains open.

## Batched CPU and GPU checks

The [screen for all 35 relative placements of UWU and FWF](patterns/grid100W/README.md) reduces 5,284,823,040 projected tuples to 18,641,628 representatives. On an M2 Max the reduced screen took 10.8–11.8 ms on Metal and 72–73 ms on the CPU. Preparing the tables and validating all decisions are separate costs. Use either command below. The CUDA target awaits hardware testing.

~~~sh
sh patterns/grid100W/run.sh metal
sh patterns/grid100W/run.sh cuda
~~~

The [two pilot experiments on orientation `101`](patterns/rank100W/README.md) screen eight coordinates jointly for one of 35 relative placements. Removing individually rejected choices and grouping equal gains reduces 150,994,944 nominal tuples to 445,392 representatives. The 92,300 undecided representatives expand to the same 2,388,992 undecided tuples as the original tables. **These are experimental filters.** The driver checks every result against integer CPU arithmetic. Use Python 3.10 or later with NumPy and select the command for your device.

~~~sh
sh patterns/rank100W/run.sh metal
sh patterns/rank100W/run.sh cuda
~~~

The [rank comparison](patterns/rankScreen/README.md) runs seven tables with a single build. It compares all 427,299,384 first-match decisions against exact integer bitsets. Two M2 Max runs gave 4.1 to 4.4 times the screening throughput of the CPU reference, including preparation of the ranks. The CUDA source targets the RTX 4090 and awaits device testing. These timings exclude the construction of the inequalities.

~~~sh
sh patterns/rankScreen/run.sh metal --repeat 7
sh patterns/rankScreen/run.sh cuda --repeat 7
~~~

## Latest results

### Agreement of 70 and 210 in orientation `101`

With [the twelve-pair frame of case 389](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), take word `0100100`, geometry `555T` and orientation `101`. Suppose 150 lies with 30 and 210 with 42 modulo 6.

**[70 and 210 agree modulo 5 and differ modulo 7](patterns/agree101W/README.md).** The common digit at 5 [differs from those of 10, 30, 40 and 60](patterns/left60W/README.md). The argument allows both sets of witnessing quarters to vary. The two remaining possibilities are the digit of 150 and the unique digit outside those of 10, 30, 60 and 150. In addition, [40 and 100 differ modulo 5](patterns/cross40W/README.md), even if the quarter of 40 is missing from the first witness set.

From the [seven intermediate triples](patterns/choices101W/README.md), the [distinction between 40 and 150 modulo 5](patterns/end240W/README.md) leaves [six candidates](patterns/choices101W/README.md#six-surviving-triples). In the order of the common digit and the digits of 40 and 100 they are FUF, FUW, FWF, FWU, UWF and UWU. If the first witness set misses the quarter of 40, [100 cannot share the common digit](patterns/end100W/README.md) and just FUW, FWU and UWF remain. If the first witness set is proper and 100 shares the common digit, [the fifth digit theorem](patterns/spare100W/README.md) reduces the possibilities to FWF and UWU.

**[UWU is now excluded under those additional assumptions](patterns/endUWU/README.md#exclusion-of-uwu-with-a-proper-first-witness-set).** The [joint enumeration](patterns/endUWU/orbits.txt) checks 559,872 nominal assignments across 206 comparisons. Thus 70, 100, 150 and 210 all agree modulo 5. For this remaining triple FWF, [420 agrees with 28 modulo 4](patterns/halfFWF/README.md) and [88 lies in quarter 3 when 40 is on quarter 1](patterns/quarterFWF/README.md). The [joint count](patterns/quarterFWF/README.md#joint-count-and-remaining-cases) leaves [20 configurations](patterns/quarterFWF/orbits.txt) in this subcase. A full first witness set is outside the scope of this deduction.

The [24 comparison blocks](patterns/agree101W/README.md#verification) use [318 comparisons and 48,452 regional tests per arithmetic mode](patterns/agree101W/check.txt) plus a support calculation. A separate [orbit check](patterns/agree101W/README.md#joint-enumeration) accounts for 26,542,080 nominal placements in the last six blocks.

### Intermediate digit table under the excluded assumption

With the same [frame](patterns/trim88/README.md#conditional-theorem) and [external estimates](patterns/high389/README.md), take word `0100100`, geometry `555T` and orientation `101`. Suppose 150 lies with 30 and 210 with 42 modulo 6, and the residues of 70 and 210 differ modulo 5.

**[The classes at 70, 270 and 280 agree modulo 5](patterns/chain101W/README.md).** The remaining four digits belong to 10, to 30, to the group 40, 60 and 240, and to 100 and 150. The last two have different lifts modulo 25. The class of 280 must have a private point in the progression of 30 modulo 6. The [18-stage replay](patterns/chain101W/README.md#verification) covers [206 comparisons and 29,504 tests per arithmetic mode](patterns/chain101W/check.txt). The [last six blocks](patterns/agree101W/README.md#proof-by-contradiction) show that these conditions cannot hold together.

The separate [nine-coordinate screen](patterns/batch101W/README.md#cpu-and-gpu) compares CPU, Metal and CUDA implementations on 21,356,544 projected addresses. Metal and the host build of the CUDA arithmetic were checked against CPU results. The CUDA device test remains pending.

### Exclusion of `111` for one placement of 150 and 210

Under [the twelve-pair frame of case 389](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), take word `0100100` and geometry `555T`. Suppose 150 lies with 30 and 210 with 42 modulo 6.

**[At least one of 40, 60 and 100 must agree with 28 modulo 4](patterns/chain111Q/README.md).** Thus orientation `111` is excluded for these hypotheses, with no restriction on the sets of witnessing quarters. The earlier case `111-023-0123` is included. Other orientations, placements and geometries remain to be resolved.

The [proof and dependency map](patterns/chain111Q/README.md#proof-by-contradiction) gives the argument from the digit of 70 to the last position of 280. An [independent enumeration](patterns/chain111Q/orbits.txt) recovers the 688 representatives and checks the final subdivisions. The [22-stage replay](patterns/chain111Q/README.md#verification) covers [9,168 comparisons and 1,156,823 regional tests per arithmetic mode](patterns/chain111Q/check.txt) with multiplicity. Earlier lemmas have separate verifiers.

The following sections record intermediate implications under the assumption of a covering in this orientation.

### Agreement of 70 and 210 in `555T`, orientation `111`

Under [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), take word `0100100`, geometry `555T` and orientation `111`. Suppose 150 lies in the progression of 30 modulo 6 and 210 in the progression of 42.

**[70 and 210 must both agree with 60 modulo 5](patterns/markLeftFV/README.md).** They differ modulo 7. The class at 70 also differs from 28 modulo 7. Both [280](patterns/small280V/README.md) and [420](patterns/even420V/README.md) occur with odd residues and have private points.

* [The agreement argument](patterns/common111V/README.md) and [the exclusion of the digit of 40](patterns/leftCommon40V/README.md) leave only the digits of 60 and 100. Removing [thirty specified divisors of 25200](patterns/leftCommon40V/free.md) exposes at least **77** residues modulo 25200.
* Assuming the digit of 100, [270 has a private point in one of the two progressions](patterns/exteriorFV/README.md). The [comparison for the progression of 42](patterns/markRightFV/README.md) uses 77 simultaneous placement restrictions. In the progression of 30 the [location of 240](patterns/digitLeftFV/README.md) and [the final fourteen comparisons](patterns/markLeftFV/README.md#the-intersection-of-240-and-270) exclude all remaining placements.

The [combined replay](patterns/markLeftFV/README.md#combined-replay) lists [255 comparisons and 39,524 regional tests](patterns/markLeftFV/check.txt) including multiplicity. The rest of the argument deals with agreement with 60. The placement restrictions obtained by assuming agreement with 100 apply only in that argument.

### An odd class at 250 is necessary

Under the same assumptions, **[250 occurs with odd residue and has a private point](patterns/endD/README.md)**. The [exchange with 750](patterns/endD/exchange.md) distinguishes whether the part of 250 exposed on removing both classes meets one or both progressions.

* Assuming 250 is even or absent gives [39 simultaneous restrictions](patterns/markSmall60V/README.md) and [distinct eighths of 112 and 336](patterns/same112DV/README.md). In this argument [198 and 462 lie with 42](patterns/bothDV/README.md) and [180 lies with 30 on the half of 28](patterns/leftDV/README.md). These are intermediate results under the excluded assumption.
* The twelve normalized cases are exhausted in groups of [one](patterns/end3FS0/README.md), [six](patterns/end0BF/README.md), [two](patterns/end3BC/README.md) and [three](patterns/endD/README.md#the-108-final-comparisons). The [replay](patterns/endD/README.md#verification) adds [294 comparisons and 36,304 regional tests](patterns/endD/check.txt) per arithmetic mode after the single-digit theorem.

The earlier [three-list screen](patterns/blendDV/README.md) left 1,408,846 of 71,124,480 projected tuples undecided. The new inequalities exclude the entire branch, including [all twelve price vectors and their replacements](patterns/bothDV/vectors.txt). The [free-grid screen](patterns/gridDV/README.md#reproduction) remains available for testing the [CPU, Metal and CUDA implementations](patterns/batch111/computing.md). The optional CUDA path for the RTX 4090 still requires a device test.

### Both 250 and 270 must have odd residues

Under the same assumptions, **[270 occurs with odd residue](patterns/extraDKX/README.md)**. By [necessity and privacy](patterns/supportX60V/README.md) it is in one of the progressions of 30 and 42 modulo 6. The proof below excludes an even residue at 270 without assuming the parity of 112 or fixing the sets of witnessing quarters.

### 112 lies on the half of 28 and 330 in the progression of 42

With the same hypotheses, **[112 has odd residue and agrees with 28 modulo 4](patterns/end0DDV/README.md)**. Also **[330 lies with 42 modulo 6](patterns/odd330X/README.md)**. Both classes have private points. The placement of 330 was checked for both possible parities of 112.

* The [initial comparison for 112](patterns/half112DV/README.md) leaves its even residue case to exclude. In that case [eight placements](patterns/even112DV/README.md), [1,470 private cells on the small parity and the exclusion of quarter 1 at 88](patterns/restore112DV/README.md) and [the location of 396](patterns/loc396DV/README.md) are necessary.
* Of the eight normalized cases, four in quarter 3 of 88 fall to [the eighth of 336](patterns/slot336DV/README.md), [an intersection bound for arbitrary powers](patterns/gain112DV/README.md) and [a joint comparison of 198, 336 and 396](patterns/end3BCDV/README.md).
* In quarter 0, combine 126 with 378 and 198 with 396 on disjoint supports. If 270 is with 42, [a variable discount on one ninth](patterns/end0BCDV/README.md#where-the-excess-discount-goes) allows both unions at once. If 270 is with 30, [two lists suffice for the last sixty comparisons](patterns/end0DDV/README.md#verification).

The [combined replay](patterns/end0DDV/README.md#combined-replay) covers 410 comparisons and 45,347 regional tests per mode after the single-digit theorem. Adding the argument for 330 gives [442 comparisons and 49,313 tests](patterns/end0DDV/check.txt). These counts overlap with the earlier argument at 250.

### An odd class at 240 is necessary

Still in the same family, **[240 occurs with odd residue and has a private point](patterns/right240X/README.md)**. The five classes at 112, 240, 250, 270 and 330 must therefore all occur with odd residues. Their joint positions are treated below.

Assuming 240 is even or absent gives [four placements](patterns/small240X/README.md) and then [three more](patterns/zone240X/README.md). These are intermediate results under the excluded assumption. They enable two simultaneous unions and a split at 352 in nine configurations.

| Position of 270 | Before splitting at 352 | Final comparisons |
|---|---:|---:|
| [With 30](patterns/end240DX/README.md) | 240 | 242 |
| [With 42](patterns/right240X/README.md#from-448-possibilities-to-455-comparisons) | 448 | 455 |

Including the placements, the [combined replay](patterns/right240X/README.md#combined-replay) adds [751 comparisons and 98,440 regional tests per mode](patterns/right240X/check.txt).

### Four further classes in the progression of 42

In this same family **[198](patterns/place198DV/README.md), [378](patterns/tail378X/README.md), [396](patterns/place396DV/README.md) and [462](patterns/tripleDV/README.md) coincide with 42 modulo 6 and have private points**. The following comparisons use the odd residues of 112, 240, 250 and 270 and the placement of 330.

| Hypothesis excluded | Main steps | Comparisons | Regional tests per mode |
|---|---|---:|---:|
| 198 absent or elsewhere | [Four placements](patterns/fourOddDV/README.md), [198 and 396 in region 5](patterns/zone198DV/README.md), [combined replay](patterns/place198DV/README.md#combined-replay) | 120 | 8,447 |
| 378 absent or elsewhere | [Five placements](patterns/five378X/README.md), [thirty survivors](patterns/pair378X/README.md#surviving-positions), [combined replay](patterns/tail378X/README.md#combined-replay) | 362 | 43,912 |
| 462 absent or elsewhere, 396 absent or elsewhere | [Without the rectangle](patterns/need462DV/README.md) | 16 | 1,082 |
| 462 absent or elsewhere, 396 with 42 | [Two unions without the rectangle](patterns/tripleDV/README.md#the-688-positions) | 688 | 64,806 |
| 396 absent or elsewhere | [Three simultaneous charges at 11](patterns/place396DV/README.md#three-charges-on-nested-binary-partitions) | 116 | 12,057 |

The [38 exposed rows](patterns/height55DV/README.md) and [restriction on 240](patterns/avoid40Q/README.md) were derived under the excluded assumption on 198. The shorter proof of its placement bypasses both.

### Positions of 280, 336 and 88

**[280 lies on the half of 28](patterns/half280Q/README.md) and [336 lies there in the progression of 42](patterns/three336Q/README.md#combined-replay).** The first [replay after 378](patterns/half280Q/README.md#combined-replay) verifies the locations of 396, 462 and 280 together. It covers [1,508 comparisons and 149,557 regional tests per mode](patterns/half280Q/check.txt).

To locate 336, the [simultaneous intersection bound](patterns/all296DV/README.md#the-constant-part-of-an-intersection) treats 193 multiples of 5 and 103 further labels prime to 5. For each label, it uses the [same physical address across the tests](patterns/all296DV/README.md#summing-at-a-consistent-address).

| Quarter of 88 | Eighth of 112 | Original positions | Comparisons |
|---|---|---:|---:|
| 0 | 2 | 172 | [172](patterns/all296DV/README.md) |
| 0 or 1 | 0 | 344 | [344](patterns/even336DV/README.md) |
| 3 | 0 | 172 | [202](patterns/three336Q/README.md) |
| Total | | 688 | [718](patterns/three336Q/check.txt) |

**[88 and 40 differ modulo 8](patterns/freeQ1DV/README.md)** even without using the location of 336. This excludes quarter 1 of 88 and leaves at most 516 normalized positions for the same family. These counts describe the placement tests in this subcase. They do not measure progress across all the profiles in the original problem.

**[400 has odd residue and a private point](patterns/parity400Q/README.md)** by a separate check of all 688 positions using the location of 280. This does not require the location of 336 or the exclusion of quarter 1 at 88.

### Coincidences modulo 18

In the same family, **the residues of 198 and 396 agree modulo 18 and differ modulo 11**. This follows by the three placements of 88 and 112 below. **[The residues of 126 and 378 also agree modulo 18 and differ modulo 7](patterns/meet378threeDV/README.md#both-coincidences)**. These conditions reduce the 688 original positions to at most 66, with the two common thirds allowed to differ.

| Quarter of 88, eighth of 112 | 198 and 396 | 126 and 378 | Positions left out of 172 |
|---|---|---|---:|
| `00` | [108 comparisons](patterns/meet198DV/README.md) | [42 comparisons](patterns/meet378DV/README.md) | 22 |
| `02` | [108 comparisons](patterns/meet02DV/README.md) | [126 comparisons](patterns/meet378twoDV/README.md) | 22 |
| `30` | [175 comparisons](patterns/meet30DV/README.md) | [157 comparisons](patterns/meet378threeDV/README.md) | 22 |

In `30` the 175 comparisons account for 108 original positions, with [one split at 352](patterns/meet30DV/README.md#the-175-comparisons). The [first six blocks](patterns/active180Q/README.md#combined-replay) cover the restrictions at 88, 400 and 180 and both entries in the first row and the first comparison block in the second row.

### Positions of 180

**If 180 lies in the progression of 30, it lies on the half of 28**, as shown separately for [quarter 3](patterns/opposite180Q/README.md) and [quarter 0](patterns/opposite0180Q/README.md) of 88. Also **180 has a private point and must lie in one of the progressions of 30 and 42**, by [the calculation for quarter 3](patterns/active180Q/README.md) and [the calculation for quarter 0](patterns/active0180Q/README.md).

By the two coincidences, [180 cannot lie in the progression of 42 on the half of 28](patterns/half180Q/README.md). In quarter 3, [the location of 352](patterns/outer180Q/README.md) and [the increase to 688 thousandths](patterns/inner180Q/README.md) also exclude the other half of that progression. The calculations for [eighth 2](patterns/second180Q/README.md) and [eighth 0](patterns/inside180Q/README.md) of 112 do the same for quarter 0. Thus **[180 lies with 30 on the half of 28](patterns/inside180Q/README.md#position-of-180)** throughout this family. The [second replay](patterns/inside180Q/README.md#combined-replay) verifies the last three blocks of the table and the remaining restrictions on 180, with [1,030 comparisons and 143,972 tests per mode](patterns/inside180Q/check.txt).

### Distinct thirds

**[The common third of 126 and 378 differs from the common third of 198 and 396](patterns/common0Q/README.md)**. The position of 180 yields [56 comparisons](patterns/common0Q/audit.txt) excluding 30 of the 66 positions, leaving at most 36. For each of the three pairs, the twelve positions still under consideration consist of four in B, four in C and two each in D and F.

### Positions of 240 and 352

**[240 lies in the progression of 30](patterns/right3240Q/README.md#combined-replay)** by the exclusions in [quarter 0](patterns/right240Q/README.md) and [quarter 3](patterns/right3240Q/README.md) of 88 and its [parity and private point](patterns/right240X/README.md).

If 88 lies in quarter 0 then **352 lies in the same quarter as 88 and differs from it modulo 11**. This follows for [eighth 0](patterns/match352DV/README.md) and [eighth 2](patterns/second352DV/README.md) at 112 without using the separation of the two pairs. The [five blocks](patterns/right3240Q/check.txt) starting at the separation give 374 comparisons with 50,785 tests per mode.

### Overlap of 270 with 126 and 378

**[270 differs from 126 modulo 18](patterns/double126Q/README.md)**. For 270 in the progression of 42 on the third of 126, retaining the overlap in the [rank-zero discount](patterns/discount126Q/README.md#an-increment-before-sorting) forces 378 and 270 to agree modulo 54 for [quarter 0](patterns/discount126Q/README.md) and [quarter 3](patterns/discount3126Q/README.md) of 88. Keeping two nested indicators excludes this last possibility. If 270 is with 30 it already differs from 126 modulo 6.

**[352 lies in the same quarter as 88](patterns/third352DV/README.md)** for quarter 3 as well. In this calculation the overlap deduction uses 198 when 270 lies on its third. Thus throughout the family the residues of 352 and 88 agree modulo 8 and differ modulo 11.

**When 88 lies on the half of 28, [420 lies with 30 on that same half](patterns/other420Q/README.md)**. This follows by [the first half](patterns/half420Q/README.md) and [the opposite half](patterns/other420Q/README.md#the-42-comparisons) of the progression of 42. The [five blocks](patterns/other420Q/README.md#combined-replay) give 91 comparisons and 13,945 tests per mode. The [remaining 24 positions](patterns/other420Q/check.txt) consist of eight each for `00`, `02` and `30`.

### Quarter 0 is impossible

**[88 and 352 lie in quarter 3](patterns/end0CQ/README.md#quarter-0-is-impossible)**. In quarter 0 the [110 comparisons for D and F](patterns/close02Q/README.md) exclude 270 in the progression of 30. The [32 comparisons for C](patterns/end0CQ/README.md) exclude the remaining possibility in the progression of 42 after B. The [combined replay](patterns/end0CQ/README.md#combined-replay) includes the position of 352 and lists [the eight remaining tuples](patterns/end0CQ/check.txt), four in C and two in each of D and F.

### Three distinct thirds of the progression of 42

**[396 and 60 agree modulo 4](patterns/half3CQ/README.md#half-of-396)**. Otherwise [420 lies with 30](patterns/even396Q/README.md), while 270 can lie with [neither 30](patterns/half3DFQ/README.md) nor [42](patterns/half3CQ/README.md). These blocks reduce the eight positions to [four](patterns/half3CQ/check.txt).

**[270 must lie with 42](patterns/right3DFQ/README.md)**. Placing it with 30 excludes 420 in [the progression of 30](patterns/cross3Q/README.md) and in [both halves of the progression of 42](patterns/right3DFQ/README.md#the-93-comparisons). Hence [420 agrees with 28 modulo 4](patterns/right3420C/README.md) and [270 differs from 198 modulo 9](patterns/join3CQ/README.md). Together with the preceding exclusions, the [combined replay](patterns/right3DFQ/README.md#combined-replay) leaves the single normalized tuple [`3CL02021`](patterns/right3DFQ/check.txt) among the original 688. Its three thirds are as follows.

| Third in the progression of 42 | Classes |
|---|---|
| 0 | 126 and 378 |
| 1 | 270 |
| 2 | 198 and 396 |

### The final position of 280

In `3CL02021`, placing 420 [with 30](patterns/cross3C0/README.md) or [with 42](patterns/cross3C/README.md) forces 180 to use the digit of 40. With 352 on sixteenth 3, the eighths of 336, 400 and 240 reduce to `217` or `417` in the first case and `417` in the second. For each of these three possibilities, the two quarters of 280 and all five digits modulo 5 are covered by [eighteen final inequalities](patterns/single280Q/README.md). [No placement remains](patterns/single280Q/check.txt).

### Consequences used only in the contradiction for even 270

* If 270 is even, [nine comparisons locate 198](patterns/loc198X/README.md). [396 is also in the progression of 42](patterns/nextX/README.md). [Eighteen comparisons](patterns/quarterX/README.md) distinguish whether 198 and 396 agree modulo 9 to exclude the quarter of 40 for 88. The [five comparisons by placement](patterns/fiveX/README.md) and [two simultaneous unions](patterns/doubleX/README.md) lead to [two pairs of equal thirds](patterns/ninthX/README.md).

In particular, when 270 has even residue, [all four classes](patterns/ninthX/README.md) lie in the progression of 42.

| Pair | Equal modulo | Different modulo |
|---|---:|---:|
| 126 and 378 | 9 | 7 |
| 198 and 396 | 9 | 11 |

**[The two pairs must occupy different thirds of that progression](patterns/thirdX/README.md).** Thus all four classes are pairwise disjoint and [removing seven classes](patterns/ninthX/exchangeX.md) exposes at least nine residues modulo 8316. [112 and 336](patterns/half336X/README.md) both have private points in this progression on the half of 28.

**If 270 is even, [270 lies in transformed region 5 and 540 lies outside region 3](patterns/outsideX/README.md).** On removing 108, 162, 486 and 270, [a single column contains at least twenty exposed rows](patterns/outsideX/columns.md). In particular 108, 162 and 270 have pairwise distinct residues modulo 27. The [combined replay](patterns/outsideX/README.md#combined-replay) covers 246 comparisons and 36,421 regional tests per mode after the fourteen-label theorem.

For even 270, **[240 lies in the progression of 30](patterns/loc240X/README.md)**. [352 agrees with 88 modulo 8 and differs modulo 11](patterns/quarter352X/README.md). [At least 1,621 private cells modulo 62208](patterns/restoreX/README.md) are necessary among fourteen specified classes on the small parity.

* [180 lies either in the progression of 30 on the half of 28 or in region 5](patterns/place180X/README.md). In region 5 it [agrees with 270 modulo 9 and differs modulo 5](patterns/meet5X/README.md). Then [486 lies outside the ninth of 270](patterns/row486X/README.md), and [576 lies in region 3](patterns/pureInterX/README.md).
* The [next replay](patterns/loc240X/README.md#combined-replay) adds 341 comparisons and 48,468 regional tests per mode. A separate [exchange argument](patterns/quarter352X/exchange352.md) applies to thirteen multiples of 11.

#### Three classes on each of two digits modulo 5

Still assuming 270 has even residue, **[180 lies with 30 on the half of 28](patterns/other486X/README.md)**. The resulting placements are as follows.

| Classes agreeing modulo 5 | Further restrictions |
|---|---|
| 40, 180 and 240 | [180 and 240](patterns/third70X/README.md) are on opposite halves in the progression of 30. The eighth of 240 is 3 or 7. |
| 100, 150 and 250 | [Three distinct lifts modulo 25](patterns/traces250X/README.md) are needed. The private points of 250 occupy at least six residues modulo 6000 in the progression of 30 and at least two in the progression of 42. |
| 60, 70 and 210 | [70 and 210 differ modulo 7](patterns/markLeftFV/README.md). |

* Assuming 180 is in region 5 first [locates the third of 486](patterns/third486X/README.md). Removing four columns of 576 then excludes [one profile using 1008](patterns/mark1008X/README.md) and [the other five profiles](patterns/other486X/README.md). These intermediate restrictions on 486 and 576 apply only under the excluded assumption.
* The [two-digit argument](patterns/digitX/README.md) and the two reductions of the support of 70 by [an eighth](patterns/cut70X/README.md) and by [a third](patterns/third70X/README.md) force the first row. The [next replay](patterns/third70X/README.md#combined-replay) adds 266 comparisons and 35,489 regional tests per mode. It includes a [bound of 141 exposed residues](patterns/exposed352X/README.md) after removing thirteen multiples of 11.

#### Excluding the last six placements for even 270

* The [46 initial restrictions](patterns/supportDKX/README.md), [placement of 810](patterns/outer810X/README.md), [distinct eighths of 112 and 336](patterns/meet336X/README.md) and [three possibilities for 540](patterns/half540X/README.md) allow a [joint test of 36 placements](patterns/batchDKX/README.md). It excludes 22 and gives 65 compulsory labels. [540 cannot be in the progression of 42](patterns/right540X/README.md).
* [The eighth of 400](patterns/mark400DKX/README.md) leaves 48 of 112 choices. [Marking the sixteenth of 672](patterns/end0DKX/README.md) excludes the 24 with 88 in quarter zero. Of the other 24 only [six with 400 in the quarter of 40](patterns/quarter400X/README.md) survive. Separate deductions give [the digit of 810](patterns/single810X/README.md) and [2,277 private cells](patterns/jointDKX/README.md).
* **[Five simultaneous intersection terms](patterns/extraDKX/README.md#additional-saving-before-compression) exclude all six.** The terms for 490, 630, 660, 1050 and 1470 depend on their addresses. Two lists suffice. The smallest verified sum of lower bounds in the two modes is 9,321,553 in units of $10^{-15}$. The [last replay](patterns/extraDKX/README.md#combined-replay) adds 388 comparisons and 56,310 regional tests per mode. The four replays after the fourteen-label theorem total 1,241 comparisons and 176,688 regional tests per mode, including auxiliary results.

The [CPU and GPU screen](patterns/batchDKX/README.md#cpu-and-gpu) checks 89,579,520 projected tuples. CPU bitsets took 52 ms and Metal 72 ms on the M2 Max for the filtering step in this test. All decisions agreed, including in the host test of the CUDA arithmetic. The GPU screen is optional. Only the integer inequalities enter the proof.

### How many of the small moduli are needed?

In [the twelve-pair family](patterns/finish1100/README.md#conditional-theorem) with [Pérez's external estimates](patterns/high389/README.md), **[at least 126 of 506 mixed moduli occur](patterns/massV/README.md)**. Among seventeen specified divisors of 25200 in that list, **at least nine occur**. Both bounds hold across all 35 geometries and eight orientations. These restrictions leave the family open.

[The 506 prefix bounds](patterns/massV/limits.txt) follow from 280 inequalities. For the seventeen divisors, [six additional inequalities](patterns/massV/README.md#closing-the-six-rows) close the thirteen exceptions. A second proof separates the two regions of 150. The [reproduction instructions](patterns/massV/README.md#reproduction) include both proofs and checks of the integer charges.

For the [36,700,160 assignments of the seventeen divisors](patterns/massV/README.md#batch-check) the CPU bitset check was faster on the test Mac. For the [41,570,496 joint placements below](patterns/fullA111V/README.md#batch-check) Metal was faster. Both commands also support CUDA. No NVIDIA device was used.

### Four witnesses for 150 and a bound on exposed residues

Assume [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md). Work in `0100100`, geometry `555T`, orientation `111`, with 150 in the progression of 30 and 210 in the progression of 42 modulo 6.

**[150 has a first witness in each of the four odd quarters](patterns/fullA111V/README.md).** In particular it has a private point in each odd residue modulo 8. This excludes every proper first witness set. The [subsequent exclusion of this orientation](patterns/chain111Q/README.md) also covers a full first witness set.

* [The two branches for 270](patterns/fullA111V/README.md#proof) exclude all 48 representatives in the last projection. Together they use 174 comparisons and 21,950 regional tests. See [the replay](patterns/fullA111V/README.md#reproduction).
* On the four fibres [seven classes have at least 32 private residues modulo 4200](patterns/private32V/README.md). An isolated grid example attains 32. [Removing thirty divisors of 25200](patterns/private32V/exchange.md) exposes at least 70 residues modulo 25200.
* [A single inequality](patterns/nineV/README.md) already forces nine of the seventeen in this orientation. The [earlier strip arguments](patterns/reserve150V/README.md) describe cases that this inequality rules out.
* The [batch commands for CPU, Metal and CUDA](patterns/fullA111V/README.md#batch-check) check all 41,570,496 joint choices in the branch with 270 alongside 30. Evaluating the assignment took 0.080 s on Metal and 0.302 s on CPU bitsets on an M2 Max. These times exclude weight search and exact verification. CUDA device execution remains untested.

### Earlier restrictions for distinct digits of 70 and 210

Under the same frame and region assumptions, now allowing orientations `101` and `111`, suppose 70 and 210 differ modulo 5. [112 and 336 agree with 28 modulo 4, 336 and 462 lie with 42 modulo 6, and 240 is odd](patterns/batchDistinctV/README.md). In `111` these are intermediate steps of the [contradiction for distinct digits](patterns/common111V/README.md). The argument for `101` gives the stated restrictions without that contradiction.

### Earlier projection for a proper first witness set

The steps below study the hypothesis that the first set misses a quarter. They form part of the proof by contradiction above. Restrictions obtained with this extra hypothesis cannot be carried over to the full first witness set.

Assume [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md). Work in `0100100`, `555T`, orientation `111`, with 150 in the progression of 30 and 210 in the progression of 42 modulo 6. Suppose the first [witness set](patterns/liftR1/README.md#two-tests-on-the-same-grid) misses a quarter.

**[The quarter of 88](patterns/quarter88V/README.md) is opposite that of 40 on the same half. [Both 180 and 240 lie with 30, and 336 lies with 42](patterns/frontier64V/README.md#conditional-theorem).** The two normalized domains at this stage were `012-3` and `013-3`. Among 82,668,600 groups in the fourteen-label projection there are at most [64 groups](patterns/frontier64V/residual.txt), or [48 representatives after exchanging two quarters](patterns/frontier64V/README.md#counting-and-symmetry). These groups still contain many finer choices. The full first witness set and the other geometries are outside this calculation.

[Both 112 and 336 have a private point in the progression of 42](patterns/lifts336V/README.md). The [joint exchange](patterns/lifts336V/joint.md) applies to several classes at once. [Removing ten specified classes](patterns/exposedV/README.md#conditional-theorem) exposes at least 17 residues modulo 166320, or at least 19 if 270 lies with 42.

The [batch commands for CPU, Metal and CUDA](patterns/frontier64V/README.md#batch-calculation) check the screening result against exact integer arithmetic. The GPU timings cover the evaluation of supplied inequalities. The CUDA device path has yet to be tested on NVIDIA hardware. The separate replays for [180](patterns/position180V/README.md#reproduction), [88](patterns/quarter88V/README.md#reproduction) and [240 and 336](patterns/frontier64V/README.md#reproduction) cover 797 positive comparisons with 70,950 regional tests counting multiplicity. Earlier dependencies are listed separately.

### A necessary modulus across the twelve pairs and its location in seven domains

Under [the twelve-pair frame](patterns/finish1100/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), **[180 occurs and has a private point](patterns/all180V/README.md#conditional-theorem)**. The 280 comparisons cover all 35 geometries and eight orientations. If $k$ of 108, 270 and 540 are absent, [the private points of 180](patterns/all180V/README.md#three-lifts) occupy at least $k+1$ lifts modulo 540.

In the [seven domains of a proper first witness set](patterns/proper111/README.md#conditional-theorem), **[180 agrees with 30 modulo 6 and with 28 modulo 4](patterns/position180V/README.md#proof-of-the-location)**. The proof uses a [weighted test in the smaller region](patterns/fifth180V/weighted3.md) and [the joint loss at 462](patterns/charge462V/README.md). The [batch calculation](patterns/position180V/README.md#batch-calculation) gives an upper bound of **1,344** groups of addresses, down from 4,032. The [replay](patterns/position180V/README.md#reproduction) covers 35 transcripts in addition to earlier dependencies.


### All eight placements for both remaining proper sets

Under [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), take word `0100100`, geometry `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6. If the first witness set misses a quarter, **[all eight placement conditions hold simultaneously](patterns/proper111/README.md#conditional-theorem)**. In particular 70 and 210 agree with 60 modulo 5, and 112, 280 and 336 agree with 28 modulo 4.

This leaves [at most 4,032 groups of addresses](patterns/proper111/README.md#counting-the-remaining-address-groups) in a projection that started with 82,668,600. Every one of these groups survives the 63 earlier lists. [One finer configuration](patterns/closePilotV/README.md#conditional-theorem) is excluded by separating 352 and 400. Both proper sets have since been [excluded](patterns/fullA111V/README.md). The [replay instructions](patterns/proper111/README.md#reproduction) cover 70 transcripts. A [separate bound using the rectangle of 462](patterns/charge462V/README.md) also certifies seven of the same positions with their original weights.

[The class at 180 must also occur](patterns/half180V/README.md#conditional-theorem) and must agree with 28 modulo 4 if it lies with 30 modulo 6. The earlier hypothetical case of absence is excluded by [the general omission proof](patterns/all180V/README.md). The [three earlier numerical comparisons](patterns/frontierV/README.md) concern a configuration with 270 and 420 both with 42, since [excluded by the joint placements](patterns/meet180V/README.md).

### Earlier inequality for eight placements in the two remaining proper sets

Under [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), consider `0100100`, `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6. Suppose the first witness set misses a quarter. **[At least five of eight placement conditions hold](patterns/batch111/README.md#conditional-theorem).** If 270 is missing or outside both progressions, or 280 is missing or even, at least six hold and 378 has a private point with 42. A single bound on the failure weights excludes 217 of the 256 subsets. The 39 others are undecided by this bound.

The [batch calculation](patterns/batch111/computing.md) uses exact integer bitsets with optional Metal and CUDA implementations. The [nine pair exclusions](patterns/batch111/README.md#nine-exclusions) also have a direct arithmetic verification independent of the screening code. [Four lists of certificates for twelve earlier positions](patterns/transfer/README.md) illustrate reuse across different physical profiles.

### Exclusion of 111-023-0123 and a mandatory witness in the quarter of 40

Assume [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md). Work in word `0100100`, geometry `555T`, orientation `111`, with 150 in the progression of 30 and 210 in the progression of 42 modulo 6. **[The sets of witnessing quarters cannot be `023` and `0123` respectively](patterns/locate270T/README.md#conditional-theorem).** The proof treats both possible regions of 270. The [new replay](patterns/locate270T/README.md#reproduction) covers 449 comparisons in 22 tables.

Without fixing the witness sets, **[there must be a first witness in the quarter of 40](patterns/locate270T/quarter.md)**. The classes at 100 and 150 agree modulo 5 and differ modulo 25. On a single fibre, private points of 10, 30, 40, 60, 100 and 150 represent at least fourteen different pairs of residues modulo 25 and 7. The class at 600 has a private point. Removing the classes at 240, 400, 600 and 1200 exposes [between four and ten residues modulo 1200](patterns/locate270T/quarter.md#a-test-for-reassignment-modulo-1200).

The [local grid examples](patterns/local111/README.md) realize all fourteen pairs of witness sets allowed by the size bounds and this compulsory quarter, including both reassignment inequalities. They leave the contributions of the other moduli unspecified.

### Intermediate result on 180 when 270 lies with 42

Under [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), consider word `0100100`, geometry `555T`, orientation `111`, 150 with 30 and 210 with 42 modulo 6, and witness sets `023` and `0123`. **If 270 lies with 42 modulo 6, then 270 agrees with 30 modulo 5 and 180 agrees with 30 modulo 6 and with 28 modulo 4.** This fixes the residue of 180 modulo 12. The two digits of 180 and 150 modulo 5 are those of 40 and 100 in some order.

The [proof and dependency list](patterns/thirds023/README.md) include two common thirds in the progression of 42 and the restrictions valid for either region of 270. The [replay](patterns/thirds023/README.md#reproduction) separates these verifications from the earlier ones. Both alternatives have since been [excluded for these two witness sets](patterns/locate270T/README.md). The project still has 175 unresolved targets from [Pérez's 176-target list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt).

### Five distinct digits in orientation 111

Under [the twelve-pair frame](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), take the remaining word `0100100`, [geometry `555T`](patterns/loss0100/README.md#geometry), 150 with 30 and 210 with 42 modulo 6. **In orientation `111`, [the classes at 10, 30, 40, 60 and 100 use all five different residues modulo 5](patterns/other100T/README.md).** This holds without prescribing the witness sets or the location of 270.

For the narrower configuration `111-023-0123`, [270 has a private point on the half of 28](patterns/private270T/README.md). This forces both 180 and 540 to occur. In either region of 270, the classes at 250 and 280 are odd and those at 198 and 330 have private points in the progression of 42. The [two-region proof and table of digits](patterns/joint023/README.md) give the additional restrictions in each region.

The [earlier replay driver](patterns/joint023/README.md#reproduction) separates 246 positive comparisons from [five inconclusive ones](patterns/joint023/README.md#unresolved-cases). The two inconclusive cases for agreement of 270 with 100 in the progression of 42 have since been [excluded](patterns/again100T/README.md).

### Three quarters for 150 and a necessary class at 240 in 555T

Assume [the frame for the twelve pairs represented by (10,6)](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md). In the remaining word `0100100` write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **In [geometry `555T`](patterns/loss0100/README.md#geometry), [126 must lie with 42](patterns/force126T/README.md) and must differ from it modulo 7.** This holds in every orientation, independently of 150 and 210.

Now suppose 150 lies in $R_0$ and 210 lies in $R_1$. A quarter is one of the four odd residues modulo 8. Count separately for 150 and 210 the quarters containing a private point, an integer covered by that class alone. In all eight orientations [150 needs at least two quarters](patterns/quarters150/README.md), [210 needs at least two and the counts sum to at least five](patterns/fiveQuarters/README.md).

**In orientations `101` and `111`, [150 has private points in at least three odd residues modulo 8](patterns/closeCross/README.md).** In particular 100 and 150 differ modulo 25. Write $A,B$ for the sets of quarters admitting [grid witnesses](patterns/liftR1/README.md#two-tests-on-the-same-grid) for 150 and 210. The [earlier full-set theorem](patterns/oneFull/README.md) shows that at least one set is full. The new bound leaves the size pairs $(3,4),(4,2),(4,3),(4,4)$.

* If the first set consists of two quarters, the second is full. The [first exclusion](patterns/close02/README.md) rules out `101-02-0123` by grouping 70 and 210 while keeping 280 and 420 on the same physical fibres. It suffices to locate 600 in the two large regions, leaving its quarter free. The [second orientation](patterns/close111/README.md) requires a split on the third of 198 in one comparison.
* The [opposite half](patterns/close13/README.md) and [one quarter on each side](patterns/closeCross/README.md#proof) complete the twelve choices across both orientations. If $A$ misses one quarter, [420 must be odd](patterns/full420/README.md) and [280 has a private point](patterns/closeCross/README.md#consequences).
* In **all eight orientations** with the same placement of 150 and 210, [40 has private points in both regions](patterns/spot40/README.md). In the progression of 30 they occupy [both lifts modulo 16](patterns/spot240/README.md), forcing 240 to occur with a private point.

The [consequences for other moduli](patterns/afterThree/README.md) use additions and deletions preserving the frame. The [aggregate check](patterns/afterThree/check.txt) separates 352 positive comparisons with 42,307 regional tests per arithmetic mode from eight unsuccessful diagnostics. See [replay instructions](patterns/afterThree/README.md#verification-and-limits) to verify the inequalities. [Two local examples](patterns/local023/README.md) explain why the grid tests alone still allow `023/0123`. Orientation `101` and the full problem remain open.

### Earlier reductions for this placement

The [full-set proof](patterns/oneFull/README.md) eliminated all 32 ordered pairs of three-quarter witness sets across the two orientations. It uses [the location of 420](patterns/thirds420/README.md) to force [opposite halves for 420 and 88](patterns/other420/README.md). In the remaining branch the [ordinary comparisons](patterns/odd88R0/README.md) and [the common digit of 70 and 210](patterns/together/README.md) give incompatible requirements on whether 126 and 198 occupy the same third of the progression of 42. The [case check](patterns/oneFull/cases.txt) covers 22 tables and 676 comparisons, including the earlier six-quarter bound.

[Adding absent classes](patterns/sixReserves/README.md) gives further restrictions. If the two witness counts sum to six, then 280, 420, 600 and at least two of 240, 400 and 1200 must occur. The [earlier diagnostic for two and four quarters](patterns/fourTwo/README.md) records sixteen unsuccessful comparisons before retaining the extra placements.

| Hypothesis in this placement of 150 and 210 | Consequence |
|---|---|
| Any orientation | [At least two of 250, 280 and 420 are odd](patterns/twoOdd/README.md). |
| `101` or `111`, with 70 and 210 different modulo 5 | [250](patterns/union250/README.md), [270, 280 and 420](patterns/unionOdd/README.md) are odd. [198](patterns/union198/README.md) and [330, 378 and 396](patterns/unionThree/README.md) lie with 42. |

The earlier [index](patterns/sixQuarters/index.txt) checks 266 positive comparisons using 28,374 regional tests per arithmetic mode across fifteen tables. These prove separate implications. The later [exclusion of `111`](patterns/chain111Q/README.md) leaves `101` open for this placement. The [older diagnostic for three quarters on each side](patterns/trySix/README.md) records an unsuccessful choice of weights for a case [now excluded](patterns/right420/README.md).

Run `python3 -B patterns/oneFull/cases.py` from the repository root to check the earlier partition and both sets of transcripts. Use `python3 -B patterns/sixQuarters/index.py --audits` for the earlier tables. The individual proof directories give the replay commands for the weighted inequalities.


### Only one word remains in the twelve-pair family

**The residue of 60 must agree with that of 30 modulo 6.** Under [the frame for the twelve pairs represented by (10,6)](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md), the [proof for all 35 geometries](patterns/finish1100/README.md) excludes `0101100`. The [previous reduction](patterns/more198Z/README.md#exclusion-of-0100000) then leaves only `0100100`. In this word 30 and 60 are in one progression modulo 6, and 42 and 66 are in the other. The progressions are 3 and 5 in some order.

The 35 geometries cover [all 2,048 nominal placements](patterns/finish1100/audit.txt) of six auxiliary labels. The [index](patterns/finish1100/index.txt) checks the original fifteen exclusions and the 430 positive comparisons for the other twenty geometries in both arithmetic modes. The counts apply to a single word in this family. The family remains open and the external list still has 175 unresolved targets in this project.

### Private points in the remaining word

**In `0100100` the private points of 70 occupy [at least two different residues modulo 8](patterns/spread70/README.md).** A private point belongs only to its own class. One of these residues is on the half modulo 4 of 28. In particular [70 differs from both 28 and 42 modulo 7](patterns/halfGrid/README.md). These conclusions hold across all 35 geometries under the assumptions above.

Write $R_0,R_1$ for the progressions of 30 and 42 respectively. The classes at [150](patterns/odd150all/README.md) and [210](patterns/even210/README.md) are necessary and each lies in one of these two progressions. The class at 70 [always has a private point in the progression of 42](patterns/near0100/README.md).

| Additional hypothesis | Necessary consequences |
|---|---|
| 210 lies in the progression of 30 | [150 lies there and 126 lies with 42](patterns/jointR0/README.md). The classes at [70 and 210 agree modulo 5 and differ modulo 7](patterns/unionGrid/README.md). Both [280](patterns/odd280R/README.md) and [420](patterns/odd420R/README.md) are necessary and odd. The class at [210 differs from 28 modulo 7](patterns/share28/README.md). |
| 70 has no private point in the progression of 30 | [210 lies with 42](patterns/near0100/README.md#consequences-at-210). Again [70 and 210 agree modulo 5 and differ modulo 7](patterns/unionFull/README.md). This hypothesis is excluded in [two T geometries](patterns/both70/README.md), [LSX and the six B geometries](patterns/twoWeak/README.md) and [00, 01 and 551O](patterns/groupPriv/README.md). |

The [exchange at 280](patterns/quarter280/README.md#concentration-and-exchange-at-280) links the digits of 70 and 280 under a concentration hypothesis now excluded by the two-quarter result. The more general [grid argument](patterns/cellGrid/README.md) fixes the binary and ternary coordinates and keeps track of which of the 35 pairs of digits at 5 and 7 need coverage. This gives simultaneous private points, [a common row in the progression of 30](patterns/rowGrid/README.md) when 210 lies there, and [additional restrictions modulo 25](patterns/liftGrid/README.md). Some conclusions can require different choices of the fixed coordinates.

The [combined index](patterns/spread70/index.txt) checks 3,120 positive comparisons with 196,902 regional tests per arithmetic mode across fifteen tables. The counts concern several different implications. **Both placements of 210 remain open.** In particular [two inconclusive comparisons](patterns/tryR0/README.md) give negative margins in `555T` with 210 in the progression of 42 and 150 in the progression of 30. The saved weights do not decide those cases.

### Geometries excluded in 0101100

The key common-digit comparison puts 70 and 210 together modulo 5 and apart modulo 7. It applies to [the nineteen full geometries](patterns/unionPortfolio/README.md) and [the sixteen with deleted rows](patterns/unionLossR1/README.md). See the [complete proof and dependencies](patterns/finish1100/README.md#proof).

| Excluded geometries | Proof |
|---|---|
| `333T` | [The Q0 obstruction](patterns/octQ0/README.md) and [the remaining positions](patterns/end333T/README.md) |
| `333D,335D,335T` | [Locating 270](patterns/ahead3/README.md) and [seven positions of 112 and 88](patterns/endWide/README.md) |
| `331B,551B,331O,551O` | [One deleted row with 96 or 192 restricted](patterns/lostBO/README.md) |
| `00,01,0S,10,11,1S,330,550,331D,331T,551D,551T` | [The other deleted-row comparisons](patterns/lostRest/README.md) |
| `555T` | [Intersection and common digit at 420](patterns/finish555T/README.md) |
| `555D` | [The ninth of 270 and binary addresses of 112 and 88](patterns/finish555D/README.md) |
| `553D,553T` | [Moving 486 to region 3](patterns/near555D/README.md) |
| `333B,335B,553B,555B` | [Four cases with 96 outside the opposite region](patterns/fourB/README.md) |
| `333O,335O,553O,555O` | [Four cases with 96 inside and 192 outside](patterns/fourO/README.md) |
| `LSX` | [Eight binary orientations](patterns/finishX/README.md) |
| `35X,53X` | [108 and 162 in opposite small regions](patterns/finishOppositeX/README.md) |

In `333T`, [nine comparisons](patterns/expand333T/README.md) and [the reduction to R](patterns/aheadWide/README.md) force 270 to lie with 30. The [sixteenth of 352 and eighth of 336](patterns/six/README.md) give an intersection bound in a subcase. Testing one binary eighth at a time then resolves [all of Q0](patterns/octQ0/README.md), leaving the positions of 180, 330, 336, 378, 396 and 420 free.

### Restrictions used in the reduction

Write $R_0,R_1$ for the progressions of 30 and 42 respectively. The [class at 66 lies in the progression of 42](patterns/more198Z/README.md#exclusion-of-0100000), and 22 and 66 each have a private point there.

The previous [necessity of an odd class at 88](patterns/finish0103/README.md) also gives a private point at 88, and its residue differs from that of 22 modulo 11. If 66 and 88 agree modulo 22, [22 has a private point in each progression](patterns/exchange0000/README.md#the-three-projections-modulo-22) and its private points in $R_1$ meet at least two residues modulo 88.

### The last two words before excluding 0101100

Throughout the twelve pairs, **100 has odd residue and a private point**, by [excluding an even or missing 100](patterns/even100A/README.md), [restricting five locations](patterns/even100B/README.md) and [the final four orientations](patterns/even100C/README.md) in `0100100`, together with [the earlier parity proof](patterns/odd100L/README.md) in `0101100`. Also 70 has a private point in the progression of 42. The class at 210 must occur and have a private point. It is disjoint from 70. All these statements are conditional on the same frame and estimates.

| Word | Additional information |
|---|---|
| `0100100` | If 70 has [no private point in the progression of 30](patterns/near0100/README.md), [150 lies with 30](patterns/traceOneFull/README.md) and [126](patterns/trace126/README.md) and 210 lie with 42. The private points of 100 then meet [at least three residues modulo 2100](patterns/lifts100/README.md). |
| `0101100` | [70 has private points in both progressions](patterns/trace70allL/README.md). [210 lies with 42](patterns/finish210L/README.md). [70 and 210 agree modulo 5 and differ modulo 7](patterns/unionLossR1/README.md). [The private points of 30](patterns/finish210L/exchange.md) occupy both odd residues modulo 4 and at least two residues modulo 7. [150 lies with 30 and has a private point](patterns/loc150allL/README.md). If 28 or 60 covers one binary half of 210 then [420 lies with 42 and has a private point](patterns/finish210L/README.md#consequences-for-multiples-of-210). |

### Why 210 must follow 42 in 0101100

Assume `0101100` and suppose 210 lies with 30. The argument works in all 35 geometries.

1. [150 follows 30 and 250 is odd](patterns/pin210L/README.md). The labels [70 and 210 share a digit modulo 5](patterns/digitL/README.md). [126 follows 42](patterns/loc126L/README.md), and the [restrictions at 7](patterns/overlapL/README.md) and [private points in both halves](patterns/half70L/README.md) separate this digit from those of 10, 30 and 60. The [quarter comparison](patterns/quarterGL/README.md) separates it from 40.
2. [420 is odd](patterns/odd420L/README.md). The [locations of 198, 330 and 396](patterns/three11L/README.md) and [of 270, 462 and 378](patterns/chain462L/README.md) leave two progressions for 270. All other labels in those two lists follow 42.
3. The [intersection term for 7 and 11](patterns/pair555T/product.md) keeps part of the saving before compressing rows. The [ninth of 378](patterns/ninth555T/README.md), [seven other orientations](patterns/end270L/README.md) and [joint ninths of 270 and 378](patterns/last270/README.md) exclude `555T`. The [extension to 34 geometries](patterns/other210L/README.md) and [seven joint comparisons](patterns/other270/README.md) leave four cases. The [last four comparisons and index audit](patterns/finish210L/README.md) give the contradiction. The audit covers all 560 triples of geometry, binary orientation and region of 270.

### How the exclusion of 555T works

The following implications are internal to the proof for `0101100` in [this geometry](patterns/loss0100/README.md#geometry).

1. [70 and 210 agree modulo 5](patterns/unionR1L/README.md). Both have [private points in both halves of the progression of 42](patterns/twins555T/README.md). Only [orientation 111](patterns/side555T/README.md) remains. Each of [40](patterns/both40/README.md), [28 and 100](patterns/both555T/README.md) has a private point in each progression. [126 lies with 42](patterns/need126L/README.md), [250 has odd residue](patterns/finishA555T/README.md) and [420 has odd residue](patterns/odd420T/README.md).
2. A different digit for 420 would require [the half of 28 in the progression of 42](patterns/join420R1/README.md). The [intersection calculation with two digits](patterns/product420/union.md) eliminates [NX and N0](patterns/product420/README.md), with an [independent proof of NX](patterns/nxfixed/README.md). The [ninth of 270](patterns/endYX420/README.md) eliminates YX. The [relative positions of 88, 112, 396 and 336](patterns/endY0420/README.md) eliminate Y0. Thus 420 shares the common digit.
3. [112 agrees with 28 modulo 4](patterns/opp420/README.md) and [270 lies with 30](patterns/target270T/README.md). [Grouping three targets on the common digit](patterns/group420/README.md) and [the half restriction in region 0](patterns/even420R0/README.md) leave two positions for 420. [198, 330 and 396 lie with 42](patterns/at330T/README.md).
4. [100 differs from the common digit](patterns/gtzero/README.md). The five classes at 10, 30, 40, 70 and 100 therefore use all five digits. The private point at 330 excludes the digit of 10. The other four possibilities all contradict the [final comparisons](patterns/finish555T/README.md#seven-comparisons).

Earlier in `0100100` the [two-digit comparison](patterns/frontier70L/README.md#conditional-result-with-distinct-digits) and its [extension to free ternary positions](patterns/align70L/README.md) established agreement of 70 and 210 modulo 5 under additional placements. The [later proof](patterns/both70/README.md#proof) uses agreement under the temporary assumption that 70 has no private point in the progression of 30.

### What changed in 555T

The [earlier partial realizations](patterns/lift555T/README.md) have private points at 557 moduli each. They do not cover the integers. Keeping the [27 wide rows](patterns/wide555T/README.md) excludes their original high tables. [Thinning 150 or 100](patterns/clip555T/README.md) excludes the given realizations even with variable high tables. Under the placements specified in those comparisons, the [private quarter of 100](patterns/pair555T/README.md) and [joint deletion at 150 and 270](patterns/double555T/README.md) hold without fixing 112.

The [binary comparison](patterns/address555T/README.md) rules out both original assignments without fixing the digits at 5, 7 and 11. Moving 112 to the opposite half produces two new assignments that resist the same multipliers. Recalculating [mixed prices separately on quarters](patterns/grid555T/README.md) rules out both new assignments too. These are exclusions of specified configurations, leaving both words open.

### Proof of the exclusion of 0100000

Suppose 66 lies in $R_0$. The earlier reductions leave just `0100000`. The following steps are confined to that word.

1. The [first location and private point arguments](patterns/frontier0000/README.md) leave 16,384 nominal assignments on eleven coordinates. Keeping the [row of 270](patterns/chain270Z/README.md) reduces this to 3,305. The [placements of 396](patterns/lifts396Z/README.md) leave 2,974, and [112 and 196 must both be odd](patterns/both28Z/README.md).
2. The [digit shared by 70 and 210](patterns/digit0000/README.md) differs modulo 5 from the digits of [10 and 30](patterns/join0000/README.md) and [40](patterns/overlap0000/README.md#a-further-restriction-at-40). This improves the joint estimate at 5 and 7.
3. The [final comparison](patterns/more198Z/README.md) also retains part of the [saving at rank one](patterns/more198Z/retained.md) after reserving overlap. Its [570 files](patterns/more198Z/audit.txt) with 56,211 regional tests exclude every remaining assignment. See the [reproduction commands](patterns/more198Z/README.md#replay).

### Proof of the exclusion of 0100103

Suppose 88 is absent or has an even residue. The [exclusion of `0101103`](patterns/quarters1103/README.md) leaves just `0100103`. The [first reductions](patterns/thirds0103/status.md#what-is-forced-in-all-35-geometries) put 150 in $R_0$, 210 in $R_1$ and 250 on the original odd parity. This is placement `F1`. The [combined count](patterns/thirds0103/status.md#counting-the-remaining-assignments) reduces 2,048 tuples to nine, in the order 108, 162, 486, 96, 192, 256.

* The [joint residues at 250, 400, 600 and 750](patterns/leaves600Y/README.md) and [both final codes for 180 in `333T-1110Y-ESL`](patterns/finishESL/README.md) enter the [disjunction modulo 4](patterns/end1110Y/README.md). At least one of 40 and 100 must agree with 28.
* [The regional comparisons](patterns/loc198F/README.md) place 198 in $R_1$ and 270 in $R_0$, leaving 36 normalized assignments. The [comparison at 60](patterns/end100F/README.md) eliminates nine. The classes at [330](patterns/loc330F/README.md), [378](patterns/loc378F/README.md) and [396](patterns/loc396F/README.md) are forced into $R_1$.
* If 40 agrees with 28 modulo 4, the [first three quarters of 112](patterns/quarter112F/README.md) and [last quarter](patterns/last112F/README.md) eliminate 18 assignments. If 40 differs, [the nine final assignments](patterns/end110F/README.md) are impossible. This is the contradiction.

The [independent index audit](patterns/finish0103/audit.txt) covers all 73,728 nominal positions before normalizing the quarter of 40. The [proof guide and reproduction commands](patterns/thirds0103/status.md) give the supporting calculations. In the three words remaining at that stage the [earlier whole-region bounds](patterns/barrier66/README.md) still admit points in `555T` even for all real caps in the stated ranges.

### The class at 66 follows 60 when 60 lies in the progression of 42

For the [twelve pairs represented by (10,6)](patterns/trim88/README.md#conditional-theorem), assume [Pérez's external estimates](patterns/high389/README.md). **If the residues at 60 and 42 agree modulo 6, the class at 66 lies in that progression and the class at 22 has a private point there.** This holds regardless of 88.

The [proof of the exclusion of `0101000`](patterns/last378/README.md) combines the positions of 180 and 270 in the four outstanding `555T F` cases. The new [discount at 7](patterns/rows180/README.md#a-second-discount-from-the-pair-flow) also applies on other geometries. On the last quarter of `333T` the calculation uses 378 while leaving 180 free.

The [audit of all seven stages](patterns/last378/audit.txt) covers 352 certificates with 25,049 tests. Five words remained at that stage, `0100000`, `0100100`, `0100103`, `0101100` and `0101103`.

### An odd class at 66 is necessary for the twelve pairs represented by (10,6)

Assume the [frame for these twelve pairs](patterns/trim88/README.md#conditional-theorem) and [Pérez's external estimates](patterns/high389/README.md). **The class at 66 must have residue 3 or 5 modulo 6 and a private point. Its residue differs from that of 22 modulo 22.** If 198 is absent or even, the private points of 66 meet at least two of its three lifts modulo 198.

The [regional argument](patterns/force66/README.md) and [binary quarters](patterns/quarter66/README.md) exclude `0100300` and `0100500` after the exclusion of `0100003` below. The [audit](patterns/force66/audit.txt) left six words at that stage. The [optional accelerator](patterns/loss0100/FAST.md) reproduces the independent price calculation.

There is a [limit to the whole-region method](patterns/barrier66/README.md). All six words admit a single destination per label satisfying the 919 comparisons in geometry 555T. For five words we prove this for all real caps in the stated ranges. These assignments leave finer residues unspecified. In the [555T branch of `0101000` with placement F](patterns/row270/README.md), keeping the ternary rows of 270 and testing binary quarters reduced the problem to the four assignments resolved above.

### The location of 66 if 88 is absent or even

Under the [same assumptions for the twelve pairs represented by (10,6)](patterns/trim88/README.md#conditional-theorem), **if 88 is absent or even, 66 lies in the progression of 42 modulo 6**. Both 22 and 66 have private points there with different residues modulo 22. [Keeping 100, 150 and 250 together](patterns/joint0003/README.md) excludes `0100003` in all 35 geometries. The [two exact calculations](patterns/joint0003/audit.txt) cover 32,768 assignments. This step reduced the family from nine words to eight.

### Ten more exclusions for the twelve pairs represented by (10,6)

Assume the [combined high estimates](patterns/high389/README.md) and [the stated frame](patterns/trim88/README.md#conditional-theorem). **The classes at 30 and 42 must occupy distinct progressions modulo 6, one at 3 and the other at 5. The class at 22 must be odd and have a private point.** A private point belongs only to its own class in the full cover.

* [Retaining the loss at five](patterns/loss0100/README.md) and [testing binary quarters](patterns/quarters0100/README.md) exclude `0130100`, the last possibility with even or missing 22.
* [Separating the destination of 150](patterns/agree/README.md) excludes `0000100` and `0001100`. Write $R_0$ for the progression of 30 modulo 6 and $R_1$ for that of 42. A [class exchange](patterns/agree/README.md#two-residues-after-deletion) forces a private point of 10 in $R_0$. If 60 is in $R_1$, the private points of 30 occupy both lifts of its residue modulo 60.
* [Five exclusions with even or missing 88](patterns/even66/README.md) and [two more with odd 88](patterns/odd88/README.md) show that removing 66 and 88 together uncovers an odd integer. If 60 is in $R_1$, then 66 is odd with a private point. If 66 is absent or even, 60 is in $R_0$, 88 is odd with a private point and 22 has a private point in each large progression.

The [joint audit](patterns/agree/frontier.txt) leaves **9 of the previous 19 normalized words**. The 318 new certificates use 29,147 regional tests. Both implementations give positive margins in all 1,052 comparisons. These are restrictions on one family of placements. The number of rows remaining on the external list stays at 175. The [fractional examples](patterns/barrier0100/README.md) explain a limitation of the whole-region method before splitting the destination of 150.

The earlier steps are [the first 16 exclusions](patterns/trim88/README.md), [simultaneous row deletions](patterns/rows103/README.md) and [additional column deletions](patterns/columns1100/README.md). Their [joint audit](patterns/columns1100/frontier.txt) reduced 37 words to 19 with 77 certificates and 8,574 regional tests.

### One full target excluded in case 389

**Under the external estimates described in [the proof](patterns/quarter389/README.md), the pair (10,34) is impossible.** The setting is case 389, with residues 0, 1, 2, 2 and 0 at 4, 6, 12, 16 and 18, respectively, and an odd residue at 10. The pair gives the residues at 36 and 72. This is the row `target 247 389 10 34` of [Sergio Pérez's list of 176 targets](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). This exclusion leaves 175 rows on that list, including six in 389. It does not settle [Erdős #273](https://www.erdosproblems.com/273).

* [Twenty-one comparisons](patterns/force389/README.md) reduce seven placements to one arrangement up to symmetry. [Two comparisons using quarters](patterns/quarter389/README.md) exclude it without reserving any additional classes. The same proof applies to 1,006 of the 2,592 pairs in this frame, including exactly one of the 176 listed targets.
* [The assignment audit](patterns/quarter389/audit.txt) checks all 16,384 tuples of the branching decisions before symmetry reduction. Both price calculations give a minimum normalized margin of at least $513997140/10^{15}$ across the 23 new leaves. The proof uses the ordinary ridge-four bounds. The estimates for arbitrarily large prime factors remain external assumptions.
* **A further restriction on (10,6).** Under [additional estimates](patterns/high389/README.md), [the double removal](patterns/trim108/README.md) rules out an even residue at 28 in all 50 exceptions to the earlier parity proof. In all 1,584 pairs to which [the result for 40](patterns/class40/README.md) applies, 28 and 40 must now both have odd residues and private points. The placement with both residues odd is still open at (10,6).
* **When both 28 and 40 are odd**, two projected assignments at (10,6) [satisfy all 862 tests per side](patterns/barrier389/README.md) on a specified grid, even with exact pure unions. [A new comparison](patterns/trim162/README.md) recomputes the costs after removing full ternary rows. Eight certificates exclude both examples and the variations described in the two placement tables there. In particular 70, 486 and 768 are free. [The simultaneous tests](patterns/arms389/README.md) close the three remaining cases for the two templates on the last twelve pairs, including (10,6). Every placement at 162 is now covered under the other hypotheses. Both exact calculations agree on all 44 scaled margins. Other placements of the labels in the templates remain open.
* **A private point at 36 throughout case 389.** The [whole-region proof](patterns/wide389/README.md) excludes 38 more pairs represented by (0,6) and 456 by (0,3). Under the indicated external estimates this gives 1,500 exclusions in the 2,592-pair frame. For every choice or absence of 72, modulus 36 must occur and must cover an integer missed by every other class. These additional pairs contain no new row of the 176-target list.
* **Four further necessary classes at (10,6).** Under the same combined estimates, [the seven placement decisions](patterns/routes389/README.md) force 30, 42 and 60 each to occur with residue 3 or 5 modulo 6 and a private point, without the two additional placement tables. [Ten quarter comparisons](patterns/quarter70/README.md) then force 70 to occur with odd residue and a private point. Removing 70 and 210 together must expose odd integers in two or three distinct residues modulo 210. This leaves 62 of 1,536 normalized words at this step. The conclusion applies to all twelve pairs with this exact grid.
* **When 30 and 42 agree modulo 6**, [21 whole-region comparisons](patterns/whole389/README.md) force 22 to have an odd residue and a private point. [Four more comparisons](patterns/whole389/README.md#adaptive-choice-of-caps) force 66 to have a private point and residue 3 or 5 modulo 6. The classes at 22 and 66 are disjoint. The 37 remaining words split into five with agreement and 32 with disagreement.
* **In the same branch**, [70 has a private point in the region of 30 and 42](patterns/point70/README.md), so it is disjoint from both. The class at 210 must exist with a private point. [Seven further comparisons](patterns/point1/README.md) force 70 to have a private point in the other large region as well, except possibly in `0000100` and `0001100`.
* **Both private points are necessary.** [Fourteen quarter comparisons](patterns/quarter210/README.md) settle the two exceptions under the same agreement hypothesis. The class at 70 has a private point at 3 and another at 5 modulo 6. Removing 70 and 210 together leaves gaps in exactly three residues modulo 210. The [projection lemma](patterns/quarter210/README.md#a-projection-lemma) gives further restrictions on 126, 280, 420 and 630. The later comparisons above reduce these 37 words to 19.

### Earlier private point arguments in case 389

Suppose the residues at 4, 6, 12, 16 and 18 are 0, 1, 2, 2 and 0, respectively, and the residue at 10 is odd. The [replacement proof](patterns/gaps389/README.md) shows that **two odd integers distinct modulo 280 must each belong to just one class, at 28 or 40**. They may belong to the same class. This holds for arbitrary placements or absence at 36 and 72. It strengthens the [earlier gap](patterns/odd389/README.md), which used the [even-36 calculation](patterns/choice389/README.md).

These are conditional results. In particular we rely on the early and ordinary ridge-four bounds of Sergio Pérez for the high primes. The replacement proof has 149 certified branches, checked with two pricing implementations and a separate audit of the labels. The following counts overlap. They record necessary conditions obtained before the quarter comparison. These earlier arguments alone did not remove a whole row of the [176-target list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt).

| Pairs of residues at 36 and 72 | Additional conditional conclusion |
|---|---|
| 1664 of 2592 | Both 28 and 40 are required and each has a private point. The [first 1584](patterns/class40/README.md) and [80 more](patterns/without28/README.md#trimming-the-region-used-by-96) are disjoint sets of pairs. For the latter use also [the private point at 40](patterns/drop40/README.md). |
| 1534 of 2592 | [Both residues are odd](patterns/class28/README.md), including at (10,34). |
| 1288 of the 1296 with even 36 | If 28 is absent or even, [10, 30 and 40 are pairwise disjoint](patterns/meet389/README.md). |
| 941 of 2592 | [Regional restrictions](patterns/slices389/README.md) on private points when 28 and 40 are both odd. |
| 962 of 2592 | [Nine half comparisons](patterns/mix389/README.md) forbid one family of placements involving five reserved classes. |
| Six remaining in the trim at 96 | If 28 is absent, [60 lies in the same region as 30](patterns/cut60case/README.md), and 10, 30, 40 and 60 are pairwise disjoint. |

### Earlier reductions

* **A finite minimum of 79 templates.** For [Pérez's list of 176 targets](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt), [rank comparison](patterns/transport79/README.md) reduces the 81 sufficient profiles to 79 for specified whole-region tests. A matching lower bound holds even when pure prices are ignored. This is a minimum within the defined transfer rules. It does not exclude any target.
* **Case 339 and the response to [NPAFCJ](https://erdosproblemaday.com/submission/npafcj).** The [new derivation](patterns/rederive339/README.md) includes one price by hand, a new standard-library implementation of all 38 leaves for (11,2) and seven replacement certificates. This step now uses no assignment discounts. The [geometric appendix](patterns/rederive339/geometry.md) checks the narrow row and the sharing of high charges. The underlying high cell bounds remain hypotheses.

[Sergio Pérez's 27 December update](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/README.md) uses our earlier reduction and gives a conditional exclusion of the three remaining representatives of 339. We [reproduced the five new stages](patterns/review339/README.md) and checked the even-pair geometry separately. The elimination of the remaining representatives is credited to Pérez. The public [review of CQ112C](https://erdosproblemaday.com/submission/cq112c) covered other parts of that submission. We have not independently derived the full chain of external estimates for arbitrary primes.

## New bounds conditional on the estimates of Sergio Pérez

The [prime-by-prime calculation](patterns/support/README.md) requires an active largest prime factor **at least 173** and a period of at least $5.191\cdot10^{65}$. It uses the 671 supplied inequalities of Notes 7–8, and Note 9 for the period. The [external estimates](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) have not all been independently derived here.

The table below gives intermediate results on configuration 339 preceding the later conditional exclusion. Each note specifies its own inputs.

| Calculation | Conclusion |
|---|---|
| [Two new weighted tests](patterns/support/README.md) | At least 57 active primes, one at least 311. Period at least $1.047\cdot10^{125}$. |
| [Seven compulsory classes](patterns/case339/README.md) and [adaptive parameters](patterns/adaptive339/README.md) | The classes at 22, 28, 30, 40, 42 and 60 must have the parity of 10. Both 36 and 72 are required. |
| [Eight residual profiles](patterns/residual339/README.md) | Six excluded. **58 of 2592** pairs at 36 and 72 remain in two profiles, with [three representatives](patterns/residual339/README.md#reduction-to-three-representatives). The class at 36 must have parity opposite to 10. |
| [Intersections with 16](patterns/meet339/README.md) and the exclusions of [(11,2)](patterns/halves339/README.md) and [(0,11)](patterns/enclosed339/README.md) | The classes at 36, 40 and 72 must each be disjoint from the class at 16. |
| [Two charge vectors](patterns/point110/README.md) and [a smaller domain](patterns/domain110/README.md) | A family in (11,0) is excluded for all admissible charges, with the placement at 66 and the half of 60 free. |
| [Mode 0](patterns/mode0/README.md) | A family in (11,35) is excluded even when 256, 486 and the high charges can change. |
| [Binary split](patterns/binary339/README.md) | A family containing the earlier mode 3 example is excluded. Only low digits of six further pure moduli need to be fixed. |
| [Exact overlap](patterns/case339/overlap.md) | The reciprocal sum is at least $64957/55440$. The sharp local count is elementary. |

Additional calculations address [the family at (11,0)](patterns/broad110/README.md), [the corresponding family at (11,6)](patterns/domain116/README.md), [a separate pilot at (11,6)](patterns/probe116/README.md) and [private points in all three representatives](patterns/meetodd/README.md). The [finite relaxation](patterns/obstruction339/README.md) explains the fractional obstruction to the earlier tests. The [research log](RESEARCH.md) records the hypotheses, failures and next step. The unconditional smoothness result below is independent of these inputs.

## No 131-smooth cover

The [proof through 131](cut/after/README.md) excludes every finite cover whose moduli have prime factors at most **131**, with no bound on the sizes of those moduli. It uses a [conditional bound on four coordinates](cut/after/rectangles.md) and an [additional compositeness test](cut/after/extra.md). The latter increases the escape margin. Some prime $q\ge137$ must then be the largest prime factor of at least $q$ moduli with the same exact valuation.

A [separate bounded conclusion](cut/after/family.md) forces **137 or more pairwise disjoint classes** with a common largest prime factor $137\le q<5\cdot10^{11}$ and all moduli below $10^{148}$. At least 134 share a valuation. Unless at least 137 do, the family has at least 258 members, at least 122 of each valuation. The classes reduced modulo $m/q$ agree at a point outside every earlier class.

## No 127-smooth cover

The [projected survivor proof](cut/next/projected.md) excludes every finite cover whose moduli have prime factors at most **127**. Hence some prime $q\ge131$ is the largest prime factor of at least $q$ of the moduli with the same exact valuation.

The [first-hit argument above 127](cut/next/family.md) also forces a family of at least **131 pairwise disjoint classes** with a common largest prime factor $131\le q<5\cdot 10^{11}$ and all moduli below $10^{160}$. Each valuation at $q$ is one or two. At least 127 coincide. Unless at least 131 coincide, there are at least 109 of each valuation and at least 239 in total. After dividing their moduli by $q$, these classes have a common point avoiding every class at smaller largest prime factors.

## A 113-smooth obstruction and many required families

The [earlier theorem](cut/README.md) rules out a cover using only moduli with prime factors at most **113**. For every hypothetical cover, there is a family of at least **127** pairwise disjoint classes with the same largest prime factor $127\le q<5\cdot10^{11}$. Their valuations at $q$ are 1 or 2, at least 125 of one valuation. A second family has at least **118** members all of valuation one, with $127\le q<10^9$. After dividing the moduli by the common prime in either family, the reduced congruences have a common point avoiding every class at smaller largest prime factors.

For valuation one and $127\le q<10^{10}$ there must be many families of size $\max(106,1+\lfloor q/5\rfloor)$ with the same agreement and avoidance property. The intersections after reduction give at least [**2,130 distinct arithmetic progressions**](cut/centres.md) incomparable under inclusion. Another selection gives [**760 families**](cut/packing.md) each differing from any other in at least eleven original classes in each direction. Families may share members. The [example at 181](cut/rigidity.md) explains why upper bounds on digit probabilities alone leave an obstacle.

## Sharp counts on a period of 5040

The [25 admissible divisors](patterns/README.md) leave at least **871** gaps in 5040. Fewer than **900** gaps force all six moduli 4, 6, 10, 12, 16, 18 and one of three labelled intersection graphs. The sharp upper bound for positions covered exactly once is **3,577** with all 25 moduli and **3,783** allowing omissions.

## A conditional reduction of the 375 case

The [local coverage formula](patterns/pack.md) is independent of outside computations. Combining direct counts with the numerical bounds and comparison inequalities of [Sergio Perez](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) gives a [conditional exclusion](patterns/case375/README.md) of his remaining representative for 375. The three trees have 1,172 leaves and the new certificates pass all 1,191 tests. With the earlier reductions, this removes one entry from the list of 19. The full chain of external bounds has not been independently verified here. A [diagnostic for 339](patterns/priorities/README.md) shows that the same finite inequalities allow an assignment even after fixing further classes.

## Necessary conditions for every placement

* [At least **113 pairwise disjoint classes**](weights/README.md) have a common largest prime factor $113\le q<2.5\cdot10^9$ and moduli below $10^{101}$. Their valuations at $q$ are 1 or 2. At least **113** share a valuation unless $q=113$ and the family has at least **219** members, at least 107 of each valuation. In all cases at least 111 share a valuation. The family has more than $21q/100$ members.
* [A second family of at least **106**](weights/README.md) has $113\le q<4\cdot10^8$, all $m<10^{100}$, more than $q/5$ disjoint classes and valuation **exactly one** throughout. Both families have a common solution after reducing their moduli to $m/q$, outside all classes with smaller largest prime factor. In each family the largest group of a single valuation has cofactor lcm above **14,414,400**. The two primes and families may differ.
* [At least **109 pairwise disjoint classes**](dozen/README.md) have a common largest prime factor $109\le q<4\cdot10^7$ and moduli below $10^{72}$. Each has exact valuation 1, 2 or 3 at $q$, and **at least 51** share the same valuation. The family has more than $q/5$ members. After reducing each modulus to $m/q$ their congruences have a common solution outside all classes with smaller largest prime factor.
* The [second localization](dozen/middle.md) also guarantees a family of at least **107** with all those properties and tighter bounds $107\le q<10^7$ and $m<10^{62}$. The two families may differ.
* For some prime $r\ge137$, at least $r$ moduli have largest prime factor $r$ with the same exact exponent. This uses the [private-point argument](SMOOTH.md#5-a-common-largest-prime-power) after excluding 131-smooth covers. The prime may differ from the bounded ones above.
* [At least **1,564 distinct moduli**](layers/README.md) exceed **40,000,000** and have a prime divisor at least 31. The [joint tail estimate](branches/tail.md) puts this count inside $m<10^{360}$ and $P^+(m)<2^{60}$.
* [At least **30 moduli**](four/README.md) have largest prime factor at least 31 and either four or more distinct prime factors above 7, or exactly three such factors and divisibility by 30. The same [finite bounds on size](branches/tail.md) hold. The [earlier result](six/README.md) required 20 moduli with at least six distinct prime factors including one above 29.
* [At least **301** moduli](sparse/coupled.md) have largest prime factor at least 31 and satisfy one of two conditions. Either at least four distinct primes above 7 divide the modulus, or exactly three do and 3 also divides it. Each such modulus has at least five distinct prime factors. The proof combines [the pair calculation](sparse/README.md) with the six-row estimate above.
* [At least **651 moduli** must exceed **4,000,000**](DEGREE.md). The argument allows arbitrary sizes for the 650 exceptions in the contradiction.

## Toward a bound for unrestricted prime factors

[Grouping divisors with a common prefix](reduction/grouped/README.md) gives a uniform bound of 0.008577205049755126 on the payments from 101 through 251. For the specific 28 classes of placement 127-15 the weighted bound forces at least **1,036,560** additional moduli with at least four distinct prime factors above 7 and largest prime factor at least 257. This conclusion requires that exact placement.

For the 28 fixed classes labelled 127-15, the [row-dependent calculation](reduction/robust/README.md) certifies an escape mass above 0.01287 through 97. The subsequent positive estimated margin is a sampling result for that one placement. The deterministic estimate for 101 through 200,000 remains open. Both [trial division through 997](reduction/robust/screen.md) and a [particular application of Jensen's inequality](reduction/robust/partition.md) exceed the available budget.

## Products of two earlier primes

For all placements the [uniform estimate](reduction/pairs/README.md) gives at most **0.0076895643845486** for the nonexceptional classes with largest prime above 97 under the specified distortion measure. Here an exceptional modulus has largest prime factor at least 101 and at least three other distinct prime factors greater than 7. The estimate includes the infinite tail. See [two obstructions to extending the estimate](reduction/pairs/barrier/README.md).

The [joint estimate for a variable prime cutoff](reduction/pairs/joint/README.md) charges all classes at primes above 200,000 less than **0.000418** in the stated measure for any placement. For the prescribed 28 classes it forces at least **1,057,449** exceptions already between 101 and 200,000. The profiles here differ from the one used in the proof for primes through 89.

For a cover containing the specified 28 classes the [increasing smooth part argument](reduction/pairs/activation.md) raises the earlier minimum of 347,742 to **1,292,214** exceptional moduli, with no upper bound on the largest prime. The [previous conditional theorem](reduction/mixed/README.md) gives a different count with a bounded range for that prime. The [randomized calculation](reduction/test/README.md) is a separate experiment on that placement.

The [finite sufficient criterion](reduction/README.md) treats the unrestricted question separately. It includes proved bounds on the infinite tails and on stages through 97 for **one** placement of 28 classes. The intermediate stages and the other placements remain unresolved.

The [earlier result](TRIPLES.md) requires at least **67 distinct moduli**, each with **at least five distinct prime factors**, including three larger than 7. At least two of these 67 or more share their largest prime factor. The inequality in the theorem quantifies their combined contribution at that prime.

The [previous proof](PROOF.md) gives two further necessary conditions.

* The least common multiple of the moduli must have a prime factor at least **47**.
* At least **three distinct moduli** must have the same largest prime factor, and each of those moduli must contain a second distinct prime factor of at least **23**. Section 7 gives the quantitative inequality.

The prime in the first assertion need not be the common prime in the second. A prime factor of a modulus is different from the prime $p$ defining it. These bounds complement work on the largest defining prime and on the size of the least common multiple.

## Reproduce the proof

Run from the root of this repository with Python 3.10 or later. For the computations below use a C++17 compiler supporting `__int128` and `-ftrapv`, such as Clang. Set `CXX` to the compiler executable if needed.

For the [proof through 127](cut/next/projected.md) and the [bounded family](cut/next/family.md), run

    python3 -B -m cut.next.check --jobs 5 --rebuild
    python3 -B -m cut.next.family

Run the [proof through 113](cut/README.md) with the first command. The second checks individual placements at 127 as an experiment.

~~~sh
python3 -B -m cut.check --rebuild
python3 -B -m cut.next.probe --rebuild
~~~

The [earlier proof](weights/README.md) through 109 has smaller upper cutoffs. The second command here reproduces the former obstacle at 113.

~~~sh
python3 -B -m weights.check --rebuild
python3 -B -m weights.check --probe113
~~~

The [earlier twelve-row argument](dozen/README.md) gives the families of sizes 109 and 107 with smaller modulus cutoffs. The first command below also regenerates and checks the auxiliary tables. The last two commands reproduce the diagnostics on individual placements.

~~~sh
python3 -B -m dozen.check --limit 107 --rebuild
python3 -B -m dozen.check --limit 103
python3 -B -m dozen.check --limit 97
python3 -B -m dozen.check --limit 109
~~~

For earlier bounds see the [branch calculation](branches/README.md), the [two finite ranges](branches/tail.md), and the [verification log](checks/branches.txt). The additional [pair table](four/README.md) and [variable-cutoff sieve](reduction/pairs/joint/README.md) have their own reproduction instructions.

~~~sh
python3 -B -m branches.check
PYTHONPATH=. python3 -B four/check.py
python3 -B -m layers.check
python3 -B reduction/pairs/joint/check.py --direct
~~~

See the corresponding manuscripts for the commands that regenerate all tables. The [weighted core search](checks/adaptive.txt) and the [layer calculation](checks/layers.txt) both run a second search on their input data. The [direct checks](checks/layers-direct.txt) use a separate sieve for individual excesses and exact rational calculations on selected shells. The [six-factor certificate](checks/six.txt) uses the table in the six directory.

~~~sh
python3 -B -m adaptive.check
python3 -B -m layers.direct
PYTHONPATH=. python3 -B six/check.py six/table
~~~

The following earlier calculations each include a second minimization using the same stage tables.

```sh
python3 -B -m degree.check
python3 -B -m degree.replay
python3 -B -m split.check
python3 -B -m split.replay
```

[Large moduli](checks/degree.txt) · [Second search](checks/degree-replay.txt) · [Largest prime](checks/split.txt) · [Second search](checks/split-replay.txt)

### The 67-modulus result

```sh
python3 -B -m triples.check
python3 -B -m triples.replay
```

The [main verification](checks/triples.txt) evaluates all terms. A [second minimization](checks/triples-replay.txt) verifies the two discounts with a different factor sieve and a direct sort of the largest class costs. The two searches share the C++ tables.

### Earlier results

The following two commands only require Python. These verifications use the standard library and require no network connection or GPU. The final comparisons are rational. Decimal output is for display.

```sh
python3 -B bounds.py
python3 -B replay.py
```

[The main run](checks/certificate.txt) tests the two restrictions and the extra cost in Section 7. Use `smooth` or `mixed` as an argument to run one part. [The replay](checks/replay.txt) shares the prime-by-prime arithmetic and independently implements the finite minimization at fixed period 5040. Each program should print `PASS` once per family.

| Calculation | Role |
|---|---|
| [core.py](core.py) | Enumerate normalized classes and certify the overlap and survivor discounts |
| [bounds.py](bounds.py) | Evaluate the compressed expectations and control all omitted prime powers |
| [replay.py](replay.py) | Recompute the discount thresholds with a separate search |
| [barrier](barrier/weighted.md) | Test the limits of varying the distortion parameters in the unrestricted problem |

## Other checks

The [research log](RESEARCH.md) is in Spanish. The [grid experiment](experiments/grid/README.md) and [unrestricted tail estimates](experiments/tail/tail.md) are exploratory and play no role in the certificates. The earlier `excess.py` tests a smaller core. To check a proposed full construction, use `python3 verify.py FILE` with a canonical residue and modulus per line, separated by whitespace. The separate `python3 verify.py --wang` downloads two pinned data files from [Haosen Wang](https://github.com/haosenwang1018/erdos-273-shifted-prime-covering), checks their hashes and verifies the two half-covers. Their modulus sets intersect in 29 places.

## Attribution and review status

The public AI reviews of [DSTHRB](https://erdosproblemaday.com/submission/dsthrb), [H6GZ2R](https://erdosproblemaday.com/submission/h6gz2r) and [NVJXNW](https://erdosproblemaday.com/submission/nvjxnw) record **PARTIAL**. The requested explanations are in the [survivor comparison](cut/after/rectangles.md#why-both-estimates-can-be-used-in-the-same-inequality) and [domain transfer lemma](patterns/case375/README.md#domain-transfer-lemma).

The [public review of MZK6SK](https://erdosproblemaday.com/submission/mzk6sk) records **PARTIAL**. An external AI reviewer reproduced both runs of the checker at [ce03aae](https://github.com/srfahd/erdos-273/tree/ce03aae13a961a3819d562ef0105e81b1eb78b0a), including the full rebuild. The reviewer did not independently derive the inequalities behind the computation.

This is AI-assisted research conducted for Fahd Afwallah. OpenAI Codex (GPT-6) and its subagents searched the literature and public code, developed the arguments, wrote and ran the programs, and performed adversarial checks. The manuscript cites the earlier methods used. The authors' adversarial checks were internal. No independent human review or claim of priority is implied.
