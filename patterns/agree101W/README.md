# Agreement of 70 and 210 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Consider a finite covering of the integers by single residue classes $a_m\bmod m$ with distinct moduli $m=p-1$, where $p\ge5$ is prime. Assume [the twelve-pair frame of case 389](../trim88/README.md#conditional-theorem) and [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Work in word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Suppose 150 lies in $R_0$ and 210 in $R_1$. Take [orientation `101`](../halve70/README.md#eight-comparisons-per-geometry), so 60 agrees with 28 modulo 4 and 40 and 100 differ from 28 modulo 4.

**The residues of 70 and 210 agree modulo 5 and differ modulo 7.** Their common digit at 5 differs from those of 10 and 30. There is no assumption on either set of witnessing quarters.

## Proof by contradiction

Suppose first that 70 and 210 differ modulo 5.

1. Apply [the five-digit theorem](../chain101W/README.md#proof) and its cited placements. In particular 70, 270 and 280 agree modulo 5, and 270 is in $R_0$. The class of 280 agrees with 28 modulo 4. In the [transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity, write $H,K$ for the halves of even and odd $t$ respectively. Thus 28 is on $H$ and 100 on $K$. With 40 on quarter 1, the classes of 88 and 240 are on quarter 3.
2. By [the simultaneous cut at 70 and 280](../outside352W/README.md), 352 also occupies quarter 3. Once it is normalized to sixteenth 3, 240 can occupy either eighth 3 or eighth 7. Both are retained in the final calculations.
3. By [the odd placement](../unionOdd/README.md) and the private point of 420, that class lies in $R_0$ or $R_1$. If it is in $R_0$, the [two halves and column substitution](../column420W/README.md) place it on $H$ with the digit of 270. But [removing all three covered events on the ninth of 270](../left420W/README.md) then gives a contradiction.
4. Thus 420 lies in $R_1$. If it is on $K$, [the union of three distinct digits](../union420W/README.md) forces its digit to be one of those of 70 and 210. This permits [two nested events](../end420KW/README.md#nested-events) on the 5-axis. The [49 comparisons](../end420KW/README.md#the-49-comparisons) exclude $K$ under this condition.
5. The remaining half is $H$. Here the [36 comparisons](../end420HW/README.md) account for an additional condition at 7 on the event of 420, allowing [arbitrary overlaps](../end420HW/README.md#a-third-event-with-arbitrary-overlaps) with the union and with the mark of 330. No restriction on the digit of 420 from step 4 is used in this case. This excludes $H$ and completes the contradiction.

We conclude that 70 and 210 agree modulo 5. Discard all placements that used their disagreement. By [the private point of 70 in the progression of 30](../both70/README.md) this common digit differs from those of 10 and 30. By [the private point theorem for 210](../near0100/README.md#consequences-at-210), 210 has a private point. It is odd, as is 70. Agreement modulo 7 would now give agreement modulo 70, and $70\mid210$ would contradict this private point.

This argument eliminates only the distinct-digit case. The common-digit case requires separate work, and the full question of Erdős remains open in this project.

## Joint enumeration

The [independent orbit check](orbits.py) starts after the five-digit theorem with 40 on quarter 1, 126 on third 0 and 270 on ninth 0 in their respective regions. It includes the following coordinates.

* Four eighths each for 112 and 336, two quarters for 280, two eighths for 240 and 32 residues of $x$ modulo 32 for 352 give 2,048 binary choices.
* Two halves for 396, three thirds each for 198 and 396 and nine ninths for 378 give 162 choices.
* Five possible digits of 420, four digits of 210 distinct from that of 70, and two regions and two halves for 420 give 80 choices.

This gives a superset of the nominal addresses. In particular it allows the digit of 210 to equal that of 10. The script checks the permutations on each factor, multiplies the multiplicities and recovers all [112 tags from the last six blocks](orbits.txt). Three digits for 420 in the half of 28 in $R_0$ are eliminated by its private point before needing a comparison. The count 26,542,080 includes these choices. It counts projected addresses, with no claim that any extend to coverings.

## Verification

The [replay](replay.py) covers the [18 earlier comparison blocks](../chain101W/README.md#verification), the six further blocks above and the [support table](../support101W/README.md#verification) used for 352 and 400. The [counts and minimum margins](check.txt) give 318 comparisons and 48,452 regional tests per arithmetic mode counted with multiplicity, plus the 940 tests of the support calculation. The first two commands check the orbits and the recorded counts and margins. The third runs the relevant verifiers and compares 107 transcripts byte for byte. Use [the same external files and compiled evaluators](../batchDistinctV/README.md#verification), with assertions enabled.

~~~sh
python3 -B orbits.py | diff -u orbits.txt -
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~

If the [77 earlier transcripts](../chain101W/replay.py) have already been reproduced, append `--last` to the third command to run just the 30 additional checks. Earlier placement and witness lemmas have separate verifiers. These calculations are conditional on the cited external estimates. No GPU screen, linear programming solver or floating-point margin enters the proof.
