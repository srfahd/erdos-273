# A single placement of 240 with 42 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class at 150 lies in the progression $R_0$ of 30 modulo 6, that at 210 lies in the progression $R_1$ of 42 and the digits of 70 and 210 modulo 5 are distinct.

**If 240 lies in $R_1$, then 240 and 40 agree modulo 8, and 88 and 352 both occupy quarter 3.** In particular 352 occurs in this case. Here the quarter of 40 is 1 and the half of 28 consists of quarters 0 and 2. Both 88 and 352 are on the half opposite to 28.

## Proof

Use [the placement of 270](../rightDistinctW/README.md) in $R_0$. Suppose 240 lies in $R_1$. Keep the earlier [simultaneous placements](../batchDistinctV/README.md) except for the parity of 600, which was conditional on 270 in $R_1$. We impose no restriction at all on 600.

Use transformed coordinates $x=2t$ on the large parity, $x\equiv z+3j\bmod27$ on $R_z$. By independent ternary permutations put 270 on ninth 0 of $R_0$ and 126 on third 0 of $R_1$. The first two digits $q,i$ give [the normalized quarter of 88 and eighth of 112](../rightDistinctW/README.md#proof). The final digit $e$ specifies the eighth of 240, with 8 denoting any even eighth. Keep the eighth of 336 free on the half of 28 within $R_1$.

| $q,i$ | Choices of $e$ |
|---|---|
| 0,0 | 1, 3, 8 |
| 0,2 | 1, 3, 8 |
| 1,0 | 1, 3, 8 |
| 3,0 | 0, 1, 2, 3, 4 |

For the comparison `301` only, suppose 352 is absent or not on quarter 3. Thus restrict the price of 352 to $x\not\equiv6\bmod8$ in that comparison alone, assigning a nominal such address for absence. The sibling exchanges $1\leftrightarrow5$ and $3\leftrightarrow7$ preserve the entire quarter of each class and permit the representatives 1 and 3. In the last row, the sibling exchange $2\leftrightarrow6$ also preserves the positions of 88 and 112, so 2 represents both choices. Carry descendants along in each case.

Keep [the same physical bounds](../rightDistinctW/README.md#proof). There is no mark for 336. For 240 use the stated price domain throughout. When $e\ne8$, mark its digit at 5 on its eighth. In full, with $a$ the individual length at 5, use

```math
\begin{aligned}
1000a &=208+240[z=0]+40[t\text{ odd}]+200[t\equiv1\bmod4]\\[2pt]
      &\quad +200[z=0][t\text{ even}]+200[z=0][j=0]
                  +200[z=1][t\bmod8=e].
\end{aligned}
```

In $R_0$ the length is at most 888 thousandths. As in [the previous orientation 101 comparisons](../batchDistinctV/README.md#physical-counts-and-prices) use the ordinary cap at 800 in the high and pure bounds and no overlap credit. In $R_1$ the length is at most 648 thousandths. Recompute [the two strips for the union of 70 and 210](../unionR1L/README.md#union-in-region-1) using the new physical lengths. The rank-zero coefficients $U-T$ and $T-v$ use $T=\min(U,2v)$ and are constant across the ninths for each fixed eighth. Use [four binary strips](../spot240/four.py) in fast mode since the mark at 240 can distinguish rank three from the higher ranks. Retain the high and pure bounds for 330 and 462. There is no additional mixed intersection credit.

The fourteen positive comparisons leave only $q=3$, $i=0$ and $e=1$ after normalization, with 352 on quarter 3, proving the assertion.

## Verification

The [verifier](check.py) uses [fourteen integer lists](weights.gz) with 1,733 regional tests per mode. The least resulting floors in units of $10^{-15}$ occur in `303` and are 713121577 in [fast mode](fast.txt) and 713121582 in [signed mode](signed.txt). The [audit](audit.py) checks [30,672 excluded and 432 remaining placements](audit.txt), 440,608 projected addresses, 36,828 physical cells and the two strips. The [separate check](review.py) compares both evaluations of the union prices with direct integration and reviews the pair caps on the profiles used. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu review.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "review-$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
