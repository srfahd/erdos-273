# Four witnessing quarters for 150 in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Use orientation `111`, so 40, 60 and 100 are on the half opposite to 28.

**The first [witness set](../liftR1/README.md#two-tests-on-the-same-grid) $A$ contains all four odd quarters. In particular 150 has a private point in each odd residue modulo 8.** A private point is an integer covered by just one of the classes.

## Proof

A first witness is a fibre, obtained by fixing the binary and ternary coordinates, on which the active low labels of types 5, 7, 25 and 35 cannot cover the remaining grid with one fewer lift modulo 25. Thus 150 has a private point on such a fibre. If it did not, the actual positions of the other labels would suffice.

Suppose $A$ misses a quarter. By the [three-quarter theorem](../closeCross/README.md) it misses exactly one, and by the [full-set alternative](../oneFull/README.md) the second witness set $B$ contains all four. Quarter 1 of 40 is [already known to belong to $A$](../locate270T/README.md). Exchanging the two quarters of the half of 28 simultaneously on all labels gives the two remaining representatives `012` and `013`.

Apply [the simultaneous placement theorem](../proper111/README.md). In particular 270 is present in $R_0$ or $R_1$. The [position of 180](../position180V/README.md), the [quarter of 88](../quarter88V/README.md) and the [positions of 240 and 336](../frontier64V/README.md) leave a projection with 48 representatives. The split below treats entire families including their unspecified finer positions.

| Region of 270 | Representatives | Proof | Comparisons |
|---|---:|---|---:|
| $R_1$ with 42 | 12 | [Sixteenths of 352 and the quarter of 280](../close270V/README.md) | 6 |
| $R_0$ with 30 | 36 | [Joint positions of 112, 336 and 352](../leftJointV/README.md) | 168 |

Both regions are impossible. This proves the theorem without any initial restriction on $B$ or on the digits of 70 and 210 at 5.

The result still allows the full first witness set with $2\le |B|\le4$. It does not exclude geometry `555T`, the row (10,6), or the existence of a covering in [Erdős problem 273](https://www.erdosproblems.com/273).

## Batch check

The [placement calculation](product.py) links each choice in the second row to a positive comparison. It keeps the original choices on six axes, with 32 transformed residues plus absence for 352. The 48 triples of missing quarter and eighths of 112 and 336 split into three blocks of 16 by the normalized domain and eighth of 112. Each block contains
```math
16\cdot 33\cdot 2\cdot 2\cdot (9\cdot 3)\cdot(3^3\cdot 9)=13\,856\,832
```
placements. The two factors of two encode the digit case of 270 and the half of 396. The last two factors record the ninth of 270 and third of 180 in the first region, and the thirds of 126, 198 and 396 and ninth of 378 in the second.

A tag accepts a placement if all six axis tests pass. Each tag therefore describes a Cartesian product in its block. We compare the product of its six sizes to its count as the first matching tag and check that no placement is left. This proves disjointness and exhaustion for this projection. See [the totals](product.txt) and [the individual counts](screen.txt). The separate [orbit calculation](../leftJointV/reviewLeftAssumptions.py) checks transport to the actual ternary representatives used inside each comparison.

Use the [backend requirements](../batch111/computing.md#quick-start) and one of these commands in this directory.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host
sh run.sh cuda --repeat 7
~~~

For these 41,570,496 placements the sums of per-block median evaluation times on an M2 Max over seven repeats were 0.302 s on CPU bitsets and 0.080 s on Metal. CPU, Metal and the host build of the CUDA source agreed on every assignment. This measures the assignment step with known comparisons. It excludes compilation, validation, weight search and exact arithmetic. The default CUDA device build targets the RTX 4090 and remains untested on NVIDIA hardware. No command rents hardware.

## Reproduction

The [summary](check.txt) covers the last two branches, with 174 positive comparisons and 21,950 regional tests counting multiplicity. For the input directories and library builds follow [the earlier instructions](../oneFull/README.md#running-the-22-tables-together). With assertions enabled, run in this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
sh run.sh cpu
~~~

The full run reproduces ten transcripts including the placement counts. The arithmetic modes share some code. Earlier steps have separate replays for [the proper-set placements](../proper111/README.md#reproduction), [180](../position180V/README.md#reproduction), [88](../quarter88V/README.md#reproduction) and [240 and 336](../frontier64V/README.md#reproduction).
