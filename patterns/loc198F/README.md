# Locating both 198 and 270 for all nine tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42 respectively.

* **198 lies in $R_1$ and has a private point.** Its residue differs from those of 22 and 66 modulo 11.
* **270 lies in $R_0$ and has a private point.** Its residue differs from those of 10 and 30 modulo 5.

## Complete partition

Record disagreement with 28 modulo 4 by a bit at each of 40, 60 and 100. By [the condition at 60](../allT/README.md) and [the disjunction at 40 and 100](../end1110Y/README.md) the only triples are `010`, `011`, `100` and `110`. By [the comparison at 270](../small270E/README.md), 270 is necessary with a private point and lies in one of the two indicated progressions. There is no assumption on 198 at this stage.

| Triple | Excluding 198 absent or outside region 1 | Excluding 270 in region 1 |
|---|---|---|
| `010`, `011` | [Both regions of 270](../one198F/README.md) | [198 in region 1](../where270F/README.md) |
| `100` | [270 in region 0](../large100F/README.md) | [Any location of 198](../large100F/README.md) |
| `110` | [270 in region 0](../large1102/README.md) | [All choices including both parities of 352](../large1102/README.md) |

In the last two rows one first excludes region 1 for 270. This proves both locations and necessity. Deleting a redundant 198 preserves the hypotheses, so 198 has a private point. Equality of digits in any of the four asserted differences would make the smaller modulus cover the larger class completely.

The [index audit](coverage.py) partitions the 576 assignments remaining at the disjunction, also distinguishing both parities of 352 and 448. The destination of 198 or 270 ranges over 0, 1, 3 and 5, with a nominal destination allowed if the class is absent or hits no free point. The [36 surviving assignments](coverage.txt) have suffix `0Y`, signifying 270 in region 0 and 198 in region 1. The proof leaves the individual positions of 352 and 448 unrecorded in this projection.

## Private points in larger moduli

The [two-lift exchange](../allT/exchange.md#exchanging-a-class-with-two-larger-moduli) applies with **any projection outside the required region** forbidden. Indeed the hypotheses here are unchanged when moving the three classes of either row.

| Class | Allowed region | First lift | Second lift |
|---|---|---:|---:|
| 198 | 1 | 396 | 990 |
| 270 | 0 | 540 | 810 |

If the first lift is absent or outside the allowed region, private points of the class meet both halves modulo 4. If the second lift is absent or outside that region, they occupy at least two residues modulo the second lift. If both lifts are absent or all present lifts project to the same forbidden residue, at least two residues modulo the second lift occur in each half. The [argument for 270](../where270F/README.md#consequences-for-private-points) now works in all four triples.

After [reproducing the component calculations](../thirds0103/status.md#reproduction), run `python3 -Bu coverage.py` here.
