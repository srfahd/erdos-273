# Locating 150 when 70 has no private point in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 70 has no private point in $R_0$. **Then 150 occurs in one of $R_0,R_1$ and has a private point.**

## Proof

Use [the placement of 210](../near0100/README.md#consequences-at-210) in $R_1$ and [the odd residue at 100](../even100C/README.md). In the [whole-region comparison](../trace100/README.md#proof) charge 10, 22, 28, 40, 88 and 100 in both large regions. Charge 30 and 60 in region 0, and 42, 66, 70 and 210 in region 1. In region 0 all the points of 70 are covered by other labels, so use the sublist bound without 70 there. This omission affects none of the compulsory lengths at 5 from 10, 30, 40 and 60. Use the same [binary calculation](../joint0003/README.md#the-binary-calculation) with these four lengths and no others.

Suppose 150 misses both large regions. Charge it in either small region, using a nominal choice in case of absence or disjointness from the free grid. Use the [35 geometries](../loss0100/README.md#geometry) with all their original charges and no further restrictions on 126, 198, 250, 270, 330 or 396.

The [integer calculation](replay.txt) enumerates both small destinations in each geometry. The [rational calculation](confirm.txt) maximizes the combined charge of 150 over both choices. The [audit](audit.txt) covers all 4,096 nominal assignments. There are 128 checks of 35 files with 1,660 tests and 3,877 shape records. The two minimum normalized floors are 250059325248 and 250059325249 units of $10^{-15}$, both in `53X`. This contradicts the nonpositive comparison required for a cover.

If 150 is in $R_1$, it must have a private point, since deleting it there would preserve the absence of private points of 70 in $R_0$.

## A private point in region 0

Suppose 150 is in $R_0$. Delete 150 and the trace of 70 in $R_0$. **At least two residues modulo 1050 then contain gaps.** Indeed, if the gaps occupied at most one residue, it would be in $R_0$ and could be charged at most

$$
\frac{\gamma_5\gamma_7}{1050},\qquad \gamma_p=(1-\delta_p)^{-1}
$$

in each test there. This is the [single-residue bound](../lifts100/README.md#charging-the-gaps) with $1050=2\cdot3\cdot25\cdot7$, using grid mass at most $1/6$ on $R_0$. This proof does not require the admissibility of 1050.

Use the same 35 weight files as above. The [integer calculation](gap.txt) assigns the upward-rounded gap charge to the vacant slot of 150 in region 0. The [rational calculation](gapconfirm.txt) adds the gap charge after summing the remaining prices. The [audit](gapaudit.txt) covers all 2,048 nominal assignments with 64 checks. Both minimum normalized floors are 134031596645 units of $10^{-15}$ in `555D`. This proves the claim about gaps.

Every gap lies in 150 since 70 had no private point in $R_0$. A gap that is not a private point of 150 must also lie in 70. This intersection, if nonempty, occupies just one residue modulo $\operatorname{lcm}(150,70)=1050$. Thus 150 has a private point. In particular 150 differs from 10 modulo 5 and, in $R_0$, also from 30 modulo 5.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
python3 -Bu gap.py "$NOTE25" "$UPDATE" 2
python3 -Bu gapconfirm.py "$NOTE25" "$UPDATE" 2
python3 -B gapaudit.py
~~~
