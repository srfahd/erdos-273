# Placing 108 and 96 in the small regions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Use the [transformed regions](../routes389/README.md#proof). Write $x,d$ for the regions of 108 and 96 respectively. Both [belong to the small regions](../small96/large108/README.md).

**If 108 and 96 lie in the same small region, then 162 has a private point and lies in the opposite small region.**

**If 108 and 96 lie in opposite small regions and 162 is in a large region**, then 162 lies in region 1, 192 lies in the region of 96, 256 lies on the small parity and 486 lies outside region 0. Each of 108, 96, 162, 192, 256 and 486 has a private point.

The [comparison for opposite placements of 108 and 162](../opposite/README.md) excludes the remaining possibility when $x=d$. **Consequently 96 and 108 occupy the two different small regions throughout the word.**

We use the [previous exclusions](../by112/README.md) for `00` and `01`, where 162 is in region 0 and 486 is in a large region. The previous theorem also excludes 162 in $x$ when $x=d$. For the four remaining bases with 162 in a large region, the table gives the numbers of assignments excluded here. The first character of a base specifies the region of 162. The second specifies that of 486, with `S` allowing either small region.

| Pair $xd$ | `0S` | `10` | `11` | `1S` | Total |
|---|---:|---:|---:|---:|---:|
| 33 | 16 | 8 | 8 | 16 | 48 |
| 55 | 16 | 8 | 8 | 16 | 48 |
| 35 | 16 | 8 | 7 | 14 | 45 |
| 53 | 16 | 8 | 7 | 14 | 45 |

These are **186 disjoint assignments** of 108, 162, 486, 96, 192 and the parity of 256. When $x=d$ all assignments in the table are excluded. When $x\ne d$ we exclude every placement of 192 outside $d$. For 192 in $d$ the calculation excludes the following additional cases.

* In `0S` and `10` both parities of 256 are excluded.
* In `11` and `1S` the large parity is excluded.

An absent class can be assigned a nominal destination throughout. Deletions can be made even if superfluous, and upper bounds on prices are nonnegative. For $x=d$, deleting a redundant 162 would allow assigning it to a large region, which is impossible. In the second assertion, deleting a redundant 108 or 96 would allow setting $x=d$ with 162 in a large region. Likewise a redundant 162 could be assigned to region 0, a redundant 192 could be assigned outside $d$, a redundant 256 to the large parity, or a redundant 486 to region 0. These contradictions give all the private points claimed.

## Simultaneous deletions

Keep the original large regions of each base with their [row losses](../more210/README.md#changes-when-a-large-region-loses-rows). The charge for 486 in `0S` and `1S` is restricted to the small regions. For `10` and `11` remove its row in the prescribed large region.

Start the small regions with the [lists of binary widths](../columns1100/README.md#simultaneous-rows-and-columns) in decreasing order, using columns modulo 256 and rows modulo 243. In $x$ discard the nine widest rows for 108. In $d$ subtract eight columns in every remaining row for 96. When 192 is assigned a specific small region and deleted, subtract another four columns in each remaining row there. Indeed 108 fixes a residue modulo 27, and 96 and 192 fix residues modulo 32 and 64 respectively. These give upper bounds on the respective losses, including coincidences. Each actual remaining width list dominates the chosen one coordinatewise after sorting. Trim to the chosen lists and keep these domains fixed throughout each comparison.

Never charge a removed modulus. For any remaining pure modulus $m$ in a small region, let $w_i$ be the chosen widths, extending the list by zeros. Use the smaller of the original price bound and the following bound, rounding upwards at scale $10^{16}$.

```math
\frac{\displaystyle\sum_{i=1}^{243/\gcd(243,m)}
  \min(w_i,256/\gcd(256,m))}
{\operatorname{lcm}(m,256\cdot243)}.
```

Both bounds apply to the same selected subset. The first holds by inclusion, and the second counts the maximum possible number of rows and columns per row compatible with one residue. Apply the [high comparison for partial rows](../trim162/README.md#improving-the-high-cost-on-partial-rows) to the shortened lists.

## Certificates

Apply the [full comparison](../full331/README.md#an-additional-discount-off-the-common-digit), keeping every charge of 70. Use the [fourteen cases](../more70/README.md#comparison) or merge the four endings `0Y`, `0N`, `1`, `3` of an orientation into `2`. A merged case uses no compulsory length from 270, and 198 and 270 pay their unrestricted prices.

The file name gives the base, pair, case and an optional suffix. The first suffix letter specifies the [parity of 112](../by112/README.md#calculation), with `A` for unrestricted, `L` for large and `S` for small. A missing suffix imposes no extra restriction.

* `O` as second character keeps 192 outside $d$, and `J` keeps it in a large region. Set its price to zero at forbidden destinations. Since 192 is divisible by 6, any single placement pays in at most one region.
* A digit 3 or 5 in that position deletes 192 in the specified region.
* The letter `D` after a digit restricts 256 to the large parity. Set its prices in both small regions to zero. A compatible residue still pays in **both** large regions.
* In `0S` and `1S` for pair 35 a further `L` or `S` after the digit or the `D` restricts the price of 352 to a single compatible residue modulo 8 on the large or small parity respectively. This is the same rule as for 112.

The [verifier](check.py) checks unique coverage of all claimed combinations of the base, normalized orientation, destinations of 198, 270 and 192 and parities of 112, 256 and 352. The [audit](audit.py) enumerates the physical small-region masks, including absences, checks the price bounds and independently expands the large-region coefficients. The minima below are normalized by the total test weight, multiplied by $10^{15}$ and rounded down.

| Pair | Files | Tests | Double-event tests | Sets of widths | Minimum |
|---|---:|---:|---:|---:|---:|
| [33](33/replay.txt) | 38 | 3,320 | 1,195 | [1,604](33/audit.txt) | 14,142,878,717 |
| [55](55/replay.txt) | 38 | 3,166 | 1,104 | [1,504](55/audit.txt) | 11,938,730,912 |
| [35](35/replay.txt) | 101 | 9,843 | 3,527 | [2,757](35/audit.txt) | 234,415,755 |
| [53](53/replay.txt) | 78 | 7,173 | 2,599 | [2,345](53/audit.txt) | 1,237,725,145 |

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast --paired` for the [optional integer accelerators](../digit210/README.md#exact-checks).

```sh
for pair in 33 55 35 53
do
  python3 -Bu check.py "$NOTE25" "$UPDATE" "$pair"
  python3 -Bu audit.py "$pair"
done
```
