# Agreement of 70 and 210 modulo 5 in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Consider a finite covering of the integers by single residue classes $a_m\bmod m$ with distinct moduli $m=p-1$, where $p\ge5$ is prime. Assume the [twelve-pair frame in case 389](../trim88/README.md#conditional-theorem) and [the external numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../halve70/README.md#eight-comparisons-per-geometry), so 40, 60 and 100 use the half opposite to 28. Let $R_0$ and $R_1$ be the progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 in $R_1$.

Then

```math
a_{70}\equiv a_{210}\pmod5,\qquad
a_{70}\not\equiv a_{210}\pmod7.
```

There is no assumption on the sizes of either witness set or on the locations of 88, 112, 240, 270, 336, 352 or 420. The theorem leaves the common-digit case open. It is a conditional reduction for a subfamily of Erdős problem 273.

## Proof

Suppose the two digits modulo 5 are distinct. By [the first witness in quarter 1](../allLeft/README.md#conditional-theorem) and [the row and lift test](../liftR1/README.md#private-columns-in-the-progression-of-30), the digits at 10, 30, 40 and 60 are distinct, while 100 and 150 use distinct lifts modulo 25 of the fifth digit $F$. Name each of the other digits by the modulus giving it. The [private point of 70 in the progression of 30](../both70/README.md) excludes digits 10 and 30 for 70. Thus 70 uses 40, 60 or $F$.

Use [the placement of 126](../union126/README.md), [250](../union250/README.md), [270, 280 and 420](../unionOdd/README.md), [198](../union198/README.md), [330, 378 and 396](../unionThree/README.md) and [the simultaneous placements](../batchDistinctV/README.md). In particular 240 and 270 are odd and have private points. Neither can lie in the odd progression covered by 6. Each is therefore in $R_0$ or $R_1$. By [the quarter theorem](../quarterDistinctV/README.md), 88 cannot occupy quarter 1 and occupies quarter 3 if 270 lies in $R_1$.

The following implications all retain the supposition of distinct digits. The counts in the last two columns concern the new comparisons only. A regional test is a summand of a weighted inequality.

| Step | Necessary conclusion | Comparisons | Regional tests |
|---|---|---:|---:|
| [Lift bound in region 1](../n5V/README.md) | If 270 lies in $R_1$, 70 avoids $F$. | 2 | 292 |
| [Lift bound in region 0](../n5LeftV/README.md) | The same holds with 270 in $R_0$. | 7 | 980 |
| [The union in quarter 1](../cut40V/README.md) | Neither 70 nor 210 uses digit 40. Hence 70 uses digit 60. | 6 | 703 |
| [The ninth of 270 in region 1](../finishDistinctV/README.md) | 270 lies in $R_0$. | 16 | 2100 |
| [Two remaining exclusions at 270](../leftDigitsV/README.md) | 270 uses digit 40. | 9 | 1255 |
| [Even quarters of 88](../even88V/README.md) | 88 occupies quarter 3. | 10 | 1289 |
| [Position of 352](../even88V/three.md) | 352 occurs in the same quarter. | 1 | 101 |
| [Eighths of 240 in region 1](../distinct240V/README.md) | 240 cannot lie in $R_1$. | 6 | 860 |
| [Eighths and digits of 240 in region 0](../cut240V/README.md) | 240 cannot lie in $R_0$. | 14 | 2315 |
| **Total** | **Both possible regions of 240 are excluded.** | **71** | **9895** |

This contradiction proves agreement modulo 5. The [private point of 210](../near0100/README.md#consequences-at-210) rules out agreement modulo 7 as well, since both classes are odd and $70\mid210$.

The conclusions inside the table, including the digit at 60 for 70, are internal to the contradiction. By [the quarter-1 witness without the supposition](../locate270T/quarter.md) and [the private point of 70 in region 0](../both70/README.md), the common digit must belong to the three digits 40, 60 and $F$. The agreement also gives [new restrictions by reassigning 42, 210 and 420](exchange.md). In particular the [separate reduction at 210](../singleLiftV/README.md) is unnecessary for the contradiction. When using [the bound for 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), the region 0 comparisons import only that inequality with their own physical counts. They use no placement deduced by assuming 270 lies in region 1.

## Reproduction

The [summary](check.txt) gives the minimum normalized floor of each step in units of $10^{-15}$. Each step is positive in both integer evaluators. The smallest floors occur in `F00` of the fifth step, with 826043533 and 826043536 respectively. The different rounding orders need not give identical floors.

The first command checks the recorded totals and positive floors. The second runs the new comparisons, audits and additional direct calculations in separate processes, checking 33 transcripts byte for byte. It uses [the external files and compiled evaluators](../batchDistinctV/README.md#verification). Earlier premises have their own verifiers in the linked directories. The replay does not establish the external estimates.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~

The stored integer weights suffice for verification. The exploratory linear programs suggested the weights. Their floating point margins are not used in the proof.

## Counting private residues

The common digit also gives [a bound in the progression of 42](columns.md). The seven indicated classes there have at least $13+6a$ private residues modulo 25200, where $a$ counts absences among the seventeen labels in $S$. The proof uses the freedom to insert absent classes one at a time and the survival of at least two witnessing quarters.

## Following the common digit

The [next fifteen comparisons](../leftCommon40V/README.md) exclude the digit of 40. They leave the digit of 60 and the digit $F$ of 100 and 150. The [exposure argument](../leftCommon40V/free.md) applies to both. For $G=F$, [eight comparisons place 270 in a large region](../exteriorFV/README.md) and [six exclude its agreement with 100 in region 1](../ninthFV/README.md). These last fourteen comparisons use the same common-digit hypothesis and do not require each other's conclusion.

When 270 also has digit $F$, [two further comparisons](../left250FV/README.md) exclude quarter 1 of 88 by separating the positions of 250.

The [extended table](extended.txt) counts these 102 comparisons and their 14,276 regional tests with multiplicity. It excludes the separate checks of the exposure bound that reuse the same 102 tests from `massV`. The extended replay checks those too, for 62 transcripts in total. The [inconclusive search at 60](../pilot60V/README.md) is separate.

~~~sh
python3 -B replay.py --extended | diff -u extended.txt -
python3 -B replay.py --extended --full "$NOTE25" "$UPDATE" --parallel 4
~~~
