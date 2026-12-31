# Exclusion of orientation 111 for one placement of 150 and 210

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Consider a finite covering of the integers by single residue classes $a_m\bmod m$ with distinct moduli $m=p-1$, where $p\ge5$ is prime. Assume [the twelve-pair frame of case 389](../trim88/README.md#conditional-theorem) and [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Work in word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0$ and $R_1$ be the progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose the class at 150 lies in $R_0$ and the class at 210 in $R_1$.

**At least one of the classes at 40, 60 and 100 agrees with 28 modulo 4.** In other words, [orientation `111`](../halve70/README.md#eight-comparisons-per-geometry) is impossible. No condition is imposed on the sets of witnessing quarters of 150 or 210.

The frame represents one of the targets in [Pérez's list](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). This theorem excludes part of that target. The target and Erdős problem 273 remain open in this project.

## Proof by contradiction

Assume `111`. Denote the two odd residues modulo 4 by $H$ and $K$, with 28 on $H$ and 40, 60 and 100 on $K$. A private point belongs to just one class of the cover. Use the [region coordinates](../routes389/README.md#proof) of the comparisons, so on the large parity $x=2t$ and the quarter, eighth and sixteenth refer to $t$ modulo 4, 8 and 16. In particular $H$ consists of quarters 0 and 2, and 40 occupies quarter 1.

### The digit modulo 5

The ingredients that precede the digit argument include [private points of 70 in both regions](../both70/README.md), [the placement of 126](../force126T/README.md), [the witness in the quarter of 40](../locate270T/quarter.md) and [the local grid test](../liftR1/README.md#two-tests-on-the-same-grid). In particular 10, 30, 40, 60 and 100 use five different digits modulo 5, and 150 uses a different lift modulo 25 of the digit of 100. The witness follows by excluding [`111-023-0123`](../locate270T/README.md) using the earlier [three-quarter theorem](../closeCross/README.md).

First suppose 70 and 210 have distinct digits. Use [126](../union126/README.md), [250](../union250/README.md), [270, 280 and 420](../unionOdd/README.md), [198](../union198/README.md), [330, 378 and 396](../unionThree/README.md), [the four quarters for 150](../allLeft/README.md), [the simultaneous restrictions](../batchDistinctV/README.md) and [the position of 88](../quarterDistinctV/README.md). The [common-digit argument](../common111V/README.md) then excludes both possible regions of 240. Discard conclusions specific to this supposition.

The common digit cannot be that of 10 or 30 by the private point of 70 in $R_0$. [The digit of 40](../leftCommon40V/README.md) and [the digit of 100](../markLeftFV/README.md) are excluded. Hence both classes use the digit of 60. They have different residues modulo 7 by privacy of 210. Also 280 and 420 occur with odd residues and private points.

### Mandatory classes and regions

1. [The parity of 250](../endD/README.md) excludes an absent or even 250. [The placement of 112](../end0DDV/README.md) puts 112 on $H$. [The location of 330](../odd330X/README.md) puts 330 in $R_1$. The argument for 112 allows both parities of 270. If 420 lies in $R_0$, it must be [on the half of 28](../quarter420DV/README.md).
2. By [the extra marks](../markX60V/README.md) and [the support calculation](../supportX60V/README.md), 270 is present and has a private point. If it is even, use successively [the small regions](../outsideX/README.md), [the location of 240](../loc240X/README.md), [the joint restrictions at 180 and 240](../third70X/README.md) and [the last six inequalities](../extraDKX/README.md). This rules out even 270. In particular, the placements obtained *under* the even hypothesis are no longer available.
3. Now 270 lies in $R_0$ or $R_1$. [The parity calculation at 240](../right240X/README.md) gives an odd class with a private point. With 112, 240, 250 and 270 all odd, first place [198](../place198DV/README.md) and [378](../tail378X/README.md) in $R_1$. If 396 is absent or outside $R_1$, [462 must be there](../need462DV/README.md) and [this is impossible](../place396DV/README.md). Hence 396 lies there. [The triple calculation](../tripleDV/README.md) now puts 462 there too.

### Exhaustion of the joint positions

Use [the 688 normalized positions](../tripleDV/README.md#the-688-positions). In `qdLiyueh` the indices $q,i$ locate 88 and 112, and $d$ describes 270. In $R_1$ the third of 126 is 0, $y$ and $e$ are the thirds of 198 and 396, $u$ is the ninth of 378 and $h$ the half of 396. Letters B and C put 270 in $R_1$ on ninth 0 and 1 respectively. D and F put it in $R_0$ and distinguish the digits of 40 or 60 from the digit of 100.

The following counts refer to these tags only. Later subdivisions can introduce many new comparisons within one tag.

| Consequence | Tags still to check |
|---|---:|
| [280 on the half of 28](../half280Q/README.md), [336 there in region 1](../three336Q/README.md) and [400 odd](../parity400Q/README.md) | 688 |
| [88 outside quarter 1](../freeQ1DV/README.md) | 516 |
| [198 with 396 and 126 with 378 modulo 18](../meet378threeDV/README.md#both-coincidences), using [the first six blocks](../active180Q/README.md#combined-replay) and [the next eleven](../inside180Q/README.md#combined-replay) | 66 |
| [180 in region 0 on the half of 28](../inside180Q/README.md#position-of-180), [the two pairs on different thirds](../common0Q/README.md) and [240 in region 0](../right3240Q/README.md#combined-replay) | 36 |
| [Case B excluded](../double126Q/README.md) and [420 with 30 if 88 is on the half of 28](../other420Q/README.md) | 24 |
| [352 in the quarter of 88](../third352DV/README.md) and [quarter 0 excluded](../end0CQ/README.md#quarter-0-is-impossible) | 8 |
| [396 on the half of 60](../half3CQ/README.md#half-of-396) | 4 |
| [270 on the third distinct from both pairs and 420 on the half of 28](../right3DFQ/README.md) | 1 |

The remaining tag is `3CL02021`. Put 112 on eighth 0 and 352 on sixteenth 3. Now 420 can lie in either progression but is on $H$. Both [the calculation with 420 in region 0](../cross3C0/README.md) and [the one in region 1](../cross3C/README.md) force 180 to use the digit of 40, with 400 on eighth 1 and 240 on eighth 7 after simultaneous normalization. In region 0 for 420, the eighth of 336 is 2 or 4. In region 1 it is 4.

Finally 280 lies in quarter 0 or 2. In each of the six resulting placements, [the last comparison](../single280Q/README.md) covers the digits of 10, 30 and 40 together, the digit of 100, and the digit of 60. For the first two alternatives it shortens the comparison interval in $R_0$. For the last it groups 70, 210 and 280 on whole tests in $R_1$. All eighteen inequalities have strictly positive lower margins. This contradicts the required nonpositive comparison in every remaining case and proves the theorem.

## Verification

The [driver](replay.py) gathers [22 stages](check.txt) with **9,168 comparisons and 1,156,823 regional tests per arithmetic mode**, counted with multiplicity. These are counts of the supplied main tables. They include auxiliary conclusions, some tables for other orientations and shared rows such as the first fifteen comparisons at 250. Some intermediate inequalities require subdivision. The counts measure work and do not give a fraction of the full problem.

The [separate enumeration](orbits.py) works directly from the comparison tags and imports no verifier. It recovers the 688 representatives from [10,368 combinations](orbits.txt) after fixing the third of 126 and the ninth of 270. It checks which prefixes each comparison addresses and expands the final masks over simultaneous permutations of the binary coordinates. In particular it checks all 165,888 choices in D and F at this stage.

The first two commands check the archived records and this enumeration. For recalculation, prepare [Note 25](../case375/README.md#replay) and the [December 27 update](../choice389/README.md#replay), and set `NOTE25` and `UPDATE` to the two absolute directory paths. Use Python with assertions enabled, NumPy and the two compiled evaluators. From the repository root run

~~~sh
python3 -B patterns/chain111Q/replay.py | diff -u patterns/chain111Q/check.txt -
python3 -B patterns/chain111Q/orbits.py | diff -u patterns/chain111Q/orbits.txt -
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC patterns/pairedFast/grouped.cpp -o patterns/pairedFast/grouped.so
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC patterns/loss0100/fast.cpp -o patterns/loss0100/prices5.so
python3 -Bu patterns/chain111Q/replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~

The full run checks 701 transcript outputs byte for byte, including the two integer pricing modes, geometric audits and additional calculations. For just the final three tables use `--only single280Q`. The [last replay](../single280Q/replay.py) checks all 27,648 raw placements of its two tables and the five possibilities for the digit of 280 at each of the 64 placements left before normalization.

The two pricing modes share the geometric inputs and high-stage estimates. The earlier word, geometry, private-point and witness lemmas have their own verifiers in the linked directories. The driver neither rederives those lemmas nor certifies the external estimates. No GPU calculation or floating-point optimization is a premise of the proof.
