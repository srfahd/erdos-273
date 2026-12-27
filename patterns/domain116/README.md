# A reduced domain at (11,6) with unrestricted mixed placements

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the [case 339 setup](../case339/README.md), the [test at 22](../adaptive339/README.md) and the [weighted comparisons](../halves339/README.md#combining-the-tests). We use the comparison hypotheses, low remainders, high cell bounds and assignment inequalities from the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all these inputs.

In the translated coordinates, assume even 10 and residues 1, 1, 3, 2, 5, 11, 6 at moduli 4, 6, 12, 16, 18, 36, 72 respectively. Index an even region by its residue modulo 3. Half 0 or 1 indicates residue 0 or 2 modulo 4 respectively. Suppose the following constraints hold on any of the listed classes that occur.

| Constraint | Moduli |
|---|---|
| Odd | 108 |
| Half 1 | 256 |
| Region 0 in half 1 | 96, 768 |
| Region 0 in half 0 | 192 |
| Region 0 | 162, 486 |

Under the stated inputs these constraints exclude a cover. Missing classes in the table may be inserted with compatible addresses. The result allows every mixed placement consistent with the earlier necessary parities and allows the high charges to vary. It leaves other choices of these pure labels open.

## A selected domain

As in [the reduction to three representatives](../residual339/README.md#reduction-to-three-representatives), relabeling ternary digits on odd numbers preserves classes of every allowed modulus because each modulus is even. Among odd integers only 35 modulo 36 survives the prescribed classes. If 108 misses that set we may move it into the set. Otherwise it already has residue 35, 71 or 107 modulo 108. A permutation of the third ternary digit on odd numbers allows us to take residue 35.

Use binary columns modulo 256 and ternary rows modulo 243. After removing the prescribed classes at 4, 6, 12, 16, 18, 36, 72 and the seven classes in the table, select a subset of the surviving positions as follows. In region 5 (odd, residue 2 modulo 3) there remain 64 columns on 18 rows. No other odd region survives. In even regions 1 and 2, keep 64 columns in half 0 and 47 in half 1 throughout all 81 rows. In half 1, the classes at 16 and 256 remove at most 16 columns and one further column.

In region 0, the classes at 162 and 486 remove at most three rows and one row respectively across both halves. Select 77 surviving rows. Among them at least 50 avoid the row group 6 modulo 9 of the class at 72. Choose 50 of these as wide rows. On the other 27 selected rows we may discard the columns 6 modulo 8 even if 72 does not require this.

* In half 0, only 192 acts on the columns, removing four. Keep 60 throughout.
* In half 1, 16 leaves 48 columns. Moduli 96, 256 and 768 remove at most 8, 1 and 1 of these respectively. The 50 wide rows have at least 38 common columns. On the other 27 rows, discarding the columns 6 modulo 8 removes at most 32, leaving at least 6. Keep 6 common columns on these rows and extend them to 38 on the wide rows.

The [geometry check](geometry.py) counts all the possible projected losses. These dimensions give the following sizes on the period 62208.

| Region | Half 0 | Half 1 | Whole |
|---|---:|---:|---:|
| 0 | 4620 | 2062 | 6682 |
| 1 or 2 | 5184 | 3807 | 8991 |
| 5 | | | 1152 |

The whole region 0 has width 98 on 50 rows and 66 on 27 rows. We apply the [domain transfer lemma](../case375/README.md#domain-transfer-lemma) on each whole region and even half. Its mixed and high profiles need only the sorted widths. The [canonical domain](shape.py) represents these widths. Every remaining pure maximum is instead computed on the larger domain modulo 432, before removing 96, 162, 192, 256, 486 and 768. This bounds the price without assuming particular higher digits in any selection.

## Exhaustion

The earlier tests require even 22, 28, 30, 40, 42 and 60. Split on the halves at 28 and 40. When needed, split in order on regions at 30, 42, 60 and 66, then on the half at 60. For 66 insert it if absent and move any odd assignment outside region 5 to region 5 since it acts on no selected positions. The choices at 66 are therefore 0, 1, 2 and 5, and those for the first three splits are 0, 1 and 2. Until a split selects region 1 or 2, it suffices to take 1 for the two possibilities. Indeed swapping the first ternary digits 1 and 2 on even numbers preserves all the prescribed addresses and all preceding choices and maps every allowed class to one of the same modulus.

At each leaf use the [same rational weighted estimates](../halves339/README.md#combining-the-tests) with high charges shared between the three tests of each even region. All remaining allowed assignments and high charges are maximized over in the verification of each leaf. The [checker](check.py) requires a certificate at each leaf and a positive margin. Each stored margin in the table below is multiplied by $10^{15}$ and rounded down.

| Halves at 28 and 40 | Leaves | Region tests | Assignment bounds | Minimum |
|---|---:|---:|---:|---:|
| (0,0) | 14 | 1427 | 20 | 15150094379 |
| (0,1) | 9 | 952 | 8 | 20935012081 |
| (1,0) | 9 | 909 | 14 | 20285090600 |
| (1,1) | 2 | 197 | 6 | 134294266241 |

All 34 leaves give strict contradictions. Counting the two halves at each of 28, 40 and 60, the three regions at each of 30, 42 and 60 and the four choices at 66, the trees cover $2^3\cdot3^3\cdot4=864$ allocations before taking symmetry into account. [paths.py](paths.py) separately checks that each allocation has exactly one representative leaf and that every certificate file is used.

## Replay

Set NOTE25 and prepare the optional accelerators as for [domain110](../domain110/README.md#replay). In this directory run

~~~sh
python3 -B geometry.py
python3 -B paths.py
python3 -Bu check.py "$NOTE25" --fast
~~~

Compare [geometry.txt](geometry.txt), [paths.txt](paths.txt) and [replay.txt](replay.txt). Omit `--fast` for slower pure Python low prices. The optional [search](search.py) uses floating point and has the same dependencies as domain110. A file name records twice the half at 28 plus the half at 40, an underscore and the sequence of region and half choices in split order. To generate new candidates in a temporary directory, run

~~~sh
for i in 0 1 2 3
do
    python3 -Bu search.py "$NOTE25" "/tmp/t${i}_" "$i"
done
~~~
