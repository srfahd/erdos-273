# Necessary odd residues among 66 and 88

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and the [necessity of an odd class at 22](../loss0100/README.md). Work in the original coordinates and write $R_0$ for the progression of 30 modulo 6 and $R_1$ for the other progression among 3 and 5 modulo 6.

**Removing 66 and 88 together leaves an uncovered odd integer.** In particular if either class is absent or even, the other has an odd residue and a private point. The joint assertion alone allows the uncovered point to lie in the intersection of two odd classes.

**If 88 is absent or even**, the class at 42 lies in $R_1$. If 60 is also in $R_1$, then so is 66, and 22 and 66 both have private points there with different residues modulo 22.

## The five words

The [earlier list](../columns1100/frontier.txt), after removing `0130100`, has only two agreement words and sixteen disagreement words. Both agreement words have 66 in $R_1$ and 88 odd. In the disagreement words 30 and 42 lie in $R_0$ and $R_1$ respectively and 22 is odd. The last digit 3 codes an even or missing 88. We exclude

| 60 | 66 | 88 | Words | Files |
|---|---|---|---|---:|
| $R_0$ | Small parity | Small parity | `0100303`, `0100503` | 49 |
| $R_1$ | Small parity or $R_0$ | Small parity | `0101303`, `0101503`, `0101003` | 70 |

As in the earlier comparisons, small parity here means even in the original coordinates. It includes a nominal address for an absent class. If deleting both labels left all odd integers covered, discard any odd classes among them, retaining any even ones. That would give one of the excluded cases. If 88 is absent or even then only `0100003`, `0100103` and `0101103` remain. In the last case suppose 22 had no private point in $R_1$. Put 22 over the old 66 and 66 over the old 22 in $R_0$. This covers all former private points of 22, since 6 already covers the third odd progression. It preserves the other classes, giving the forbidden word `0101003`. Thus 22 has a private point in $R_1$. Since 66 has a private point too, its residue modulo 22 must differ from that of 22.

## Proof of exclusion

Use the [35 geometries](../loss0100/README.md#geometry), including `333D`, `333T`, `555D` and `555T` now with whole-region comparisons. In transformed coordinates charge 10, 22, 28, 40 and 70 in both large regions, 88 in both small regions, 30 and 42 in regions 0 and 1 respectively, and 60 in its indicated region. The filename prefix gives the destination of 66. The letter `J` denotes a common certificate for the two small destinations, 3 and 5. The digit 0 denotes $R_0$. In each file price every label at its most expensive permitted location after combining tests.

For the first line the [discount proof](../loss0100/README.md#a-sharper-comparison) is unchanged because the placements of 10, 30, 40 and 60 are unchanged. For the second line the half occupied by 60 is in region 1. In a large region $z$ put $j=2-z$, counting the active labels among 10 and 30. When 60 lies in this region, the quarter counts are $j,j,j+1,j+2$ or $j,j+1,j+1,j+1$. The same convexity and rank comparison gives the outer discount $(3H_{j+1}-H_j)/2$. In the other region the counts are $j,j,j,j+1$, giving $(H_{j+1}+H_j)/2$. Use $H_j$ on all inner ranks. The average of the outer and inner discounts applies to pure labels of binary valuation one. The [binary audit](../loss0100/audit.py) checks both placements.

For the first line, 21 files work jointly, while 14 pairs of files split the destinations. The [first verification](replay.txt) covers 4,096 tuples by 128 comparisons with 4,032 regional tests. Its minimum normalized margin at scale $10^{15}$ is 611374905. The [independent calculation](confirm.txt) gives 611374906. For the second line 35 files work jointly for 3 and 5, and 35 handle region 0. The [first verification](../even66b/replay.txt) covers 6,144 tuples by 192 comparisons with 5,355 tests. Its minimum is 766909146. The [independent calculation](../even66b/confirm.txt) gives 766909147.

## Reproduction

Use the [same two external directories](../choice389/README.md#replay) and run here. The `check.py` commands accept `--fast` after both paths with the optional integer accelerator.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu ../even66b/check.py "$NOTE25" "$UPDATE"
python3 -Bu ../even66b/confirm.py "$NOTE25" "$UPDATE" 4
~~~

For fresh numerical weights with the [optional solver](../loss0100/search.py) and [numerical dependencies](../priorities/README.md#replay), examples are

~~~sh
python3 -Bu ../loss0100/search.py "$NOTE25" "$UPDATE" /tmp/new66 J-553T
python3 -Bu ../loss0100/search.py "$NOTE25" "$UPDATE" /tmp/new66b --even66b 0-333T
~~~
