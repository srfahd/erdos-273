# Excluding 111-023-0123 by the two possible regions of 270

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Use [orientation `111`](../even210/README.md#physical-lengths). Of the four odd quarters modulo 8, quarters 0 and 2 form the half $H_0$ of 28. Quarters 1 and 3 form the half $H_1$ of 60 and 100. Quarter 1 contains 40.

**The two sets of witnessing quarters cannot be**
```math
A=\lbrace0,2,3\rbrace,\qquad B=\lbrace0,1,2,3\rbrace .
```
Consequently **every cover under the preceding hypotheses has a first witness in quarter 1**. The [proof of the corollary](quarter.md) gives a lower bound of fourteen private pairs on a single fibre. The conclusion leaves other witness sets possible and does not settle [Erdős #273](https://www.erdosproblems.com/273).

## What the sets mean

Fix all binary and ternary coordinates of the cover. For each such fibre keep the labels outside the four low types fixed and allow the active labels of types 5, 7, 25 and 35 to cover rows, columns, lifts and cells on the grid modulo 25 and 7. A quarter belongs to $A$ if on some fibre in $R_0$ this is impossible with one fewer lift. A quarter belongs to $B$ if on some fibre in $R_1$ it is impossible with one fewer cell. These are [the two exact tests](../liftR1/README.md#two-tests-on-the-same-grid).

Suppose the displayed sets occur. On every fibre of quarter 1 in $R_0$ we may omit 150 using the failing choices of the first test. These choices may move 70. One must justify separately any simultaneous omission of 70. In $R_1$ retain 210 throughout. The [earlier alternatives](../joint023/README.md#theorem-for-the-specified-witness-sets) and [thirds comparison](../thirds023/README.md) force 270 into one of the two regions. The five **digits**, meaning residues modulo 5, of 10, 30, 40, 60 and 100 are distinct. Below we name these digits by their moduli.

## Proof by regions

### With 270 in the progression of 42

By [the earlier comparison](../thirds023/README.md#conditional-result), 270 uses digit 30, and 180 is on $H_0$ in $R_0$. The two pairs of classes (126,378) and (198,396) each agree modulo 9. Also 60 and 70 [agree modulo 5](../other100T/README.md#consequence-for-the-common-digit).

1. The [exclusion of the second region for 240](../right240T/README.md) together with [the first-region calculation](../omit240T/README.md) forces 240 into quarter 3 of $R_0$.
2. The [comparison of the eighths of 112 and 336](../half336T/README.md) forces 336 onto $H_0$ in $R_1$.
3. In $R_0$ remove 70 on quarter 3 where 60 covers it, leaving it available on quarter 1. Keeping the positions of 240 and 180 and the two coincidences modulo 9, [seventeen comparisons](../finish240T/README.md) give a contradiction. This excludes the entire second region for 270.

### With 270 in the progression of 30

The [earlier comparison](../thirds023/README.md#conditional-result) still gives the half of 112 and 280, the regions of 378 and 396, the parity of 240 and the exclusion of 180 on $H_1$ in $R_0$. We now derive the required coincidences independently for this region.

1. [180 cannot occupy the other region on the half of 28](../leftOpp180T/README.md). The digits of [270](../left60T/README.md) and [150](../joint023/README.md#theorem-for-the-specified-witness-sets) belong to $\lbrace40,100\rbrace$, and [at least one is 100](../left40T/README.md).
2. Both [462](../left462T/README.md) and [336](../left336T/README.md) lie in $R_1$. If 240 is in $R_0$ on $H_1$, it [cannot occupy quarter 1](../left240T/README.md) and [must use digit 40](../leftDigit240T/README.md).
3. [70 and 210 use digit 60](../digit70T/README.md), so 70 can again be omitted in quarter 3 of $R_0$. Also [336 lies on the half of 28](../opp336T/README.md). Of the [three possible region and half pairs](../half420T/README.md) for 420, the pairs `00` and `11` [require digit 60](../join420T/README.md). We leave its digit free in `10`.
4. [198 and 396 agree modulo 9 and differ modulo 11](../leftUnionT/README.md). To exclude disjoint thirds the proof [combines the two ternary supports](../union198T/README.md#combining-disjoint-ternary-supports) on tests in the relevant half. Next [126 and 378 agree modulo 9 and differ modulo 7](../left126T/README.md).
5. On $H_1$ in $R_0$ a placement of 240 would [force digit 100 at 150](../match240T/README.md) and is then [impossible](../third240T/README.md). Marking 280 in the same quarter of **both** regions [excludes the whole of the other region for 240](../region240T/README.md). Independently [280 also uses digit 60](../join280T/README.md).
6. Now 240 is on $H_0$ in $R_0$. Its [private point](../spot240/README.md) rules out digits 10 and 30. The [double coincidence with 100](../double100T/README.md) is impossible for 150 and 270. When 270 has digit 40, [240 must have digit 60](../meet240T/README.md).

Thus only the following ordered triples of digits remain.

| 150 | 270 | 240 |
|---:|---:|---:|
|40|100|40|
|40|100|100|
|40|100|60|
|100|40|60|

The [final partition](../pure40T/README.md) normalizes 240 to eighth zero and 270 to ninth zero. The first normalization consumes the interchange of quarters 0 and 2. Hence **all four quarters of 88** and both even quarters of 280 must be allowed. The partition keeps the region and half of 420 where needed. Where 150 takes digit 40 its trace on quarter 1 is covered by 40 itself. We can then omit 70 throughout $H_1$ in $R_0$ using 60, without changing any digit. Where 270 takes digit 40, the coincident rows on the intersection of its ninth with quarter 1 allow us to retain the original lift of 150 there.

The [grouped prices](../columns280T/README.md) and [physical bounds](../events280T/README.md) account for two or three columns with a common digit. In particular a shorter list of marks in the physical bound need not discard the longer group in the mixed comparison. The 99 positive comparisons cover 82,944 tuples with the ninth of 270 already fixed in region 0. This excludes all four triples, completing the proof.

## Reproduction

The [driver](replay.py) covers the 22 new tables above. The [summary](check.txt) records 449 comparisons and 47,208 regional tests per arithmetic mode, including 9,892 grouped tests. Counts include repeated tests. The default run checks positivity, arithmetic of the transcript totals, agreement of case names and counts between modes and the final status of each audit. Use `--full` to recompute the 66 transcripts from the weights and external inputs.

Follow the [build and input instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled. Then run from this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
python3 -B ../columns280T/audit.py "$NOTE25" "$UPDATE" --signed | diff -u ../columns280T/audit.txt -
python3 -B quarter.py | diff -u quarter.txt -
~~~

The [earlier placements](../joint023/README.md#reproduction) and [previous tables for the two regions](../thirds023/README.md#reproduction) have separate drivers. None of these runs proves the external high-stage hypotheses.
