# Locating 198 on the odd parity in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **The class at 198 occurs in $R_0$ or $R_1$ and has a private point.** It differs from 22 modulo 22 and from 66 modulo 66.

## Proof

Use [the four location results](../placeFZ/README.md). Place 126 and 210 in region 1, each of 270 and 330 in region 0 or 1, and retain every [branch F](../joint0003/README.md#joint-placements) restriction for `0100000`. In particular 150 is in region 0, and 100 and 250 are both odd. Charge 88 in **both** large regions. The binary discounts at 5 are those of F. No length is required from 198 or 396.

Suppose 198 is absent, is even, or misses both large regions. Charge it in either small region, a valid upper bound also when it contributes zero. The [rules](rules.py) give all the allowed regions of 396 for each comparison. In 25 geometries the prefix `0135` leaves 396 unrestricted. In the following ten geometries, the prefixes `0`, `1` and `35` give three separate comparisons.

~~~text
1S  330  331T  333T  335T  35X  53X  550  555O  555T
~~~

Both small choices for 198 are retained in every comparison. The `35` option for 396 includes absence. No step requires 396 to be present.

The [integer calculation](replay.txt) enumerates restricted choices and maximizes over unrestricted ones. The [rational calculation](confirm.txt) maximizes the combined charges of the permitted choices for each label. The [audit](audit.txt) enumerates the $2048\cdot2^3\cdot4=65536$ assignments from the geometry, the two choices each for 270, 330 and 198, and the four choices for 396. Each occurs exactly once. The 55 files contain 3,141 regional tests and 5,508 shape records. The 824 integer comparisons and the rational calculation give respective minimum normalized floors of 1291356050 and 1291356052 in units of $10^{-15}$, both in `0135-335B`. Both are positive, contradicting the nonpositive comparison required for a cover.

Deleting a redundant class at 198 preserves the pair, frame, word and previous placements. The forbidden absence would follow. Containment in either 22 or 66 is therefore impossible, proving the two residue inequalities.

## A restriction on the private points of 66

Let $m$ be 198 or 330 and $n$ the other. Suppose $m$ lies in $R_0$. The private points of 66 occupy at least two residues modulo $m$ if either of the following holds.

* The class at $m$ agrees with 88 modulo 22.
* The class at $n$ also lies in $R_0$ and agrees with $m$ modulo 22.

Indeed both $m$ and $n$ occur with private points, by this theorem and [the result for 330](../placeFZ/README.md). Their classes are disjoint from 66 because both moduli are multiples of 66. If the private points of 66 fit in one residue modulo $m$, put $m$ there and 66 on the projection of the old $m$ modulo 66. Unchanged classes cover all nonprivate points of the old 66. The new 66 covers the entire old $m$. This preserves the word. In the first case it makes 66 agree with 88 modulo 22, contradicting [the private point of 88 in the progression of 30](../col88/README.md). In the second case the new 66 contains the entire class at $n$, again impossible.

If both 198 and 330 lie in $R_0$ and agree with 88 modulo 22, mark the private points $a_{66}+66t$ of 66 by $t$ modulo 3 and modulo 5. One row and one column cannot cover all marks. Otherwise assign 198 and 330 to that row and column, respectively, and put 66 over both old classes on their common projection. This again makes 66 agree with 88 modulo 22. As in [the analogous array at 42](../exchange0000/README.md#a-simultaneous-test), the marks therefore occupy at least three cells, here giving **at least three residues modulo 990**.

## Reproduction

Run here with the [external inputs](../choice389/README.md#replay). Compare the first two outputs to the archived transcripts before auditing. Both price calculations accept a final `--fast` for the [optional helpers](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
