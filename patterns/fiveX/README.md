# Five placements forcing a common third for 198 and 396

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the quarter comparison](../quarterX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, let 150 lie in the progression of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 270 has even residue.

**If 198 and 396 differ modulo 9, then 88 is in quarter 3, 112 is in eighth 0 and 396 is in half 1 in normalized coordinates.** In each of the other five remaining placements the two residues agree modulo 9 and differ modulo 11.

## Proof

Use [the placement of both classes in region 1](../nextX/README.md#conditional-theorem) and [the exclusion of quarter 1 at 88](../quarterX/README.md). Write $q$ for the quarter of 88 and $i$ for the eighth of 112. By [the large-side symmetries](../markX60V/README.md#proof) the remaining pairs $(q,i)$ are $(0,0),(0,2),(3,0)$. Write $h$ for the half of 396, whose transformed residue modulo 4 is $2h$. Both halves occur in the comparison for each of the first two pairs. For $(3,0)$ this proof treats only $h=0$.

Normalize the third of 126 to 0 in $R_1$. Let $y,w$ denote the thirds of 198 and 396, respectively. Their transformed residues modulo 9 are $1+3y,1+3w$. Suppose $y\ne w$. Each row in the table uses all six ordered pairs of distinct thirds, with tag `qXLihyw`. Counts of tests in the table are per ordered pair. Margins are the minima over those six choices in units of $10^{-15}$.

| $(q,i,h)$ | Regional tests | Tests using the union | Minimum margin |
|---|---:|---:|---:|
| $(0,0,0)$ | 151 | 19 | 12084301364 |
| $(0,0,1)$ | 129 | 15 | 24540165182 |
| $(0,2,0)$ | 137 | 8 | 20995045753 |
| $(0,2,1)$ | 153 | 12 | 22676240132 |
| $(3,0,0)$ | 145 | 23 | 34702438056 |

Use the [same comparison for distinct thirds](../quarterX/README.md#when-the-thirds-differ) with these positions. The fourteen [support restrictions](../supportX60V/signed.txt) and those on 280, 420 and 462 remain in force. In particular 270 can occupy either small region. The physical calculation counts 88 on quarter $q$ and 112 on eighth $i$ in each large region. In $R_1$ add one individual condition at 11 on third $y$ and one on third $w$ in half $h$. Varying $q$ and $i$ changes only the physical lengths at 11 and 7 respectively. The individual length at 5 is still at most 448 thousandths in $R_1$ and independent of the third. The individual counts at 7 and 11 before marking are at most four each, since $y\ne w$.

In each test wholly in half $h$ of $R_1$ use the union indicator of ternary height two thirds for the two disjoint supports. Give it the price index 198 and give 396 price zero there. These tests have identical inner and outer discount bands at 5. All other tests retain the previous prices, including the clipping in quarter 1 of the progression of 30. The positions of 88 and 112 leave that clipping unchanged. Recompute the physical coefficients and intersection saving for every ordered pair.

All thirty margins are positive. Even the base lower bounds before adding the intersection saving are at least 5331165144 in the same units. This excludes different thirds for the five rows. In those rows the digits modulo 11 must differ because the two residues [differ modulo 198](../nextX/README.md#conditional-theorem) and both classes lie in $R_1$.

## Verification

The [verifier](check.py) uses [five integer lists](weights.gz) for 4,290 tests including 462 with the union. The [fast](fast.txt) and [signed](signed.txt) transcripts agree. The [audit](audit.py) checks [944,160 projected addresses and 71,928 physical cells](audit.txt) with multiplicity. The [direct review](review.py) integrates [39,809 combined prices and 17,061 clipped prices](review.txt) over 77 and 33 distinct tests respectively. Each upward discrepancy is one unit of the price scale.

Reproduce [the support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
