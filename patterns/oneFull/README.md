# One of 150 and 210 needs all four quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem), including the exclusions and the external estimates used in [the six-quarter theorem](../sixQuarters/README.md#conditional-theorem). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42 modulo 6.

**One of the two classes, at 150 or at 210, has a private point in each of the four odd residues modulo 8.** The same class works in all four residues. In the normalized numbering, 28 occupies quarters 0 and 2, and 40 occupies quarter 1. A private point is an integer covered by that class alone.

More precisely, let $A,B$ be the sets of quarters admitting the [first and second grid witnesses](../liftR1/README.md#two-tests-on-the-same-grid) in $R_0,R_1$ respectively. Then

```math
\max(|A|,|B|)=4,\qquad \min(|A|,|B|)\ge 2 .
```

A witness obstructs saving one lift of a row modulo 25 in the first test or one cell modulo 5 and 7 in the second, even after reassigning the permitted low types on that fibre. A witness therefore gives a private point for the relevant class. The converse is not needed.

## Proof

Suppose both sets miss at least one quarter. By [the sum bound](../sixQuarters/README.md#conditional-theorem) they must have exactly three quarters each. Of the 16 ordered pairs of triples in each orientation, four are fixed by the simultaneous interchange of 0 and 2. The other twelve give six more representatives. This symmetry preserves the quarter of 40 and all compulsory halves. It acts on the addresses of the other classes at the same time.

1. For the representative `012/012`, [the separate exclusion](../right420/README.md) already gives a contradiction. Keep the nine other representatives in each orientation.
2. By [the location of 126](../force126T/README.md) and [the location of 378](../all378/README.md), both are in $R_1$. The [four parity tests](../allPair/README.md) force 250, 270, 280 and 420 to be odd. In particular 420 is in $R_0$ or $R_1$. The [next three placements](../allThree/README.md) put 198, 330 and 396 in $R_1$. Then [112, 240, 336 and 462 are odd](../allOdd/README.md), [270 lies with 30](../thirds270/README.md) and [336 and 462 lie with 42](../allMore/README.md).
3. The [comparisons in the progression of 42](../thirds420/README.md) exclude 420 from $R_1$. With 420 in $R_0$, the [opposite halves comparison](../other420/README.md) places it on the half of 28 and puts 88 on the other half, in quarter 1 or 3.
4. The [two quarters of 88](../odd88R0/README.md) force quarter 3 and put 198 in a different third of $R_1$ from 126. A third specifies a residue modulo 18. However, since $A$ has only three quarters, [70 and 210 agree modulo 5](../allLeft/README.md). Their common digit can be used where 210 is retained. The [comparison with a changing group](../together/README.md) now puts 198 in the **same** third as 126, a contradiction.

Thus one witness set contains every quarter. The other contains at least two by the sum bound.

## Consequences and limits

If $A$ misses any quarter then $B$ contains all four, and 70 and 210 agree modulo 5. Their digits at 7 are different, since otherwise 70 covers 210. If $B$ misses any quarter then $A$ contains all four. In orientation `111` the [first test in the quarter of 40](../liftR1/README.md#private-columns-in-the-progression-of-30) then puts 10, 30, 40 and 60 on four distinct digits modulo 5 and 100 and 150 on distinct lifts of the fifth.

This eliminates the size pair $(3,3)$. The possibilities $(2,4),(3,4),(4,2),(4,3),(4,4)$ are not excluded by this theorem. The result is conditional and local to the stated placement and orientations. It does not settle the geometry, the row or Erdős problem 273.


## Verification

Run the following command in this directory.

~~~sh
python3 -B cases.py | diff -u cases.txt -
~~~

The [case check](cases.py) reconstructs the labels of 22 comparison tables from placements and symmetries and checks positivity and test counts in the two [sets of transcripts](cases.txt). They contain 676 comparisons with 75,838 regional tests per arithmetic mode, including the earlier six-quarter bound. Positions in different intermediate tables overlap. In the last four tables, outside `012/012`, the 8,640 placements prior to symmetry really do partition as follows.

| Case | Placements | Comparisons |
|---|---:|---:|
| [420 in the progression of 42](../thirds420/README.md) | 4,320 | 124 |
| [420 with 30 on the other half from 28, or with 30 and both 88 and 420 on the half of 28](../other420/README.md) | 3,240 | 41 |
| [88 in quarter 1, or 88 in quarter 3 with coincident thirds](../odd88R0/README.md) in the remaining branch | 720 | 42 |
| [88 in quarter 3 with different thirds](../together/README.md) in the remaining branch | 360 | 28 |

The 8,640 placements count two orientations, fifteen ordered pairs of masks, two regions and two halves for 420, four quarters for 88, three thirds for 198, and two halves and three thirds for 396. The position of 378 is included inside the coefficient calculations. The [separate comparison](../right420/README.md) for `012/012` explicitly retains 280 where needed. The cases above leave its quarter free.

For the mathematical checks use each linked note's verification instructions to reevaluate the inequalities from the integer weights and [external data](../choice389/README.md#replay). The transcript check alone cannot certify them. The arithmetic modes share some code, including the paired evaluator. The [independent price control](../together/prefix.py) checks all grouped requests by splitting their supports and also integrates sample prefixes directly. The numerical and high-stage hypotheses of Pérez remain external.

### Running the 22 tables together

Use a fresh checkout and run these commands from the repository root. Build the two local libraries below before running the [replay driver](replay.py). For a full run, set `NOTE25` and `UPDATE` to the absolute paths of the [two external input directories](../choice389/README.md#replay). Prepare the [Note 25 evaluator](../case375/README.md#replay) as well, including `$NOTE25/build/paired.so` built from `joint_int.cpp` for the fast mode.

~~~sh
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC patterns/loss0100/fast.cpp -o patterns/loss0100/prices5.so
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC patterns/pairedFast/grouped.cpp -o patterns/pairedFast/grouped.so
python3 -B patterns/oneFull/replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The driver compares 76 outputs byte for byte with the stored transcripts. This includes the case partition, 22 local audits, seven physical checks, the grouped prefix check, both comparison runs per table and the split-strip check for the six-quarter bound. Without `--full` and its two paths it runs just the first 31 checks. Each script runs in its own process. This verifies the listed tables under the hypotheses of the theorem. Earlier reductions and the external estimates have their own scope and verification requirements.
