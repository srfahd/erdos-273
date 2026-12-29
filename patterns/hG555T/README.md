# The common digit at 280 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `555T-1010Y` suppose 180 lies in region 0, the progression of 30 modulo 6 in the transformed coordinates. Then **280 differs modulo 5 from the common digit $G$ of 70 and 210**.

By [the comparison at 240](../last240T/README.md) we are in `011-G`. Both 180 and 270 have digit $G$. The third $T$ of 180 misses the ninth $Y$ of 270. Use $x=2q$ on the large parity with 28 at even $q$, 112 at octant zero and 40 at quarter one. In particular 180 occurs at odd $q$. By [the location of 280](../locate280T/README.md), 280 occurs on the large parity with even $q$. Suppose its digit is also $G$.

## Physical comparisons

Apply [the physical comparison at 420](../locate420T/README.md#locations-and-lengths). In region 0 mark 750 throughout, 240 at octant 3 and 180 at odd $q$ on $T$. The choice of octant 3 uses the same permutation of octants 3 and 7 as in that comparison. Mark each of the eight large octants at 400 in both regions. In region 1 allow all four even octants at 336 by taking the maximum for each high and pure coefficient after sorting. Keep the prices of 432 and 576. Leave 196 and 540 unrestricted. Take no overlap credit.

The [location of 420](../locate420T/README.md#conditional-theorem) puts it in region 1. Thus restrict its total weighted price to residues 4 and 10 modulo 12. For 280 use residues 0 and 4 modulo 8, taking the maximum after summing over all compatible tests in both regions. These moduli are the respective greatest common divisors with 24.

## Shortening two targets

Only the mixed prices in region 0 change. On $Y$ both 70 and 280 are unnecessary since 270 covers their common digit. In a test confined to the odd half omit both also on $T$, where 180 covers this digit. Such a test is in any case incompatible with the physical address of 280. Including an upper bound for a shortened 280 in its price kernel still bounds the increments of each compatible sublist by increasing differences.

Use [joint ternary compression](../locate420T/README.md#the-four-comparisons) for 70 and 280. After binary compression at each row, each of these labels may use its initial binary interval on at most 72 rows, or 45 rows in a test confined to the odd half. At each binary position give both labels the same initial ternary segment whenever their binary intervals contain that position. All other indicators are constant across the outer 54 rows after the first 27. Thus mix the ordinary kernel with one giving both 70 and 280 ternary depth two. The latter gets weight $9/54$ or $36/54$ respectively. No rank-zero correction involves either label. The [verifier](verify.py) rounds each price upwards in each kernel and rounds the weighted mean upwards.

## Verification

The [replay](replay.txt) lists the parity string of 112, 352 and 448, the octant of 400, the counts of tests and double events and the margin for each comparison. Octants 4 through 7 reuse the weight files of 0 through 3 with all physical widths and prices recalculated. The [16 files](weights/) give **32 positive comparisons**. They use 2,944 tests, including 1,124 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **149,762,369**.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check each virtual price against the direct Python calculation.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
