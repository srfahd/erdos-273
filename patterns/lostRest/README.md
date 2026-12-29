# Twelve remaining geometries with deleted rows for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). A covering with word `0101100` admits **none of the twelve geometries in the table below**. They account for 1,092 nominal placements of the six labels 108, 162, 486, 96, 192 and 256.

## Regions and prices

Use the [geometry partition](../loss0100/README.md#geometry) and the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns). In each large region $z$ remove $d_z$ rows out of 81. A removed row corresponds to a ternary residue modulo 243. All remaining rows have width 128 before binary subdivision. The entries in the second column give $d_0,d_1$. The last two columns give the minimum normalized floors over the 21 comparisons for each geometry in units of $10^{-15}$.

| Geometry | Rows removed | Placements | Minimum case | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---|---:|---|---:|---:|
| 0S | 3, 0 | 256 | 111C | 19117226977 | 19117226977 |
| 00 | 4, 0 | 128 | 111C | 10657575062 | 10657575062 |
| 01 | 3, 1 | 128 | 111C | 36548957295 | 36548957296 |
| 1S | 0, 3 | 256 | 111C | 20247834729 | 20247834729 |
| 10 | 1, 3 | 128 | 111C | 44263288671 | 44263288671 |
| 11 | 0, 4 | 128 | 111C | 32840701717 | 32840701717 |
| 330 | 1, 0 | 32 | bQ2 | 169282418 | 169282419 |
| 550 | 1, 0 | 32 | bH1 | 3735688075 | 3735688076 |
| 331T | 0, 1 | 1 | bQ1 | 2187247100 | 2187247101 |
| 331D | 0, 1 | 1 | bQ2 | 335027277 | 335027277 |
| 551T | 0, 1 | 1 | 000 | 2393469600 | 2393469600 |
| 551D | 0, 1 | 1 | 111A | 19493512809 | 19493512810 |

* In the first six geometries, the first digit places 162. It removes three rows there. The second digit places 486, removing one row at a large destination. For S keep 486 in the price list, with either small destination allowed. If two deletions overlap, discard additional rows to achieve the stated counts. The small regions use their original grid modulo 144. Labels 96, 108, 192 and 256 retain all their prices.
* In 330 and 550, 108 and 162 occupy the small region indicated by the first digit. Remove twelve of its widest rows. The label 486 removes one row of region 0. Keep 96, 192 and 256 in the price list.
* For 331 and 551 with suffix T or D, make the same twelve small-row deletions. The label 486 now removes a row of region 1. In the opposite small region, 96 and 192 remove twelve columns. In T, 256 removes an additional column in both small regions. In D keep its price on the large parity.

## Local inequalities

By [agreement at 5 after row deletions](../unionLossR1/README.md), 70 and 210 share a digit at 5 and differ modulo 7. Use [the 21 position cases and physical lengths](../lostBO/README.md#domains-and-cases) for each geometry. These consist of the seven orientations 000 to 110, the three cases A to C in orientation 111, the small placement S of 270, three ninths L0 through L2 in region 1, and the seven positions of 112 and 88 when 270 is in region 0. At no point do we fix the third of 198. Thus in L the normalization of 126 and the relative ninth of 270 suffice.

For a fixed binary test and band let $v_1\le\cdots\le v_9$ be the factors on the nine ternary ninths, each repeated nine times before deleting $d=d_z$ rows. Use [the deletion bounds](../other210L/README.md#deletions) with the actual $d$ in each region. For high charges use $v_9$ inside and at most

```math
\frac{9\sum_{i=1}^{6}v_i-dv_1}{54-d}
```

outside. For a lower bound on the mixed discount at 5 use the minimum inside and the sum of the largest 54 original entries less $dv_9$, divided by $54-d$, outside. For pure upper bounds use the maximum when 9 divides the modulus. Otherwise use the original sum less $dv_1$, divided by $81-d$. For the physical credit remove $d$ copies of the largest row credit from the full sum. These estimates allow the extremal deletion to differ between bounds. They follow by ordering all 81 entries and observing that $d\le4$ is less than the multiplicity of each ninth. Each single-eighth test has $81-d$ rows of width 16 and no binary rank below 4. All prices and demand terms are recomputed for the current domains.

## Verification

The [manifest](weights.txt) selects 121 files, 79 local, with one entry per geometry and case. The [verifier](check.py) uses 25,474 regional tests including 6,345 with grouped prices. The [independent audit](audit.txt) enumerates 1,092 nominal placements, checks 7,955,724 projected residues and reconstructs 5,026 profiles by literal sorting. It checks the unaltered small-region prices against the grid modulo 144. The smallest floors occur in 330-bQ2 and agree with a separate run of the original grouped calculation. All 252 comparisons contradict the nonpositive bound required for a covering.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). The archived runs use the [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use the original routine for the entire table. The last command in the loop replays the minimum with that routine.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 4 --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 1 --minimum
done
~~~
