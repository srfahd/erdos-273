# An odd class at 88 is necessary for the twelve pairs represented by (10,6)

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Later result.** The [exclusion of `0100000`](../more198Z/README.md#exclusion-of-0100000) leaves just `0100100` and `0101100` in this family. Counts below describe the intermediate stage.

## Conditional theorem

Consider a finite covering of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Write $a_m$ for the residue at $m$. Assume the [numerical and high-stage hypotheses of Sergio Pérez](../high389/README.md) and the [preceding reductions in case 389](../trim88/README.md#conditional-theorem). In original coordinates let

$$
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
$$

Assume one of the following twelve pairs.

| $a_{36}$ | Allowed $a_{72}$ |
|---:|---|
| 10 | 6, 22, 30, 70 |
| 22 | 6, 30, 46, 70 |
| 34 | 6, 22, 30, 46 |

**Then 88 occurs with an odd residue and has a private point**, an integer covered by that class alone. In particular its digit modulo 11 differs from that of 22, since [22 occurs with an odd residue](../loss0100/README.md) and divides 88.

The remaining words for this family are `0100000`, `0100100` and `0101100`. This is a restriction within a family of the external reduction. It does not settle Erdős problem 273.

## Proof

Suppose 88 is absent or even. Use the [seven-symbol convention](../trim88/README.md#sixteen-exclusions) for 30, 42, 22, 60, 66, 70 and 88. In particular the last symbol is 3 for an even 88, and absence allows that nominal choice. The [six words](../force66/audit.txt), followed by the exclusions of [`0101000`](../last378/README.md) and [`0101103`](../quarters1103/README.md), leave only `0100103` with this last symbol. All four words have third symbol 0. An absent 22 could be given symbol 3, so 22 occurs and its original residue is odd.

Let $R_0,R_1$ be the progressions modulo 6 of 30 and 42 respectively. The [placement reduction](../thirds0103/status.md#what-is-forced-in-all-35-geometries) puts 150 in $R_0$, 210 in $R_1$ and 250 on the original odd parity. This is `F1`. The [six-coordinate partition](../thirds0103/status.md#counting-the-remaining-assignments) leaves nine tuples out of 2,048. The tuples record 108, 162, 486, 96, 192 and 256. The remaining argument applies on every one.

### Four binary triples

Write a bit for each of 40, 60 and 100, in that order. A bit is 0 for agreement with 28 modulo 4 and 1 for disagreement. The [restriction on 60](../allT/README.md) forbids two initial zeros. The [disjunction modulo 4](../end1110Y/README.md) forbids simultaneous ones in positions one and three. The latter exclusion uses, in particular, [the joint calculation for 250, 400, 600 and 750](../leaves600Y/README.md) and [the final two cases at 180](../finishESL/README.md).

The resulting triples are `010`, `011`, `100` and `110`. By [the location theorem](../loc198F/README.md), 270 is in $R_0$ and 198 in $R_1$. This adds the suffix `0Y`. There are now 36 assignments.

### Final exclusions

1. [The case `1000Y`](../end100F/README.md) is impossible on all nine tuples. This leaves 60 in the half opposite 28. No location restriction on 330, 378 or 396 is used here.
2. [330 is in region 1](../loc330F/README.md). With this restriction and the preceding step, [378](../loc378F/README.md) and then [396](../loc396F/README.md) are forced into that same region. These comparisons leave both halves at 112 available when 40 agrees with 28.
3. In `0100Y` and `0110Y`, normalize the quarter of 40 to zero on the transformed large parity $x=2q$. The [quarter comparison](../quarter112F/README.md) excludes quarters 0, 1 and 3 of 112. The [remaining quarter](../last112F/README.md) is excluded by retaining the third of 198 and the ninth of 378 together. This eliminates 18 assignments.
4. In `1100Y` [the last comparison](../end110F/README.md) separates the parities of 352. Four tuples use the ordinary excess at 270. The other five use either a repeated digit or child in the quarter of 40, or the two possible locations of the common digit of 70 and 210. This eliminates the last nine assignments.

Steps 3 and 4 use opposite hypotheses about 40 and are independent of each other. In particular neither uses a restriction on 40 derived by the other. The contradiction proves that 88 must occur with an odd residue. Removing a redundant class at 88 would preserve the frame and the prescribed pair and give the forbidden case of absence. This proves the private-point assertion.

## Consequences for private points

The following statements refer to the original coordinates and need no hypothesis on the parity of 88. Write $P_m$ for the private points of $m$.

### When the classes at 66 and 88 agree modulo 22

Write $B$ for their common projection. Then **$P_{22}$ meets both $R_0$ and $R_1$ and occupies at least two residues modulo 88**. If 60 is in $R_1$, the two residues can be found in $R_1$ itself.

Indeed, [22](../loss0100/README.md) and [66](../force66/README.md) have odd residues and private points. The old class at 22 is disjoint from $B$. All private points of 88 lie in the large progression opposite 66, since 66 covers the other part of 88 and 6 covers the third odd progression. Move 22 to $B$ to cover the old 66 and 88. The only other points requiring protection are in $P_{22}$, which can occur only in the two indicated progressions since 6 covers the third odd progression.

* If just one progression meets $P_{22}$, place 66 on the intersection of that progression with the old class of 22. This is a single class modulo 66. Omitting 88 contradicts the theorem.
* If just one residue modulo 88 meets $P_{22}$, place 88 there and omit 66, contradicting [necessity of 66](../force66/README.md).
* Suppose 60 is in $R_1$. If $P_{22}$ in $R_1$ is contained in a single residue modulo 88, put 88 there and 66 on the intersection of the old class of 22 with $R_0$. This contradicts [the required location of 66](../last378/README.md).

Consequently $P_{22},P_{66},P_{88}$ together meet at least four residues modulo 88 in the common-projection case. Two come from $P_{22}$, one is $a_{88}$ and a private point of 66 is in $B$ but outside $a_{88}$ modulo 88. With distinct projections of 66 and 88, at least three residues are required.

### Two larger multiples of 88

Take $m=352$ or $m=616$. If its class is absent or has an even residue, **$P_{88}$ occupies at least two residues modulo $m$**. Both moduli are admissible since 353 and 617 are prime. To prove the assertion, suppose a single residue contains all these private points and put $m$ on it. If the old $m$ was absent, omit 88. If it was even, move 88 to its old projection. The old $m$ was disjoint from 88, so the other points of the old 88 are still covered. Both possibilities contradict the theorem.

If both are absent or all those present have the same even projection modulo 88, no single residue modulo 352 together with one modulo 616 covers $P_{88}$. The same replacement with both moduli would again contradict the theorem. In particular $P_{88}$ then occupies at least three residues modulo 2464, the least common multiple of 352 and 616. Two residues could be covered by taking the projection of one modulo 352 and of the other modulo 616. If there are exactly three, their projections must be pairwise distinct at both moduli by the same argument. All these exchanges preserve the frame and the prescribed pair.

## Two counts and reproduction

The [normalized count](../thirds0103/remaining.txt) records one quarter representative for 40 within each half. The final counts are 576, 36, 27, 9 and 0. They refer to the same fixed coordinates. The [independent index audit](audit.py) starts after the reduction to nine tuples and before normalizing the quarter of 40. It uses the two earlier binary restrictions as inputs and checks the partition induced by the subsequent transcripts.

| Nominal choice | Multiplicity |
|---|---:|
| Tuple | 9 |
| Quarter of 40 | 4 |
| Halves of 60 and 100 | 4 |
| Address of 112 modulo 8 | 8 |
| Regions of 198 and 270 | 16 |
| Parities of 352 and 448 | 4 |

The product is [73,728, with no uncovered index](audit.txt). The index check concerns coverage of the case partition. The linked mathematical arguments and exact comparisons prove the exclusions. A missing label may be assigned nominally wherever its necessity has not already been established.

A separate [check on 125 points](digits110.py) tests the overlap credits in step 4. Normalize the digits of 10, 30, 40 and 70 to 0, 1, 2 and 3. Vary the digits of 60 and 270, the child of 150 and the leaf of 250. Of [78,125 choices](digits110.txt), 71,875 have the overlap H. In each of J and G, 2,500 allow the full 200 thousandths in quarter 1 including the ordinary 48, and 625 use the additional 40 in quarter 3.

Use the [external inputs and reproduction commands](../thirds0103/status.md#reproduction). After reproducing the components, run `python3 -Bu audit.py` and `python3 -Bu digits110.py` in this directory for the two index and overlap checks.
