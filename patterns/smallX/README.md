# Private cells when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the support theorem](../supportX60V/README.md#conditional-theorem) and suppose 270 is even. Use the same [transformed regions](../routes389/README.md#proof) and the [555T row and column selections](../columns1100/README.md#simultaneous-rows-and-columns). A private cell of a class contains at least one private point of the class. Cells are pairs of residues modulo 256 and modulo 243.

If a class in the following table lies in one of the two small regions, the entry is a lower bound for its number of private cells there.

| Modulus | Region 3 | Region 5 |
|---|---:|---:|
| 270 | 97 | 97 |
| 540 | 113 | 112 |
| 198 | 494 | 494 |
| 396 | 410 | 411 |
| 180 | already excluded | 960 |

**Every listed label placed in region 3 has transformed address 3 modulo 9. If 180 is in region 5, its private points occupy at least 21 rows modulo 243. Thus an active 108 meeting the grid in that region must have a different address modulo 9 from 180.** The table concerns all private points in the full covering, before any deletion.

The [separate proof locating 198](../loc198X/README.md) rules out either small region for that class. The estimates here use only the earlier eight lists. A [further comparison](row396.md) forces 108 to have a private point if 180 or 396 is in region 5.

## Proof

Use the [eight comparisons](../supportX60V/README.md#proof), including their prescribed positions of 112 and 378. For each listed label $n$ independently, remove its contribution and charge it directly on its private cells. No listed label occurs in the prescribed physical counts at this stage. All the previous hypotheses and placements are taken from the **original** covering. We need no covering hypothesis after deletion.

Write $g$ for the demand minus all charges in the comparison and $M_n$ for the maximum price at $n$, in the same units. The corresponding lower bound before charging any private cells is $g+M_n$. Indeed all the old price bounds for the other labels apply to sublists by increasing differences. Equivalently assign price zero to the deleted label and retain the other prices. A point uncovered on deleting $n$ is private to $n$.

On a private cell the residual class requires one digit of a single low prime $p$, namely 5 at 270, 540 and 180, and 11 at 198 and 396. The [low-prime measure](../rederive339/README.md#pair-loss) selected using the other labels has mass at most $1/(p(1-\delta_p))$ on such a digit. Later prime choices preserve the earlier marginals. Thus we can pay, in a test of weight $w$ with cap $\delta_p$,

```math
\frac{w}{256\cdot243\cdot p(1-\delta_p)}
```

per selected private cell. This uses the union bound after evaluating the existing loss for the other labels. An uncovered point where the label is not private is impossible. No new high or pure terms are needed.

Let $L,L'$ be the sums of this unit cost over the ordinary and [half-weighted](../fifth180V/weighted3.md) tests of region 3, respectively, and $J$ the sum over region 5. We have used weight one within a cell for $L'$, an upper bound. The cost of the private cells must be at least $g+M_n$. Divide by $L+L'$ or $J$ and round up to get the corresponding bound in the table. The calculation uses the ceiling or the exact integer if the ratio is integral.

In region 3 the [normalized frame](../routes389/audit.py) leaves only third 3 modulo 9 with columns $7,11,15$ modulo 16 and third 6 with just column 11. Each label on the list selects one third because $9\mid n$. Suppose it is on the narrow third 6. There are at most $h=9$ active rows there for 270 or 540 and $h=27$ for the others. The ordinary test selects only three columns on each narrow row and the weighted test uses at most sixteen columns there, each with weight one half. Hence the cost is at most $h(3L+8L')$. All forty comparisons give

```math
g+M_n-h(3L+8L')>0.
```

This rules out the narrow third. In particular 198 and 396 placed together in region 3 have the same address modulo 9. Their digits at 11 must differ, since the free part of the class at 396 would otherwise be contained in 198.

Finally the region 5 tests use just 47 columns on each of 41 rows. The minimum of 960 for 180 in fact holds on the selected cells, so at least 21 rows are needed. A present 108 in the same third has one ninth there. Its binary condition is the half modulo 4 containing every free point if it meets the grid. In that case all nine rows of that ninth are removed, leaving at most 18 rows of this third, a contradiction.

## Reproduction

The [verifier](check.py) uses the four preceding lists with all eight geometries. The smallest excess over the narrow-row cost in units of $10^{-15}$ after normalization is 16711368383 in [fast mode](fast.txt) and 16711368384 in [signed mode](signed.txt).

After the preceding theorem, with the [external inputs and evaluators](../grouped40V/README.md#verification), run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
