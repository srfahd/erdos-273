# An odd class at 210 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42, respectively. **The class at 210 must lie in one of $R_0,R_1$ and have a private point.** Its residue differs from those of 10, 30, 42 and 70 modulo the respective moduli.

## Proof

Use [the placement of 150 and the discount from 100](../odd150L/README.md). Charge 10, 22, 28, 40, 70, 88 and 100 on both large regions, 30 in region 0, and 42, 60 and 66 in region 1. Charge 150 in one large region, allowing either. Leave 126, 198, 250, 270, 330 and 396 free. The compulsory lengths at 5 come from 10, 30, 40, 60 and 100 alone. In particular there is no extra discount from 150, so both choices of its region use the same test prices.

Suppose 210 is absent or even. Charge it in one small region, choosing either if it misses the free grid. Use the same [35 geometries](../loss0100/README.md#geometry) as for 150. The [integer replay](replay.txt) enumerates four destination pairs of 150 and 210. The [rational replay](confirm.txt) maximizes both charges separately after combining the weighted tests. The [audit](audit.txt) covers 8,192 nominal assignments. There are 256 checks of 35 files with 2,318 tests and 4,333 shape records. The minimum normalized margins rounded down at scale $10^{15}$ are 18263365368 and 18263365369, both in `555D`. The positive margins contradict the comparison required for a cover.

Deleting a redundant class at 210 would preserve the word and give the excluded case of absence. Its private point cannot be in the progression covered by 6. The four residue restrictions follow by divisibility.

## Consequences at 70 and 420

If 210 is in $R_0$, **70 has private points in both progressions** by the [private point theorem and transfer](../point70L/README.md). In particular 70 differs from 30 modulo 5 and from 42 modulo 7.

Suppose 210 agrees with 28 modulo 7, or it lies in $R_1$ and agrees with 60 modulo 5. **Then 420 must occur with a private point.** Indeed the agreeing class covers the entire half of 210 with its own residue modulo 4. The other half is one class modulo 420. An absent 420 could be inserted there since 421 is prime. This would give a cover of the same word with 210 redundant. Removing a redundant class at 420 before the insertion leads to the same contradiction. If 210 lies in $R_1$ and both agreements hold, then 28 and 60 agree modulo 4, since opposite halves would cover all of 210.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory. The first two commands also accept a final `--fast` with the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
