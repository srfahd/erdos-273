# Only 0100100 remains in the twelve-pair family

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the preceding reductions and external estimates of Sergio Pérez](../trim88/README.md#conditional-theorem), including the [combined high-stage bounds](../high389/README.md). Consider a finite cover of all integers by one residue class per distinct modulus $m=p-1$, with $p\ge5$ prime. Let $a_m$ denote the residue at $m$. In case 389 suppose

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2
```

and take one of the twelve pairs below.

| $a_{36}$ | Allowed $a_{72}$ |
|---:|---|
| 10 | 6, 22, 30, 70 |
| 22 | 6, 30, 46, 70 |
| 34 | 6, 22, 30, 46 |

**Then 60 must lie in the same progression modulo 6 as 30.** More precisely,

```math
a_{60}\equiv a_{30}\not\equiv a_{42}\equiv a_{66}\pmod6,\qquad
\lbrace a_{30},a_{42}\rbrace\bmod 6=\lbrace3,5\rbrace.
```

In the [word convention](../trim88/README.md#sixteen-exclusions) only `0100100` remains. This is a necessary condition in this family. It gives neither a cover with that word nor an exclusion of the whole family.

## Proof

By [the reduction to two words](../more198Z/README.md#exclusion-of-0100000), the only alternative is `0101100`. Suppose it holds. Write $R_0,R_1$ for the original progressions modulo 6 of 30 and 42, respectively. Then 60 lies in $R_1$. The [transformed regions](../routes389/README.md#proof) are numbered 0 and 1 on the large parity and 3 and 5 on the small parity. Nominal locations are used for absent labels. The six geometric labels, in order, are 108, 162, 486, 96, 192 and 256. The first five have four possible destinations, the last just two parities. The [partition into 35 geometries](../loss0100/README.md#geometry) accounts for all $4^5\cdot2=2048$ choices.

A private point of a class belongs to no other class. In this word [70 has private points in both progressions](../trace70allL/README.md), [210 has a private point in region 1](../finish210L/README.md), [150 lies with 30](../loc150allL/README.md) and [100 is odd](../odd100L/README.md). By the common-digit comparisons for [full regions](../unionPortfolio/README.md) and [regions with deleted rows](../unionLossR1/README.md), 70 and 210 agree modulo 5 and differ modulo 7. These prerequisites apply throughout the partition.

Here are the exclusions. A linked proof in each row treats the displayed geometries under the same hypotheses. The number in the middle column counts placements of the six geometric labels only.

| Geometries | Placements | Proof |
|---|---:|---|
| 555T | 1 | [Common digit with 420](../finish555T/README.md) |
| 555D | 1 | [Addresses of 112 and 88](../finish555D/README.md) |
| 553D, 553T | 2 | [Moving 486 to region 3](../near555D/README.md) |
| 333B, 335B, 553B, 555B | 96 | [Four B cases](../fourB/README.md) |
| 333O, 335O, 553O, 555O | 24 | [Four O cases](../fourO/README.md) |
| LSX | 512 | [Eight orientations](../finishX/README.md) |
| 35X, 53X | 256 | [Opposite small regions](../finishOppositeX/README.md) |
| 333T | 1 | [Reduction to R](../aheadWide/README.md), [Q0](../octQ0/README.md) and [the other positions](../end333T/README.md) |
| 333D, 335D, 335T | 3 | [Reduction to R](../ahead3/README.md) and [the seven positions](../endWide/README.md) |
| 331B, 551B, 331O, 551O | 60 | [One deleted row and restricted 96 or 192](../lostBO/README.md) |
| 00, 01, 0S, 10, 11, 1S, 330, 550, 331D, 331T, 551D, 551T | 1,092 | [The other deleted-row cases](../lostRest/README.md) |

In the last four rows the comparison uses [enlargement at the common digit](../six/events.md) and can select [one binary eighth](../octQ0/README.md#tests-at-depth-four). In 333T, the old failed trials for Q0 and Q3 in [the enlargement table](../expand333T/README.md#cases-and-exact-signs) are replaced by positive comparisons. The earlier, more restrictive [joint study of 352 and 336](../six/README.md) is not needed for this implication.

The table covers every nominal placement. Hence `0101100` is impossible, proving the theorem.

## Checks and scope

The [index](index.txt) replays the [earlier index](../finishOppositeX/index.py) and checks the remaining 20 geometries. For these 20 it uses 430 positive comparisons and 43,227 regional tests with multiplicity per arithmetic mode. These counts exclude prerequisites and the first fifteen geometries. The least floor among the 430 is 116621272 in units of $10^{-15}$ in [333T-Q22](../end333T/README.md#verification).

A [second enumeration](audit.txt) independently reconstructs the branches and checks the selected entries in both sets of tables. The scripts check coverage and recorded signs. The linked verifiers recompute the inequalities from the integer weights and external inputs. The two arithmetic modes share the underlying mathematical bounds. Neither mode certifies the external estimates themselves.

In this directory run with assertions enabled.

~~~sh
python3 -B index.py | diff -u index.txt -
python3 -B audit.py | diff -u audit.txt -
~~~
