# The thirds of 126 and 378 when 112 and 88 occupy opposite quarters of the same half

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the third of 396](../meet02DV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The quarter $q$ of 88 and the eighth $i$ of 112 in the normalization are $q=0$, $i=2$.

**The residues of 126 and 378 agree modulo 18 and differ modulo 7.**

## Proof

Use [the coincidence of the thirds of 198 and 396](../meet02DV/README.md) in this case. In the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh` this gives $y=e$. Suppose the ninth $u$ of 378 lies outside third 0 of 126.

Use [the 42 positions in the other even quarter](../meet378DV/README.md#proof), replacing $i=0$ by $i=2$. This gives the same 8, 18, 8 and 8 choices of $y,u,e,h$ in B, C, D and F respectively. The location of 336 follows here from [the comparison with 296 deductions](../all296DV/README.md). On the large parity write $x=2t$. Append the eighth $r$ of 336 to each of the 42 positions. Since 336 lies on the half of 28 in $R_1$, its eighth is even. Exchange sibling eighths 0 and 4 when necessary, carrying all descendants, to make $r$ one of 0, 2 and 6. This preserves the eighth of 112 at 2, the quarter of 88 at 0, the other halves and quarters and every ternary digit. There is no prescribed eighth at 400 or 352.

Start with [the preceding comparison in this quarter](../meet02DV/README.md), applying the union at 126 and 378 in every test in $R_1$. Keep 198 and 396 separate. Restrict 336 to transformed residue 4 modulo 6 and $2r$ modulo 16. In $R_1$ add one individual condition at 7 on eighth $r$. The count there is

```math
b=1+[t\equiv0\bmod2]+[t\equiv2\bmod8]+[t\equiv r\bmod8]+[j\equiv0\bmod3]+[j=u].
```

Since $3\nmid u$, the last two indicators cannot both equal 1 and $b\le5$. Apply the same physical comparison and intersection credit with this count. Omit 336 from the 296 individual deductions, leaving 295. Keep the original mixed price of 336 in full.

The positive margins contradict the assumed location of 378. Equality modulo 18 now follows from the equal thirds in $R_1$. If the residues also agreed modulo 7, the class at 378 would be contained in the one at 126, contrary to [the private point at 378](../tail378X/README.md#conditional-theorem).

## Verification

The [verifier](check.py) uses [twelve integer lists](weights.gz), one for each pair B/C or D/F, each half $h$ of 396 and each normalized eighth $r$ of 336. Recompute all prices and deductions for each of the 126 tags. Normalize the base, intersection saving and individual deductions separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 17,339 regional tests per mode. The least resulting margin in both [fast](fast.txt) and [signed](signed.txt) arithmetic is 3747092494 in `0DL212106`.

The [audit](audit.py) checks [the positions, counts and deductions](audit.txt) independently. The [price review](review.py) checks [144,243 union and 5,687 clipped prices](review.txt) by direct integration. Use [the same external files and evaluators](../even420V/README.md#verification) from this directory, with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
