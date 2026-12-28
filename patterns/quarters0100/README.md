# The four remaining placements for 0130100

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## The cuts

Continue the [comparison at 22](../loss0100/README.md#geometry) on the four tuples in which 108, 162 and 486 occupy the same small region $z$ and 96 and 192 both occupy the other small region. The suffix `D` places 256 on the large parity. The suffix `T` places it on the small parity. Remove 108, 162, 486, 96 and 192, and also 256 under `T`, by the [row and column rule](../columns1100/README.md#simultaneous-rows-and-columns). In `D` keep 256 and price it on both large regions with a common binary address.

On the transformed even parity interchange the second binary digit as necessary to put 28 at 0 modulo 4. Within the half of 40 interchange the third binary digit if necessary to put 40 at $2s$ modulo 8, $s=0,1$. These permutations preserve every partition into classes for an even modulus and the two large regions are full. Let 60 be at $2h$ modulo 4. The resulting suffix after the hyphen consists of $s,h$ and, for $s=1$, the symbol in the following table.

| $s$ | Symbol | Residue of 88 modulo 8 |
|---|---|---|
| 0 | omitted | 0, 2, 4 or 6 |
| 1 | `0` | 0 or 4 |
| 1 | `s` | 2 |
| 1 | `e` | 6 |

This gives eight cases for each tuple. There is no assumption of equivalence among the allowed residues in a row of the table. The calculation takes the largest permitted charge for 88.

## Test prices

Use the [binary tree comparison](../quarter70/README.md#weighted-comparisons) with the placements for `0130100`. For a test with region $z$, depth $l$ and address $u$, require $\lfloor x/2\rfloor\equiv u\bmod 2^{l-1}$. On the small parity use only $l=1$. On the large parity use $l=1,2,3$ with respective row widths 128, 64, 32 modulo 256 on the 81 rows of each region modulo 243. For each listed modulus sum the prices on **all** compatible tests before maximizing over its allowed residues modulo $\gcd(m,24)$. Use the uniform binary completion for each unlisted group. In particular a class at 22 pays in both small regions, and 30 and 60 pay in region 0.

Use the [loss at 5](../loss0100/README.md#a-sharper-comparison) **only for the high charges**. Keep the usual upper prices on pure, mixed and unlisted labels. At depth one use the actual row of the [sorting table](../loss0100/README.md#sorting-the-discount) for $s,h$. For a half let $t$ count the active labels among 10, 30 and 60. If 40 is in that half, its two quarters have losses $H_t,H_{t+1}$. Sorting gives $H_{t+1}$ on rank two and $H_t$ at higher ranks. In the other half use $H_t$ throughout. Within a quarter simply use the actual loss of the compulsory labels, constant there.

For each exact rank of a restricted test the high functional is increasing and supermodular before applying the rank comparison. The replacement factor at indicator zero of 5 is nonnegative and constant across the finer ranks of each reference cell. Thus one may first apply the restricted high comparison and then dominate each cell by the [compatible binary increments](../quarter389/README.md#high-charges-on-a-binary-tree) with this factor. The increment variables refer to the unchanged common functional. No monotonicity of the discount itself in the other ranks is required. Use the same `D`, `eq` and `H` inequalities as in the earlier binary tree comparison.

The [integer calculation](replay.txt) and the [independent calculation](confirm.txt) each give minimum $1183278486/10^{15}$ after downward rounding, at `555T-11e`. The 32 files have 4,550 regional tests, 3,604 shape records, 7,606 increment inequalities and 3,507 signed coefficients. Together with the [31 whole comparisons](../loss0100/README.md) this exhausts `0130100`.

## Reproduction

Use the [same two external directories](../choice389/README.md#replay) and run here with assertions enabled. The first command accepts `--fast` after both arguments with the optional integer accelerator.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
~~~

The [optional floating-point search](search.py) uses the [numerical dependencies](../priorities/README.md#replay) and only the stored locations, caps and orders. To find fresh multipliers for the tightest case run

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/new-quarters 555T-11e
~~~
