# The positions of 150 and 250 when 100 is absent or even in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. If 100 is absent or has an even residue, **150 must occur in $R_0$ and 250 must occur with an odd residue**. Both classes then have private points.

## Two branches

As in the [whole-region comparison](../joint0003/README.md#the-binary-calculation), a label prime to 3 pays in both regions of its parity. A multiple of 3 pays in just one region. Missing classes and those hitting no free point can be assigned a nominal small destination. In the transformed coordinates take 10, 22, 28, 40, 70 and 88 on the two large regions, 30 and 60 in region 0, and 42 and 66 in region 1. Put 100 on the small parity and keep its full charge there. Use all [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256. Leave 126, 198, 210, 270, 330, 396 and all further labels unrestricted.

| File prefix | 150 | 250 | Lengths used on the large regions at 5 |
|---|---|---|---|
| `N` | 1, 3 or 5 | Either parity | 10, 30, 40 and 60 |
| `A` | 0 | Small parity | 10, 30, 40, 60 and 150 |

The first branch includes absence of 150. Once excluded, the second includes absence of 250. These are precisely the discounts of branches `N` and `A` in the binary calculation cited above. In particular neither 100 nor 250 supplies a compulsory length here. In `A` the class at 150 supplies $1/25$ at every physical point of region 0.

The [integer calculation](replay.txt) enumerates the displayed choices and maximizes over unrestricted labels. The [rational calculation](confirm.txt) maximizes directly over the permitted destinations of each label, after combining all test weights within a file. The [audit](audit.txt) covers $2048\cdot7=14336$ assignments. The 70 files contain 1,584 tests and 7,729 shape records, giving 448 explicit comparisons. The two minimum normalized floors are 12575337670 and 12575337671 units of $10^{-15}$, both in `A-555T`. All margins are positive, contradicting the nonpositive comparison required for a cover. Removing either 150 or 250 if redundant preserves the word and the hypothesis on 100, hence both have private points.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
