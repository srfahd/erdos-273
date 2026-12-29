# The common digit at 180 and 270 in five T tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `1010Y` the case `011-G` is impossible in **`330T`, `331T`, `335T`, `551T` and `553T`**.

Here `011-G` has the following meaning. Use $x=2q$ on the large parity in the transformed coordinates. In the progression of 30 modulo 6, called region 0, the class of 180 lies in the odd half of $q$ and its third $T$ of the ternary rows misses the ninth $Y$ of 270. Both classes use the common digit $G$ of 70 and 210 modulo 5. We allow all destinations of 240 and 420.

## Domains and the price of 70

Use the [original T grids](../allT/README.md#reduction-and-comparisons) with one column removed at 256 in both small regions. Keep the full prices of 432 and 576. In region 1, the progression of 42, [330](../pair330/README.md), [336](../all336/README.md), [378](../marks378/README.md) and [396](../all396/README.md) all occur. Take the octant of 112 at zero, and distinguish $v=0,2,4,6$ at 336. Use the same [address restrictions](../pure576/first.md#the-octant-of-336) for all four labels.

In tests contained in the odd half in region 0, 70 is unnecessary on $T$ and $Y$. In all other tests in this region omit it only on $Y$. Thus its support in the tested rows has length at most 45 or 72 respectively. With 81 rows use [the two mixtures for G](../pure576/G180.md#shortening-70). With 80 rows in `330T`, deletion of a row cannot increase either upper bound. After binary and ternary compression the inner strip uses 27 rows, leaving 18 or 45 rows with 70 active in the outer 53. Use weights $35/53$ or $8/53$ respectively on the kernel of ternary depth two for 70 and the ordinary kernel for the rest. The other indicators are constant across the outer strip at each binary position, and the rank-zero correction omits 70. This is the [one-row argument](../fine70/short.md#the-even-half-of-60). No overlap credit is taken.

## Choosing the additional addresses

Use the following exhaustive partition for each octant of 336. The three letters are the parity string for 112, 352 and 448. At 112 only E remains. Missing labels among 352 and 448 may use nominal parities.

* In `330T` allow every position of 750, 400 and 196.
* In `551T` and `553T` use unrestricted positions except in ESL. In ESL separate 750 in region 0 from all other placements.
* In `331T` and `335T` always make that split at 750. Only with 750 in region 0, distinguish a small or absent 400 from its eight possible large octants. When 400 has octant 1 or 5 and the string is ESS, also distinguish a small or absent 196 from its two possible large halves.

For 750 outside region 0 use the maximum charge on regions 1, 3 and 5, including absence by a nominal choice. If 750 is in region 0 add $1/125$ to the sum of singleton lengths at 5 throughout that region. When 400 is marked in octant $s$ add $1/25$ in **both** large regions in that octant. This gives exactly the [physical sums at 5](../pure576/oct400.md#one-octant-across-both-large-regions), dropping the optional additions whenever their locations were left unrestricted or outside the tested region. The maximum is at most $936/1000$. Use the physical mixed discount and the ordinary charges at 400 and 750 with the corresponding address restrictions.

## Marking 196 at 7

The last split uses $196=4\cdot49$. Its binary and ternary support on the large parity, if present there, consists of one half $h$ of $q$ on every row in both regions. It contributes $1/49$ to the individual lengths at 7. These lengths count cylinders of every positive depth in the [pair bound](../rederive339/README.md#pair-loss). For the high and pure terms use
```math
 b_7=\frac{[q\text{ even}]+[q=0]+z(1+[y=0\bmod3]+[y=t]+[q=v])}{7}
       +\frac{[q=h\bmod2]}{49},
```
where $z=0,1$ is the region, $y$ a ninth and $t$ the ninth of 378 in region 1. In this formula $q$ denotes an octant. Drop the last term unless a large half of 196 is prescribed. Keep the [two-layer rule](../full331/README.md#an-additional-discount-off-the-common-digit), adding $(1+z)/7$ on $G$. No disjointness of forbidden cylinders is required. In region 1 use [the child of 100 off G](../pure576/companions.md#the-second-comparison) in quarter 3. There are just two relative positions for $t$ up to permutations, in or outside the third of 126. All nine are allowed.

In `331T` and `551T`, region 1 has 80 rows. After sorting in the binary direction, each ninth contributes nine copies of each band mean. For each coefficient retain the 80 largest values. For the inner bound take the maximum, for the high outer average take the 53 smallest retained values, and for the pure whole-row average take all 80. The sorted retained values dominate the actual 80 by rank, irrespective of the one deletion. Region 0 uses the [ordinary rule for a missing row](../more210/README.md#changes-when-a-large-region-loses-rows) in `330T`.

The mixed price of 196 is charged as usual. Sum over compatible tests with the same residue modulo $\gcd(196,24)=4$ in both regions. Use residue $2h$ in the large case and the more expensive odd residue in the small or absent case. No extra physical discount from 196 is used for the mixed comparison. In particular this introduces no change to the compression of 70.

## Exact verification

The [verifier](verify.py) recalculates every octant, including when a weight file is reused. Each output row gives the tuple, parity string, regions allowed at 750, octant at 400, half at 196, tests, double events and margins at the four even octants of 336 in increasing order. At 400 and 196 the codes −1 and −2 mean unrestricted and small or absent respectively. The normalized margins are multiplied by $10^{15}$ and rounded down.

| Tuple | Files | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|---:|
| [330T](330T/replay.txt) | 4 | 16 | 1,536 | 580 | 11,999,475,729 |
| [331T](331T/replay.txt) | 30 | 176 | 15,400 | 5,840 | 2,097,374,251 |
| [335T](335T/replay.txt) | 30 | 176 | 15,124 | 5,568 | 2,936,917,078 |
| [551T](551T/replay.txt) | 5 | 20 | 1,776 | 708 | 4,739,656,884 |
| [553T](553T/replay.txt) | 5 | 20 | 1,668 | 684 | 2,672,495,598 |

The [two external inputs](../choice389/README.md#replay) are required. Run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check the virtual mixed prices in Python.

~~~sh
for grid in 330T 331T 335T 551T 553T
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
