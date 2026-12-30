# The quarter of 88 for distinct digits in 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the four simultaneous placements and their hypotheses](../batchDistinctV/README.md#conditional-theorem) with orientation `111`. Thus the geometry is `555T`, 150 is with 30 in $R_0$, 210 is with 42 in $R_1$ and the digits of 70 and 210 at 5 are distinct. Number the quarters modulo 8 so 28 occupies quarters 0 and 2, and 40 occupies quarter 1.

**The class at 88 cannot occupy quarter 1. If 270 is in $R_1$, then 88 occupies quarter 3.** Equivalently, 88 differs from 40 modulo 8 and in the second case agrees with 40 modulo 4.

## Proof

Use [the placement of 270](../unionOdd/README.md), [the three placements in region 1](../unionThree/README.md) and [the four simultaneous placements](../batchDistinctV/README.md). In transformed coordinates impose even parity on 240, 250, 280, 420 and 600. Impose region 1 on 126, 198, 330, 336, 378, 396 and 462. Both 112 and 336 must lie on the half of 28. Only the eighth of 112 will be prescribed within that half.

The first character of each tag gives the region and ninth of 270 as in [the earlier comparisons](../batchDistinctV/README.md#comparisons), taking the third of 126 to be zero. The two digits give the quarter $q$ of 88 and the eighth $i$ of 112 respectively.

| Tags | Region of 270 | Ninth | $(q,i)$ |
|---|---:|---:|---|
| `L10` | 0 | 0 | $(1,0)$ |
| `B10`, `B00`, `B02` | 1 | 0 | $(1,0),(0,0),(0,2)$ |
| `C10`, `C00`, `C02` | 1 | 1 | $(1,0),(0,0),(0,2)$ |

If 88 is on quarter 1, interchange the two even quarters and their respective pairs of sibling eighths as needed to move the eighth of 112 to 0. If 88 is on an even quarter, first transport that quarter to 0. The sibling exchanges inside even quarters then leave the two representatives 0 and 2 for the eighth of 112, according as it is in the same quarter as 88 or the other even quarter. These permutations preserve the half of 336. Transport all finer addresses with them.

Use [the physical counts and prices for distinct digits](../batchDistinctV/README.md#physical-counts-and-prices) with 112 counted in both large regions on its specified eighth. Thus in those formulas $J=[t\equiv q\pmod4]$ and the extra term in $7b$ is $[t\equiv i\pmod8]$. The mixed strips still depend only on $a$. Keep the weighted test in region 3 alongside the ordinary tests. Apply the overlap correction with $d=88$ in `L10` only. All seven comparisons are positive, excluding the stated placements.

## Verification

The [verifier](check.py) uses four weight lists for 735 tests. The C cases reuse the B weights with recomputed prices. The minimum normalized floor in units of $10^{-15}$ occurs in `B00` and equals 2091721983 in [fast mode](fast.txt) and 2091721986 in [signed mode](signed.txt). The [audit](audit.txt) tests all 144 positions of the quarter, eighth and ninth in the excluded branches, 220,304 projections and 16,344 physical cells with multiplicity.

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
