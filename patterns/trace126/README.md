# Locating 126 when 70 has no private point in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 70 has no private point in $R_0$. **Then 126 occurs in $R_1$ and has a private point there.**

## Proof

Use [the placement of 210](../near0100/README.md#consequences-at-210) in $R_1$ and [the odd residue at 100](../even100C/README.md). Take the same [whole-region charges](../trace150/README.md#proof) with 70 omitted in region 0. Leave 150, 198, 250, 270, 330 and 396 unrestricted. Use the same binary calculation with compulsory lengths at 5 from 10, 30, 40 and 60.

Suppose 126 misses $R_1$. Charge it in region 0, 3 or 5, with a nominal small destination available for absence. The [integer calculation](replay.txt) enumerates these three choices in each of the [35 geometries](../loss0100/README.md#geometry). The [rational calculation](confirm.txt) maximizes the combined charge over the choices. The [audit](audit.txt) covers all 6,144 nominal assignments. There are 192 checks of 35 files with 1,380 tests and 3,880 shape records. The two minimum normalized floors are 283944057 and 283944058 units of $10^{-15}$, both in `335B`. All margins are positive, contradicting the nonpositive comparison required for a cover. Removing 126 from $R_1$ if redundant would not change the absence of private points of 70 in $R_0$, proving the private point assertion.

## Exchanging the traces

Under this same hypothesis, project 210 onto its residue modulo 70 and put 210 on the old 70 intersected with $R_1$, as in [the location proof](../near0100/README.md#consequences-at-210). The two traces in $R_1$ are exchanged. In $R_0$ neither old class was needed, since 210 was in $R_1$ and 70 had no private point in $R_0$. Thus the absence of such a private point persists after the exchange. This operation is an involution, since intersecting the projection of 210 with $R_1$ recovers 210. In particular any restriction valid on the trace of 70 in $R_1$ under just these hypotheses, with the remaining labels fixed, applies also to the trace of 210.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
