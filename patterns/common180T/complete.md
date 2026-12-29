# Two of the nine tuples remain for the orientation 1010Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use original residues. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Suppose that

* 40 and 100 differ from 28 modulo 4,
* 60 agrees with 28 modulo 4,
* the class of 270 lies in $R_0$.

Then **256 is even and 486 lies in the same region modulo 6 as 108 and 162**. Both 256 and 486 have private points. The only possible tuples in the [six-coordinate count](../thirds0103/status.md#counting-the-remaining-assignments) are **`333T` and `555T`**.

Equivalently, if 40 and 100 are opposite 28 and 60 agrees with 28 modulo 4, then either an odd 256 or a placement of 486 away from 108 forces 270 into $R_1$. This last assertion includes absence of 486.

## Exhaustion

The [orientation theorem](../allT/README.md#conditional-theorem) puts 270 in $R_0$ or $R_1$. A placement in $R_0$ forces 198 into $R_1$. This gives the key `1010Y`. The [D comparison](../pure576/oct400.md) excludes `333D` and `555D`, leaving exactly the seven T tuples. In particular [256 is necessary](../private256/README.md) and even.

For the T tuples write $x=2q$ in transformed coordinates with even $q$ at 28. Split by the [nine possible positions of 180](../third180/README.md#the-nine-positions). Each step below retains the original domains for 432 and 576. No assumed position of 240 or 420 is needed.

| Position | Meaning | Exclusion |
|---|---|---|
| `300` | Small parity or absent | [All seven](../where180T/README.md) |
| `100`, `101` | $R_1$, even $q$ | [All seven](../where180T/README.md) |
| `110`, `111` | $R_1$, odd $q$ | [At least the five in the table below](../where180T/README.md) |
| `000`, `010` | $R_0$, agreement with 270 modulo 9 | [All seven](../inside180T/README.md) |
| `001` | $R_0$, disagreement modulo 9, even $q$ | [All seven](../outside180T/README.md) |
| `011` | $R_0$, disagreement modulo 9, odd $q$ | [All seven except the common digit](../outside180T/README.md), then [the five below on that digit](README.md) |

Here the common digit means that 180 and 270 both agree with 70 and 210 modulo 5. The following table records the size of the **last** step. The first three comparisons give a total of 162, 272 and 172 strict inequalities respectively before that last step.

| Tuple | Last comparisons | Minimum in units of $10^{-15}$ |
|---|---:|---:|
| `330T` | 16 | 11,999,475,729 |
| `331T` | 176 | 2,097,374,251 |
| `335T` | 176 | 2,936,917,078 |
| `551T` | 20 | 4,739,656,884 |
| `553T` | 20 | 2,672,495,598 |

Thus the four comparisons together use 257 files and 1,014 positive inequalities. In the two remaining tuples the region of 486 equals that of 108 and 162, with 96 and 192 in the other small region. An absent 486 can be assigned nominally to region 1, giving `331T` or `551T`. Removing a redundant class of 486 would preserve the hypotheses and allow the same assignment. This proves the private-point assertion.

The [combined count](../thirds0103/remaining.txt) subtracts five further normalized assignments. The two tuples left in this orientation have not been shown to admit a cover.
