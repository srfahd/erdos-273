# The two parity choices at 22 and 88 cannot both be even

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates of the previous theorem](../trim88/README.md#conditional-theorem). In particular we rely on the [external high bounds of Sergio Pérez](../high389/README.md). As there, $R_0$ is the progression of 30 modulo 6 and $R_1$ is the other progression among 3 and 5 modulo 6.

**If 22 is absent or has an even residue, 88 has an odd residue and a private point. The class at 66 lies in $R_1$ and also has a private point.** The same conclusion holds when 30 and 42 agree, by the previous theorem. This gives two implications throughout the twelve-pair family.

* At least one of 22 and 88 must occur with an odd residue. In particular removing both, counting absence as empty, exposes an odd integer.
* If 88 is absent or even, or if 66 is absent or outside $R_1$, then 22 must occur with an odd residue and a private point, and 30 and 42 disagree modulo 6.

## The remaining word

The [earlier list](../trim88/frontier.txt) has 21 words in the order 30, 42, 22, 60, 66, 70, 88. Only `0130103` allows 22 and 88 both to be absent or even. In transformed coordinates this places 10, 28, 40 and 70 in both large regions, 22 and 88 in both small regions, 30 and 60 in region 0, and 42 and 66 in region 1. We need to rule out precisely this word. No assumption about private points at 108, 162 or 486 is made.

For each of those three labels record its region in $0,1,3,5$. Assign a nominal region if the class is absent or hits no point of the starting grid. The [first verification](check.py) assigns each of the 64 triples to one file. Here `S` means either small region, `L` either large region, and `X` no constraint.

| Files | Condition | Triples | Labels removed before pricing |
|---|---|---:|---|
| `00`, `01`, `10`, `11` | 162 and 486 both large, with the indicated destinations | 16 | 162 and 486 |
| `0S`, `1S` | 162 large and 486 small | 16 | 162 |
| `LSX` | 108 large and 162 small | 16 | None |
| `35X`, `53X` | 108 and 162 in opposite small regions | 8 | 108 and 162 |
| `330`, `331`, `333`, `335`, `550`, `551`, `553`, `555` | 108 and 162 in the same small region, 486 anywhere | 8 | 108, 162 and 486 |

In the first two lines 108 is unrestricted. In the last three lines the digits refer to 108, 162 and 486 in that order. Charge every label still present in the calculation at its best allowed destination after summing prices. In particular `X` leaves the label in the price calculation.

## Removing rows, including nested classes

The original grid after the frame deletions has period 144. Use columns modulo 16 and rows modulo $N=243$ when removing 486, or $N=81$ when removing 162 alone or together with 108. A row is always considered within its region. Write $M=16N$. Before these further deletions the decreasing lists of widths are as follows.

| Region | Widths at $N=243$ | Widths at $N=81$ |
|---|---|---|
| 0, 1 separately | 81 of width 8 | 27 of width 8 |
| 3 | 27 of width 3 and 27 of width 1 | 9 of width 3 and 9 of width 1 |
| 5 | 54 of width 3 | 18 of width 3 |

Remove at most $N/\gcd(N,m)$ rows in the prescribed region for each omitted modulus $m$. In particular 108, 162 and 486 cost at most 9, 3 and 1 rows respectively when $N=243$. In a small region all remaining columns are 3 modulo 4 in transformed coordinates. Even if the binary condition of 108 misses, deleting the full indicated rows is safe. Every point left over must still be covered by the labels being priced.

For a fixed region let $r$ be the sum of these row counts, with multiplicity. Delete the $r$ **widest** rows from the table. The actual surviving widths in decreasing order dominate this list term by term. Indeed at most $r$ of the first $j+r$ rows can be hit, so survivor number $j$ is at least as wide as original row number $j+r$. Trim any excess. This justifies using one list even for coincidences and nested rows. In particular when 486 is contained in 162, discard an additional surviving row. The proof needs no symmetry identifying a nested pair with a disjoint pair.

## Prices on the selected domain

For the resulting decreasing list $W$ and any remaining pure label $m$, the mass it covers is at most

```math
\frac{1}{\operatorname{lcm}(M,m)}
\sum_{j=1}^{\min(|W|,N/\gcd(N,m))}
\min\left(W_j,\frac{16}{\gcd(16,m)}\right).
```

Its ternary condition meets at most the indicated number of rows. The binary condition meets at most the indicated number of columns in each. Each compatible grid point gives one residue modulo the least common multiple. Use this upper bound on the diagrams with removals in small regions. On the first two lines of the file table use an actual grid for each untouched small region. The chosen representatives on the large regions attain the displayed bound, as checked for every remaining pure label. On `LSX` use the original 144-grid throughout.

The [geometry audit](audit.txt) tests 2,296 pairs in each large region including 81 nested pairs, and 22,960 triples in each small region, allowing the individual cuts to be absent. It also checks 960 pure bounds on lifting to the common resolution $256\cdot243$ used in the other calculation.

Use the same [weighted whole-region inequality](../trim88/README.md#the-weighted-inequality) with the reduced demands and compressed diagrams. When 108 and 162 are removed in small regions apply the [partial row refinement](../trim162/README.md#improving-the-high-cost-on-partial-rows) to the two small regions. The refinement separates the nonnegative increments of the high cost before bounding them by their respective occupancy maxima. Earlier coefficients produced by collecting these terms retain their signs. All tests on a given diagram use one choice of retained points. The 517 mixed labels, the 16 remainder groups and the combined high bounds are unchanged.

The [first replay](replay.txt) checks 2,689 tests and 2,628 shape records in 17 files, using 22 explicit price comparisons. The [independent calculation](confirm.txt) maximizes over the small and large destination choices in each file. Both have minimum normalized margin at least $244285074/10^{15}$ in [file 333](333.gz). The [rounding diagnostic](rounding.txt) accounts for discrepancies of one unit in the last place. Every margin is positive, contradicting coverage in every case of `0130103`.

## Deductions

The [remaining list](frontier.txt) consists of two words beginning with `00`, sixteen with `010` and two with `013`. The last two are `0130100` and `0131100`. Both place 66 in $R_1$ and 88 on the original odd parity. If either class were redundant, deleting it and assigning it the nominal small code 3 would give a forbidden word. This proves the theorem for missing or even 22. If 88 is missing or even, or 66 is missing or outside $R_1$, deleting a redundant 22 gives a contradiction as well.

Suppose removing both 22 and 88 left no odd gap. Restore only those of the two removed classes with even residues. This covers all even integers as before, and the odd integers were still covered. Both labels would now be missing or even, a contradiction.

There is also a restriction after removing 66 and 88 if 22 is absent or even. **At least two residues modulo 88 in $R_1$ contain gaps.** All gaps in $R_0$ lie in the former class of 88. A class at 66 can cover its entire part in $R_0$ by agreeing modulo 22. If at most one residue modulo 88 in $R_1$ had gaps, use 88 there, or omit it if no gaps remain. The third odd progression is covered by 6. This would give a cover with 66 outside $R_1$, contradicting the theorem.

## Reproduction

Set `NOTE25` and `UPDATE` using the [same setup](../choice389/README.md#replay). Run from this directory with assertions enabled. The first verification accepts `--fast` after the directory arguments if the integer helper is available.

~~~sh
python3 -B audit.py
python3 -B frontier.py
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu rounding.py "$NOTE25" "$UPDATE"
~~~

The [optional numerical search](search.py) takes orders and caps from these files and computes new multipliers, using the [numerical dependencies and helper](../priorities/README.md#replay). The first example uses the file with the smallest margin.

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" 333
~~~


## A further numerical test

The [four probes](probes.txt) start from all 17 sets of orders and examine `0130100` and `0131100`. Choose 108, 162 and 486 together in one small region. Put 96 and 192 in the opposite small region, and 256 on the small parity. Lift the columns to modulus 256. In addition to the row cuts, budget 8 and 4 columns per row respectively for 96 and 192 and one column per row for 256. Each twelve-solve run finished with a negative objective. These trials test one search configuration. They do not prove a limitation on other orders or on other choices of weights.

~~~sh
for word in 0130100 0131100
do
  for cut in 333 555
  do
    python3 -Bu search.py "$NOTE25" "$UPDATE" "$out" "$cut" 12 "$word"
  done
done
~~~
