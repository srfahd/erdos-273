# A restriction modulo 4 throughout the twelve pairs when 88 is absent or even

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Write $a_m$ for the original residue at modulus $m$. Then

$$
a_{40}\equiv a_{28}\pmod 4
\quad\text{or}\quad
a_{100}\equiv a_{28}\pmod 4.
$$

In particular, if 60 agrees with 28 modulo 4, then 40 differs and both 100 and 112 agree with 28 modulo 4. In that case 112 differs from 28 modulo 7.

## Proof

The [word and placement reduction](../thirds0103/status.md#scope) leaves `0100103` and placement `F1`. In particular [100 has an odd residue and a private point](../force100/README.md). The [nine tuples](../thirds0103/status.md#counting-the-remaining-assignments) record 108, 162, 486, 96, 192 and 256. They allow nominal destinations for missing classes. Suppose 40 and 100 both differ from 28 modulo 4.

By [the orientation argument](../loc1110Y/README.md) only `1110Y` remains. Thus 60 differs from 28 modulo 4, 270 is in the progression of 30 modulo 6 (region 0) and 198 is in that of 42 (region 1). In particular this argument has already discarded every other location of 270 and 198 under the supposition. The [binary and ternary reductions](../next180Y/README.md#reductions) give a common finite list for all nine tuples.

* At 112, 352 and 448 take ELL, ELS, ESL and ESS. Here E is the half of 28, L is the original odd parity and S the original even parity. Absence of either of the last two classes can be assigned either parity.
* At 180 take `000`, `001` or `110`. In the first two, 180 is in the half of 28 in region 0. Its third contains the ninth of 270 in the first case and misses it in the second. In the last, 180 is in the other half in region 1.
* At 750 take either region. At 336 take any of the four even octants of the transformed binary coordinate in region 1.

The following exclusions exhaust the list.

| Tuple | Exclusion |
|---|---|
| `333D`, `555D`, `551T`, `553T` | [Joint comparisons at 180, 270, 336 and 750](../next180Y/README.md) |
| `330T` | [Eight guaranteed rows per ninth in region 0](../row330Y/README.md) |
| `331T`, `335T` | [Separate prices and a reserved ninth for 810](../severalY/README.md) |
| `333T` | [ESL](../finishESL/README.md), the [other three strings](../rest333Y/README.md) and their [last cases of `001`](../last333Y/README.md) |
| `555T` | [All but ESL with `001` and 750 in region 0](../severalY/README.md) and [the final split at 810](../end555Y/README.md) |

This contradiction proves the disjunction. For the consequence concerning 60 apply [the restrictions at 40 and 112](../allT/README.md) and use the disjunction.

## Reproduction

The [index audit](coverage.py) expands the wildcards in the proofs and checks the auxiliary splits at 196, 396 and 810. For `333T-ESL` it uses the [transfer at 5](../next180Y/transfer.md) and the [separate index audit](../finishESL/README.md#index-audit) after the intermediate reductions. This gives [exactly one entry](coverage.txt) for each of $9\cdot4\cdot3\cdot2\cdot4=864$ nominal positions. These positions specify a different set of coordinates from the count that tracks 198, 270 and 420.

After [reproducing the component calculations](../thirds0103/status.md#reproduction), run `python3 -Bu coverage.py` here. The audit checks the partition. The linked mathematical arguments and exact price calculations supply the contradictions.
