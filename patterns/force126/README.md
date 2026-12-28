# Locating 126 in 0100103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0100103`, **126 must occur in the progression of 42 modulo 6 and have a private point.** Its residue differs from the residue of 42 modulo 42.

Use the [word convention](../trim88/README.md#sixteen-exclusions) and the [restrictions at 22 and 66](../force66/README.md). In this word the residue at 22 is odd, 88 is absent or even, 30 and 60 lie in the same progression $R_0$ modulo 6, and 42 and 66 lie in the other large progression $R_1$. Combining this result with the [exclusion of `0101103`](../quarters1103/README.md) gives the same conclusion about 126 whenever 88 is absent or even.

## Proof

Suppose 126 does not occur in $R_1$. In transformed coordinates permit it to pay in any one of regions 0, 3 and 5. This also covers absence. The label remains in the list of 517 mixed labels, with its single destination chosen after combining all prices. No compulsory loss at 7 is used.

Use the [35 geometries](../loss0100/README.md#geometry) on the six decisions at 108, 162, 486, 96, 192 and 256. Apply the [joint placements and binary savings](../joint0003/README.md#joint-placements) at 100, 150 and 250 without altering any compulsory length at 5. The class at 66 now pays in region 1. The class at 88 is charged across both small regions even when absent.

| Partition of the sixteen placements | Number of geometries |
|---|---:|
| `J` | 24 |
| `N` and `S` | 4 |
| `N`, `A` and `B` | 2 |
| `N`, `A`, `C` and `F` | 5 |

The [integer calculation](replay.txt) explicitly prices all three choices for 126. The [second calculation](confirm.txt) maximizes its combined charge over these three regions. The [audit](audit.txt) covers $2048\cdot 16\cdot3=98304$ tuples. The 58 certificates contain 2,419 tests and 9,590 shape records. The minimum normalized margins in units of $10^{-15}$ are 308744914 and 308744915 in `J-331D`. All margins are positive. Thus 126 must be present in $R_1$. A redundant 126 could be deleted without changing the word or frame. Agreement with 42 modulo 42 would make the class at 126 redundant.

## Private points in the progression of 42

Let $m$ be any admissible proper multiple of 126. Delete the classes at 42, 126 and $m$, interpreting absence as an empty class. Call the uncovered integers gaps.

**For every class $A$ modulo 42 contained in $R_1$, the gaps in $R_1$ outside $A$ occupy at least two distinct residues modulo $m$.** Otherwise put 42 on $A$ and put $m$ on the sole remaining residue in $R_1$, omitting $m$ if none remains. Any gaps outside $R_1$ belong to the old class at $m$. If this class was present outside $R_1$, cover it by its containing class modulo 126. Otherwise omit 126. The new class at 42 stays in $R_1$, so the frame and the word are unchanged. This contradicts the necessity of 126 in $R_1$.

Consequently the gaps in $R_1$ either occupy at least three classes modulo 42, or occupy exactly two such classes with at least two residues modulo $m$ in each. Indeed one class cannot contain all gaps, and if exactly two classes occur we can take either for $A$.

**If $m$ is absent or outside $R_1$, the private points of 42 and those of 126 each meet at least two residues modulo $m$.** In that case the only two classes modulo 42 available to the gaps in $R_1$ are those of the old 42 and 126. These are distinct, so the gaps in each are precisely the private points of the respective class. In particular this applies to $m=378$ when 378 is absent or outside $R_1$.

The [next comparison](../force100/README.md) keeps 126 in $R_1$ and locates 100.

## Reproduction

Use the [two external directories](../choice389/README.md#replay). The first two commands accept `--fast` after the worker count for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
