# Search for the six supplementary certificates

The supplementary lists use only regional tests that already occur in [the comparisons for 180](../all180V/README.md) or [the comparisons for 150](../odd150all/README.md). For each geometry and orientation, form the union of the two collections of `p` records, keeping the complete order as part of the key and ignoring the old multipliers. Keep the usual shape and depth constraints. Use [the physical bounds with a single target](../even210/README.md#physical-lengths), allowing 150 and 210 in either large region and leaving 126 unrestricted. There is no overlap or mixed intersection credit.

To search for weights, let $x_{m,z}$ be the fractional placement of modulus $m$ in destination $z$. A destination is shared by the two regions of the same parity for moduli prime to 3. Denote the seventeen selected moduli by $S$. Replace the unit total for each $m\in S$ by
```math
0\le \sum_z x_{m,z}\le 1,\qquad
\sum_{m\in S}\sum_z x_{m,z}\le8.
```
This includes every integral example with at most eight of those classes present. All six searches used a single solve with the initial collection of tests. The search used HiGHS 1.16.1 with the simplex solver, presolve enabled, one thread and primal and dual feasibility tolerances $10^{-7}$. As usual, equivalent optima need not yield identical lists.

Read the dual multipliers of the regional, shape, depth and slope constraints. Undo the scaling of each shape constraint by multiplying its dual by the smallest reference mass among its participating cells. Multiply the resulting multipliers by $10^{14}$ and round to integers, retaining positive `p`, `H`, `D` entries and nonzero signed `eq` entries. The [archive](weights.gz) stores each different price order once. The [origin check](origins.py) verifies the source of all 300 retained regional tests, including their 175 distinct orders. See [the counts](origins.txt).

The [exact replay](extra.py) needs no solver and does not rely on any floating-point optimum. It recomputes the original comparison and all individual charges from the integer lists. The sum of the nine smallest charges gives the required contradiction.

~~~sh
python3 -B origins.py | diff -u origins.txt -
~~~
