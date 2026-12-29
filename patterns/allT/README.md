# A necessary odd class at 112 in the remaining word

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. There is no assumption on 256. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. To be in the half of 28 means to agree with its residue modulo 4. All residues in the statement refer to the original coordinates.

1. **112 has an odd residue and a private point.**
2. If 40 is in the half of 28, then 60 is in the opposite half.
3. If 40 is in the opposite half, then 112 is in the half of 28 and differs from 28 modulo 7.
4. If 40 and 100 are both in the half opposite 28, then 270 lies in $R_0$ or $R_1$. Under these hypotheses, if 270 lies in $R_0$, **198 lies in $R_1$ and has a private point**.

In particular, when 40 and 100 are both opposite 28, absence of 198 or a location outside $R_1$ forces 270 into $R_1$. When 60 is also opposite 28 and 270 is in $R_1$, [256 is necessary](../private256/README.md) and must be even. In this last situation `1111` is the only possible key, so the [further restrictions in 333T and 555T](../freeT/README.md) apply on those two tuples without any additional requirement at 112.

## Reduction and comparisons

The [six-coordinate count](../thirds0103/status.md#counting-the-remaining-assignments) leaves nine tuples. [The case of odd 256](../bothD/README.md) proves all four assertions there, including the last restriction on `1111`. For even 256 the seven tuples are listed below. Use the same keys, halves, and partition into E, F and S for 112. Use the [simultaneous deletions and widths](../extend355/README.md#proof-of-the-comparison) and the [support bound for unlisted labels](../tail355/README.md).

For clarity, let $x$ be the common small region of 108 and 162, and $z$ the destination of 486. In $x$ delete the twelve widest rows for 108 and 162. In $z$ delete one more widest row for 486. Deduct twelve columns per row in $8-x$ for 96 and 192 and one column per row in each small region for 256. This permits overlap of the deletions. The retained widths are lower bounds on the available lengths after all deletions, using the [ordered-row comparison](../extend355/README.md#proof-of-the-comparison). In `330T` the large region 0 has 80 retained rows. Use the ordinary excess saving there without doubling it. For the other six tuples use the stronger saving as [in the two D assignments](../bothD/README.md#proof). Whenever 486 is in region 1, use 80 retained rows there and take the sorted bounds over all choices of the missing row.

The [enumeration](verify.py) leaves 40 of the 168 cells per tuple before using any additional restrictions. It checks all four parities of 352 and 448 for every excluded alternative in this table.

| Keys in each T assignment | Excluded alternatives at 112 | Cells |
|---|---|---:|
| `0002`, `0012`, `1010N`, `1013`, `1110N`, `1113` | All | 72 |
| `0102`, `0112` | S | 8 |
| `1002`, `1010Y`, `1011`, `1102`, `1110Y`, `1111` | F and S | 48 |

Every key excludes S, including absence. Deleting a redundant 112 would preserve the hypotheses. For 40 opposite 28 only E remains, which proves the agreement modulo 4. Agreement modulo 7 as well would make 112 redundant. The keys `0002` and `0012` exhaust agreement of both 40 and 60 with 28 modulo 4. Finally, under the hypotheses on 40 and 100 in assertion 4, only `1010Y`, `1011`, `1110Y` and `1111` remain. The first and third force 198 in $R_1$, since absence or deletion of a redundant class would allow the corresponding N alternative. The other two place 270 in $R_1$.

The [exchange argument](exchange.md) gives further restrictions on the distribution of private points. For example, if 336 and 448 are absent, private points of 112 occupy at least two residues modulo 64 in each of the two regions.

## Verification

The [shared verifier](../bothD/confirm.py) checks the orders, nonnegative inequality multipliers and signed equality multipliers with exact arithmetic, counts the cells with multiplicity and uses [an independent expansion](../full331/audit.py) of the physical widths. The margins are normalized by regional test weight, multiplied by $10^{15}$ and rounded down.

| Transcript | Vectors | Tests | Double events | Width checks | Minimum |
|---|---:|---:|---:|---:|---:|
| [330T](330T/replay.txt) | 28 | 2,238 | 865 | 1,117 | 37,891,799,240 |
| [331T](331T/replay.txt) | 29 | 2,368 | 926 | 1,171 | 29,509,227,182 |
| [333T](333T/replay.txt) | 51 | 3,949 | 1,694 | 1,415 | 11,747,345,808 |
| [335T](335T/replay.txt) | 29 | 2,315 | 901 | 1,126 | 35,323,186,696 |
| [551T](551T/replay.txt) | 28 | 2,371 | 853 | 1,099 | 19,338,720,022 |
| [553T](553T/replay.txt) | 28 | 2,283 | 834 | 1,071 | 17,667,157,012 |
| [555T](555T/replay.txt) | 41 | 3,383 | 1,322 | 1,289 | 10,462,241,283 |
| Total | 234 | 18,907 | 7,395 | 8,288 | 10,462,241,283 |

The [333T transcript](333T/replay.txt) includes `1113-ESL` with one comparison for all placements of 198. No hypothesis on its location enters that key.

Use [the two external inputs](../choice389/README.md#replay) and run here. Append `--fast --paired` to the Python command for the optional accelerators.

~~~sh
for grid in 330T 331T 333T 335T 551T 553T 555T
do
    python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
