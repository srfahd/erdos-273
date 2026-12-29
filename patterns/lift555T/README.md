# Exact unions in the two small regions of 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope of the obstruction

Take the two [whole-region points for real caps](../barrier66/README.md) with words `0100100` and `0101100`. Keep their integral destinations, mixed and tail prices, high profiles and variables. In each small region replace the sum of the 27 remaining pure labels' individual prices by the **actual density of the union of their traces** on the retained grid. A pure label here has only 2 and 3 as prime factors. A label assigned elsewhere contributes zero.

**Both points still pass all the whole-region tests, for all orders and real caps in the stated ranges.** Moreover the 544 individually priced low labels, six separate deletions and seven frame classes admit actual residues with these destinations and private points at all 557 moduli. The two assignments attain the following sharp losses on the specified grid. Units are cells of mass $1/(256\cdot243)$.

| Word | Region 3 loss | Region 5 loss | Assignment |
|---|---:|---:|---|
| `0100100` | $8/9$ | $1/768$ | [Residues and private points](0100100.json) |
| `0101100` | $56/243$ | $1/768$ | [Residues and private points](0101100.json) |

This is a limitation of a particular relaxation. The [least nonnegative uncovered integers](check.txt) are 9 and 11 respectively. The 16 tail groups and high variables in the relaxation are abstract. The proof does not give a covering system, or test all binary subdivisions, or price the actual overlaps of the mixed labels.

## Grid

Use original coordinates with the [frame](../trim88/README.md#conditional-theorem) and $(a_{36},a_{72})=(10,6)$. Choose the progressions $5,3,0,4$ modulo 6 for regions $0,1,3,5$ respectively. For the six [555T deletions](../loss0100/README.md#geometry) take

$$
(a_{96},a_{192},a_{256},a_{108},a_{162},a_{486})=(42,90,58,22,58,94).
$$

A column is a residue modulo 256, a row a residue modulo 243. Direct enumeration gives the following grid after deleting these thirteen classes.

* Region 3 has 27 narrow rows with the same three columns congruent to 10 modulo 16. The 27 wide rows have these three columns and all 32 columns congruent to 6 or 14 modulo 16. The two groups correspond to 6 and 3 modulo 9 respectively.
* Region 5 has 41 rows, each with the same 47 columns congruent to 2 modulo 4.

For an individual modulus $m$ the old bound in cell units is the sum of the largest $243/\gcd(243,m)$ row widths after truncating each to $256/\gcd(256,m)$ and padding with zeros, multiplied by $62208/\operatorname{lcm}(62208,m)$. Finer binary and ternary digits can occupy fractions of cells.

## Forced losses on this grid

In region 3, 768 uses one column on every row and 12288 uses one sixteenth of a column on every row at their maxima. Thus they use two of the three common columns. A missed row group or using the same column would already cost at least $27/16$ cells, exceeding either claimed lower bound. Now 1152 uses two columns on all 27 rows of one group. In the first word 576 also uses four columns on all 27 rows of one group. Missing one column costs 27 cells and any overlap with a previous full contribution costs at least $27/16$. The two columns of 1152 agree modulo 16, as do the four of 576. At most one common column remains free of the first two labels. So all of these columns must lie among the 32 additional columns of the wide rows. We have occupied $d=6$ of those columns for the first word and $d=2$ for the second.

Now add 17496 and, respectively, 52488 or 472392. These are 8 times powers of 3. Their maximal price uses 32 columns over a fraction $1/9$ and respectively $1/27$ or $1/243$ of one row. The columns must all agree modulo 8. They either use the 32 additional columns, of which $d$ are already occupied, or have at most three available. Count these labels last. Regardless of their mutual intersection the total loss is at least

$$
6(1/9+1/27)=8/9,\qquad 2(1/9+1/243)=56/243
$$

respectively. Terms outside this argument can only increase the loss, since each adds at most its individual maximum.

In region 5 the maximum for 2916 is $47/3$ cells in a single row. The maximum for 65536 uses $1/256$ of the same column in every row. If either misses its maximum the loss is at least $1/256$. Otherwise their intersection has mass $1/768$ in cell units, by independence of the finer binary and ternary digits.

## Attainment and verification

In each JSON file a row lists the modulus, residue and one or more private points. The [checker](check.py) tests primality of each successor, the destinations against the original point, and each private point against all 557 classes. It checks both progressions for every mixed label on the large parity prime to 3, including 22 and 70. It also finds private points of 100 in at least four classes modulo 2100. The classes at 40, 60 and 100 use the same binary half. The classes at 70 and 210 agree modulo 5. The five digits of 28, 42, 70, 126 and 210 modulo 7 are distinct.

The checker evaluates every small-region pure charge and each compatible pair by counting retained cells modulo the greatest common divisor with 62208, then taking the appropriate fraction of each cell. It verifies there are no triple intersections of the remaining pure labels. All individual maxima are attained and the [pair losses](check.txt) sum to the two stated lower bounds. A [second calculation](direct.py) [enumerates the compatible lifts](direct.txt) in each cell without using the pair intersections. The two pure labels assigned to a large region, 1458 and 39366, have disjoint classes there. Keep the original bounds in the large regions.

Finally [repeat the real-cap calculation](real.py) with the original strict lower bound in both large regions and $3/62208$ in both small ones. The [two calculations](real.txt) use the [corner and interpolation proofs](../barrier66/README.md#a-finite-proof-for-the-continuum). In each small region the debit for the actual union is less than one cell, so more than two cells of surplus remain. Every test passes, hence any nonnegative combination passes too.

Use the [external inputs](../choice389/README.md#replay) and run here. The optional generator `build.py` regenerates the JSON files with seed 1.

~~~sh
python3 -B check.py
python3 -B direct.py
python3 -B real.py "$NOTE25" "$UPDATE"
~~~
