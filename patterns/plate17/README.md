# Seventeen residues in the isolated reassignment and witness tests

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Consider the [ten-class exposure](../exposedV/README.md) with 270 on the side of 30. Here is a finite model attaining **17 residues** under reassignment of those ten labels in the progression of 42, even when the four [second witness tests](../liftR1/README.md#two-tests-on-the-same-grid) and the private points specified below are required after every reassignment. These conditions alone cannot raise 17 to 18.

This model allows a freely specified background in one progression. It supplies **no covering system for the integers**. It does not impose the first test in the other progression, the small regions, the actual high labels or their budgets. It does not test reassignments of the fixed labels.

## Local set

Take $R_1=3\bmod 6$, with the half $H=1\bmod4$ of 28. An odd quarter $q$ means $1+2q\bmod8$. Use the moving moduli
```math
42,\ 66,\ 126,\ 198,\ 210,\ 330,\ 336,\ 378,\ 396,\ 462.
```
Their least common multiple is $L=166320$. Use the following fixed residues for the local data.

| Modulus | 10 | 22 | 28 | 40 | 70 | 88 | 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Residue | 5 | 21 | 9 | 11 | 17 | 55 | 79 |

| Modulus | 112 | 250 | 280 | 672 | 1008 | 2016 |
|---|---:|---:|---:|---:|---:|---:|
| Residue | 29 | 149 | 221 | 117 | 921 | 657 |

These give the half and quarter choices of orientation `111`, using 2 for the common digit modulo 5 of 60, 70 and 210. The combined period is $M=8316000=50L$. Specify the seventeen residues of $F\bmod L$ in order as follows.

~~~text
 21441   75747  148533  127239
 22737  140547  140757  122487
 84249  161613
 31881   83373  116121    1293  105321  156813   23241
~~~

Inside $R_1$ take the set to be covered to be the union of the fixed classes and all lifts of $F$. Its complement in $R_1$ is the background, regarded as covered already. No claim is made that the background is a union of classes from the problem.

Every member of $F$ has a lift missed by all fixed classes. Their counts, in [the transcript](check.txt), are 50 for all but two members, with 38 and 48 for the exceptions. Every moving label divides $L$. Consequently an assignment of the ten labels in this progression covers the instance exactly when it covers $F$.

## All assignments

The [enumeration](check.py) uses a subset of $F$ as its state. For the next modulus it tries each residue meeting $F$ and also an empty intersection, then removes all points hit by that choice. At a state it may stop if even the sum of the largest individual numbers of remaining points hit by the unused labels falls short of the number still to cover. No successful assignment uses an empty choice.

The only successes place 42 over the first four residues, 210 over the next four and 126 over the next two. The other seven labels take the final seven residues in any order. This gives exactly $7!=5040$ assignments. Each moving label has a private lift of every residue in its block. In particular none of 198, 330 and 396 can also hit a private residue required by 42 or 210. Every position available to 336 is in $H$. The digit of 210 modulo 5 is 2 throughout.

For a separate check, [the block enumeration](packing.py) starts from the integers in the displayed list. Assign each member of $F$ to one label covering it. The resulting disjoint blocks of size at least two must save at least seven positions relative to using one position per residue. A block of size $j$ saves $j-1$. The enumeration tries all subsets of each congruence class of size at least two, at most one block per modulus. Exactly one selection saves seven and none saves more. The [counts by saving](packing.txt) give the same three blocks. Each of the remaining seven labels hits only its assigned residue in every permutation.

## Witnesses

For each $q=0,1,2,3$ use the fibre
```math
x\equiv1+2q\pmod{32},\qquad x\equiv3+3v_q\pmod{27},
\qquad (v_0,v_1,v_2,v_3)=(0,3,1,4).
```
The active grid labels are 10, 42, 70 and 210 in every quarter, and additionally 28 in quarters 0 and 2, 100 in quarters 1 and 3, 40 in quarter 1 and 280 in quarter 2. This list and all the grid positions on each fibre are the same in every assignment.

The [grid calculation](grid.py) removes the fixed non-grid classes and projects the remaining points of the local set on that fibre to pairs modulo 25 and 7. Removing also every digit from 3 to 9 modulo 11 leaves the same projection. These digits include all possible moving non-grid classes, so the resulting board is exact for every assignment. An [independent calculation](packing.py) instead removes the union of the actual possible non-grid classes.

Let $(r,t,l,k)$ count the active rows, columns, lifts and cells. For each choice of $r$ rows, $t$ columns and $l$ lifts remove their union and count the remaining distinct pairs modulo 5 and 7. Smaller choices can only leave more. Here are all four minima.

| Quarter | Board size | $(r,t,l,k)$ | Choices | Minimum |
|---:|---:|---|---:|---:|
| 0 | 70 | (1,2,0,2) | 105 | 2 |
| 1 | 92 | (2,1,1,2) | 1750 | 2 |
| 2 | 75 | (1,2,0,3) | 105 | 3 |
| 3 | 56 | (1,1,1,2) | 875 | 2 |

Thus all four second tests hold. The [grid transcript](grid.txt) counts private pairs on the same fibres for each active grid label, including 70 in every quarter, 28 in both quarters of its half and 280 in its quarter. For each fixed label it gives a point that stays private under every one of the 5,040 assignments.

## Verification

Run the following with assertions enabled in this directory. The scripts use only Python's standard library.

~~~sh
for test in check grid packing
do
    python3 -B "$test.py" | diff -u "$test.txt" -
done
~~~
