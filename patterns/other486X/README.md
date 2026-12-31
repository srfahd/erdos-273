# Excluding 180 from region 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the quarter theorem](../quarter352X/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The class at 180 lies in $R_0$ on the half of 28.**

## Proof

By [the two remaining placements of 180](../place180X/README.md), it suffices to exclude transformed region 5. Suppose 180 lies there. In the [normalization of the third of 486](../third486X/README.md#the-six-comparisons) the tags `qXLih` give the quarter $q$ of 88, eighth $i$ of 112 and half $h$ of 396. The [comparison at 1008](../mark1008X/README.md#conditional-theorem) excludes `3XL01`. We handle the five remaining triples without restricting 1008.

Use the [common tests after removing 576](../mark1008X/README.md#common-tests), with the following choices made explicit.

* In region 3, delete the four columns of [576 on the wide rows](../pureInterX/README.md#conditional-theorem). Set its price to zero everywhere. The ordinary widths are 31 and three on 27 rows each. Use the [weighted test](../mark1008X/README.md#weighted-test) with 28 full columns and three half-weight columns. Keep the ordinary mixed support of 1008, with no discount for it.
* In region 5, use [the two nested discounts](../third486X/README.md#the-two-discounts). Since 486 occupies the third opposite 180, the heights for 180 and 270 are 27 and nine, with complementary heights 14 and 32. The ordinary price of 180 thus applies before the discounts.
* In the large regions, keep the same marks and intersection saving as in [the placement of 486](../third486X/README.md). Restrict 240 to [residues 0, 6 and 12 modulo 24](../loc240X/README.md), with no mark for it.

Append `sr` to each tag, where $s$ specifies the sixteenth of 352 and $r$ the eighth of 336. A 9 means that no finer restriction or mark is used for that class.

| Triple | Suffixes |
|---|---|
| `0XL00` | `09`, `49` |
| `0XL01` | `99` |
| `0XL20` | `09`, `49` |
| `0XL21` | `90`, `92`, `94`, `06`, `46` |
| `3XL00` | `99` |

By [the common quarter](../quarter352X/README.md), whenever we mark 352 it lies in quarter 0, hence in sixteenth 0, 4, 8 or 12. Exchanging the two children of its eighth preserves every other prescribed address. Indeed this swaps residues modulo 32 within one even residue modulo 16, preserving all odd coordinates. The two small regions are untouched. Thus $s=0,4$ suffice. Impose residue $2s$ modulo 16 in the projected address and add one individual condition at 11 on sixteenth $s$ in both large regions.

By [the placement of 336](../half336X/README.md), its eighth $r$ in $R_1$ can be 0, 2, 4 or 6. When prescribed, impose residue $2r$ modulo 16 and add one individual condition at 7 there in $R_1$, truncating to five by [the five-condition comparison](../thirdX/README.md#counting-the-fifth-individual-condition-at-7). Retain the mixed prices of both 352 and 336. The table covers every possibility.

All eleven comparisons give strictly positive margins. This excludes region 5, as required.

## Verification

The [verifier](check.py) uses [eleven lists](weights.gz) and 1,150 regional tests. The smallest normalized floors in units of $10^{-15}$ are 1030857226 in [fast mode](fast.txt) and 1030857227 in [signed mode](signed.txt), both at `0XL0199`. The [audit](audit.py) checks [80 raw placements, 346,192 address projections, 18,864 physical cells and 9,360 high terms](audit.txt) with multiplicity. The [small-region integration](price.py) checks [109,087 mixed prices directly](price.txt). The [clipping check](review.py) recomputes [6,204 prices](review.txt) on quarter 1 of $R_0$.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B price.py "$NOTE25" --signed | diff -u price.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
