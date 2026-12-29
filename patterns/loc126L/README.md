# The location of 126 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$.

**The class at 126 must lie in $R_1$ and have a private point there.** In particular its digit modulo 7 differs from that of 42.

## Proof

Use [the placement theorem](../pin210L/README.md), so 150 also lies in $R_0$ and 250 has an odd residue. In the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256, charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150 and 210 in region 0, and 42, 60 and 66 in region 1. Suppose 126 is absent or outside $R_1$. Charge it in one of regions 0, 3 and 5, with a nominal small destination available for an absent class or one missing the free grid.

Use the [ordinary prices](../digitL/README.md#prices-before-using-the-digits) with compulsory lengths at 5 from 10, 30, 40, 60, 100, 150 and 250. No digit comparison at 70 and 210 is used. There are no additional restrictions at 180, 198, 270, 330, 352 or 396.

The [integer calculation](replay.txt) enumerates the three destinations of 126. The [rational calculation](confirm.txt) maximizes its combined charge over them. The [audit](audit.txt) covers all 6,144 nominal assignments. The 35 files give 192 checks of 1,044 regional tests and 3,897 shape records. The minimum normalized floors are 15526926025 and 15526926027 units of $10^{-15}$ in `550`. Their positivity contradicts the comparison required for a cover.

Deleting a redundant class at 126 preserves the word and the location of 210, and would yield the excluded absence. Since 42 divides 126, agreement modulo 7 within $R_1$ would make 126 redundant.

## An exchange at 42

If $a_{126}\equiv a_{70}\pmod 7$, **the private points of 42 meet at least two residues modulo 126**. Otherwise put 126 over all those private points in its one residue there, and place 42 over the old 126 by projection. These two old classes are disjoint by the theorem. Thus all their points remain covered, with unchanged word and location of 210. Now the entire trace of 70 in $R_1$ lies in the new 42. This contradicts the [private point theorem in region 1](../point70L/README.md).

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
