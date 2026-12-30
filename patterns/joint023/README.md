# The two regions of 270 in 111-023-0123

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$ and 210 lies in $R_1$. Write $a_m$ for the residue of the class at modulus $m$. A private point belongs only to that class.

In [orientation `111`](../even210/README.md#physical-lengths), quarters 0 and 2 form the half $H_0$ of 28. Quarters 1 and 3 form $H_1$, the half of 60 and 100. The class at 40 is on quarter 1. The sets $A,B$ of quarters with [grid witnesses](../liftR1/README.md#two-tests-on-the-same-grid) in the two regions record failure of a local reassignment that would save one lift or one cell respectively.

## Theorem for the whole orientation

**In `111` the five residues of 10, 30, 40, 60 and 100 are pairwise distinct modulo 5.** This does not prescribe $A,B$.

First, [the double omission](../double40/README.md) prevents 100 and 150 from both using the digit of 40 in all four orientations in which 100 and 40 agree modulo 4. In `111` agreement of 100 alone with 40 modulo 5 would imply that quarter 1 is missing from $A$. The [three-quarter theorem](../closeCross/README.md) and [full-set theorem](../oneFull/README.md) then give precisely the witness sets of the next section. Use [the proof with 270 in the first region](../cross100T/README.md) and [the proof with 270 in the second](../other100T/README.md). They rule out that agreement. The other distinctions follow from the first witness on the half of 100 and privacy of 40, as detailed in the second proof. These two proofs use only earlier placements, so the subsequent deductions using the fifth digit introduce no circularity.

## Theorem for the specified witness sets

Now assume $A=\lbrace0,2,3\rbrace$ and $B=\lbrace0,1,2,3\rbrace$. The notation `111-023-0123` includes these two assumptions.

* The classes at [270](../even270T/README.md) and [280](../even280T/README.md) occur and are odd. The class at 270 lies in one of $R_0,R_1$. Of the four possible pairs of region and half for [420](../try023/README.md), the pair $(R_0,H_1)$ [is impossible](../half420T/README.md).
* In either case 250 occurs and is odd, and 198 and 330 have private points in $R_1$. For 270 in $R_0$ these follow successively from [250](../left250T/README.md), [330](../left330T/README.md) and [198](../left198T/README.md). For 270 in $R_1$ use [the three comparisons per position](../right270T/README.md).
* [270 has a private point on the half of 28](../private270T/README.md). In $R_1$ it also has one on the opposite half. The [insertion argument](../private270T/README.md#inserting-180-or-540) forces **both 180 and 540**. In the first region those private points of 270 on $H_0$ exclude the digits of 10 and 30 by containment.
* With 270 in $R_1$, [112 and 240 are odd and 378 and 396 lie with 42](../moreRightT/README.md). Also [280 occupies the half of 28](../half280T/README.md), [336 and 462 lie with 42 and 112 has a private point there](../alsoRightT/README.md). After putting 280 in quarter zero, all four quarters of 88 must be tested. The last comparison takes simultaneous account of the thirds of 198 and the ninths of 270 and 378. There are 243 triples before symmetry.

Here are the remaining options for the digits. Each entry is a list of labels whose digit at 5 is allowed by these restrictions. There is no claim of realizability. The common digit of 70 and 210 is given by [the earlier comparison](../allLeft/README.md). It avoids the digits of 10 and 30 by [privacy at 70](../both70/README.md), and avoids 40 by the second witness in quarter 1.

| Region of 270 | Digit of 150 | Common digit of 70 and 210 | Digit of 270 |
|---|---|---|---|
| $R_0$ | 40 or 100 | 60 or 100 | 40, 60 or 100 |
| $R_1$ | 40 or 100 | 60 | 30 or 100 |

In both rows 100 and 150 [differ modulo 25](../close111/README.md) and the [first witness in quarter 3](../liftR1/README.md#private-columns-in-the-progression-of-30) excludes the rows of 10, 30 and 60 for 150. The second row uses [a bound for two lifts](../share100T/README.md), [its strengthening for 100 alone](../digit100T/README.md) and [the five distinct digits](../other100T/README.md#consequence-for-the-common-digit). Then [the empty event](../meet270T/README.md) excludes the digit of 60 for 270, and [the repeated row](../row270T/README.md) excludes that of 40. When $a_{88}\equiv a_{40}\pmod8$, [only the digit of 30 remains](../same100T/README.md) in this second row.

## Reproduction

The [summary](check.txt) covers 19 positive tables. There are 246 strictly positive comparisons, with 26,372 regional tests per arithmetic mode, including 6,318 grouped tests. The tables count uses of weights, including seven reevaluations with a new bound in `digit100T`. Some tests and some arithmetic code are shared. These counts do not measure progress through the global problem.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled. From this directory the first command checks the two sets of saved outputs and the second reevaluates all weights and runs the audits in separate processes.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The [driver](replay.py) accepts `--only` followed by directory names for a subset of the full replay. A full run compares 59 transcripts, including two for the following diagnostics. The verifiers require the external numerical inputs and do not prove their validity for arbitrary primes.

## Unresolved cases

The [five further comparisons](diagnostic.py) are inconclusive. The [fast](fast.txt) and [signed](signed.txt) computations reevaluate their [integer weights](weights.gz) separately from the positive tables.

* In $R_0$ keep quarter 3 of 88 and all three region and half choices for 420. Use [the marked comparison for 198](../left198T/README.md#proof) with 198 now in $R_1$ in the mixed prices. Leave its third and the quarter of 280 free. These three tests use no extra hypothesis about the digit of 270.
* In $R_1$ suppose 270 has the digit of 100. Use [the same calculation that excludes quarter 1](../same100T/README.md#proof) for quarters 0 and 3 of 88. Here the quarter of 280 is free and the interchange of 0 and 2 is still allowed.

A negative value certifies only that these weights do not give the needed inequality. It provides neither a cover nor an optimality certificate for any search. Both regions of 270 remain open, as do `555T`, the twelve-pair family and Erdős problem 273.
