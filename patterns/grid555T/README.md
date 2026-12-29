# Independent mixed comparisons on binary quarters in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and [geometry `555T`](../loss0100/README.md#geometry). Use either word `0100100` or `0101100`. Write $a_m$ for the original residue at modulus $m$ and $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. On the odd parity use the binary quarter

$$
q=1+(x-a_{40})/2\pmod4.
$$

Write “both” for both large progressions. A listed class is required to occur on the odd parity, in the indicated progression or progressions and on the indicated quarter or quarters. The table records the projection of each class onto the specified coordinates. A class using all four quarters need not contain all points there.

**None of the following three simultaneous placements is possible.** They include the two new assignments of the [address comparison](../address555T/README.md#moving-112-to-the-other-half). In all three cases no digits at 5, 7, 11 or higher primes are specified.

Use the following common requirements.

| Progressions | Quarters | Moduli |
|---|---|---|
| Both | All | 10, 22, 70, 250 |
| Both | 0 and 2 | 28, 196 |
| Both | 1 | 40 |
| Both | 1 and 3 | 100 |
| Both | 0 | 112 |
| $R_0$ | All | 30, 150, 270 |
| $R_1$ | All | 42, 66, 126, 198, 210, 330 |

For each word add its column of the following table. A dash adds no condition.

| Progressions | Quarters | `0100100` | `0101100` |
|---|---|---|---|
| Both | 0 | 352, 400 | 88 |
| Both | 1 | 280, 448 | 352 |
| Both | 2 | — | 448 |
| Both | 3 | 88 | 280 |
| $R_0$ | 1 and 3 | 60, 420 | — |
| $R_1$ | All | — | 378, 462 |
| $R_1$ | 0 and 2 | — | 420 |
| $R_1$ | 1 and 3 | — | 60, 396, 660 |
| $R_1$ | 1 | 336 | — |
| $R_1$ | 2 | — | 336 |

* In `0100100` these requirements alone give the first exclusion.
* In `0101100` the second exclusion adds the following eleven placements, with no restriction on the thirds within either large progression.

| Progressions | Quarters | Moduli |
|---|---|---|
| Both | 0 | 616, 880, 1600 |
| Both | 0 and 2 | 700 |
| Both | 1 and 3 | 1372 |
| Both | 2 | 1408 |
| $R_1$ | All | 726, 990 |
| $R_1$ | 1 and 3 | 1452 |
| $R_1$ | 2 | 672 |
| $R_1$ | 3 | 1320 |

* In `0101100` the third exclusion uses the first two tables and the following condition in place of the eleven placements. In $R_1$ the classes at 126 and 396 agree modulo 9. The classes at 378 and 198 lie in the two other thirds modulo 9, one in each.

The three lists fix the indicated projections for 26, 40 and 29 of the 517 mixed moduli, respectively. All other mixed labels have unrestricted addresses, including their destinations. The [inventory](audit.txt) gives the three lists independently, with the quarters and thirds written as strings of digits. In particular `0123` denotes all quarters and `012` all thirds. In the third case number the thirds of $R_1$ by $0,1,2$ starting with 126 and then 378 and 198. No order is imposed on the last two before normalization.

## Proof

Use the [transfer comparison at 112](../address555T/README.md#moving-112-to-the-other-half) with the original periods. Its binary variable modulo 4 agrees with $q$. Within quarter zero put 112 on eighth zero by permuting the two eighths, since no other eighth is prescribed. Keep the high, pure, unlisted and small-region estimates. Retain all test weights and high multipliers. Discard every separate excess and intersection credit, including the additional mixed-label credits.

Recalculate just the mixed prices in each large-region test. The tests have binary depth one, two or three, so each uses a union of entire quarters within its region. Subdivide each such test into rectangles, one per quarter. In the third exclusion only, further subdivide each quarter of region 1 into its three thirds. In the full grid of 256 columns and 243 rows a rectangle consists of 32 columns and either 81 or 27 rows, since both large regions are intact in `555T`.

### A bound inside one rectangle

A label with binary and ternary depths $a,b$ can meet a rectangle only when all common digits agree. Given agreement, its binary and ternary lengths on the full scale are at most the rectangle side lengths truncated at $2^{-a},3^{-b}$ respectively. Thus the [ordinary mixed compression](../rederive339/README.md#compression-and-one-hand-calculation) applies separately inside each rectangle, with diagram consisting of its equal row widths. This step uses the full period in the denominator. The sum of the pieces bounds the cost on the original test. No high budget is split anew.

Put $s=0,1$ according to the region of 60 and let $z=0,1$ denote the region of the rectangle. Take

~~~math
L=208+240[z=0]+40[q\text{ odd}]+200[q=1]+200[z=s,\ q\text{ odd}].
~~~

These are the individual lengths at 5, in thousandths, of 10 and 250, 30 and 150, 100, 40 and 60. Every one counted is active everywhere on the two physical axes of its rectangle. With the cap $i/1000$ use the constant [rank-zero saving](../loss0100/README.md#constant-term-at-rank-zero)

$$
H=\frac{(\min(800,L)-i)_+}{1000-i}.
$$

In this recalculation 270 contributes its ordinary mixed price and no compulsory length. In particular no rectangle needs the ninth containing 270 to be specified. The same singleton measure as in the original comparison suffices. Where that comparison used the extra length of 270 for the high and pure estimates, its upper bound on the mass also implies this weaker mixed bound.

In each rectangle use a price order with three successive groups, increasing by modulus within each group.

1. Listed labels whose prescribed projection meets the rectangle.
2. All free members of the 517 mixed labels.
3. The other listed labels.

Sum the first group's increments and keep each second-group increment as the local price of that label. Ignore the final group. The [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) justifies these prices even if only some of the second group meet the rectangle. The constant $H$ satisfies the required nonnegativity condition on every prefix. The last group contributes nothing to earlier increments.

### One address per free label

For each free mixed modulus $m$, sum its weighted local prices over all large rectangles compatible with a single residue of $m$, adding its ordinary prices on compatible small tests. Maximize this combined price over residues, then sum over free labels. Absence is allowed since charges are nonnegative. Every fixed label is on the large parity and was charged in the first group. This replaces the entire previous mixed sum.

The [checker](check.py) uses the binary and ternary normalization of the transfer comparison. Free addresses modulo $\gcd(144,m)$ retain every required digit. The two JSON lists in [address555T](../address555T/README.md) supply only the fixed projections recorded in the inventory. In these lists $a_{40}\equiv5\pmod8$, so an original odd point $x$ is in quarter $q$ exactly when $x\equiv3+2q\pmod8$. For the thirds in the third comparison use $x\equiv a_{126}+3y\pmod9$ in the given list. Permutations within the binary and ternary trees preserve every compatibility test.

## Verification

The checker starts with the uncorrected transfer margin and adds the old mixed sum less the new one. It rounds both terms down separately after division by total test weight, in units of $10^{-15}$. The [Note 25 kernel](fast.txt) and [signed kernel](signed.txt) give the following positive results.

| Word | Thirds of $R_1$ | Fixed | Largest fixed | Tests | Note 25 | Signed |
|---|---|---:|---:|---:|---:|---:|
| `0100100` | No | 26 | 448 | 122 | 12514353159 | 12514353160 |
| `0101100` | No | 40 | 1600 | 82 | 923824197 | 923824198 |
| `0101100` | Yes | 29 | 660 | 82 | 7478162618 | 7478162619 |

The [direct calculation](direct.py) removes every mixed price before evaluating the base comparison. It constructs the rectangles by enumerating the original residues modulo 24 or 72. It then charges each fixed modulus on its indicated projection and maximizes each free charge by enumerating the residues modulo the gcd of the period and the modulus. The [result](direct.txt) agrees with the signed calculation. All three comparisons contradict the nonpositive margin required for a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu direct.py "$NOTE25" "$UPDATE" --signed | diff -u direct.txt -
python3 -B audit.py | diff -u audit.txt -
~~~
