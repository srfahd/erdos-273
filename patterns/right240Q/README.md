# Locating 240 when 88 lies on the half of 28 and 180 lies with 30 on that half

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to separate the two pairs in the progression of 42](../common0Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the quarter of 88 to be zero and the normalized eighth of 112 to be 0 or 2. Let $R_0,R_1$ be the progressions of 30 and 42 respectively and $H$ the half of 28. Thus 180 lies on $H$ in $R_0$.

**The class at 240 cannot lie in $R_1$.**

## Positions

By [the separation of the two pairs](../common0Q/README.md), take the normalized tags `0dLiyueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) with $y=e\ne0$ and $3\mid u$. For each eighth $i=0,2$ of 112 there are two pairs $(y,u)$ in B, two in C and one in each of D and F, and either half $h$ for 396. This gives 24 tags.

Suppose 240 lies in $R_1$. In transformed coordinates use $x=2t$ on the large parity. Use the same price domains as in [the separation of the pairs](../common0Q/README.md#physical-counts-and-prices) with 336 anywhere on $H$ in $R_1$. Require $x\equiv4\pmod6$ at 240. Suffix H prescribes even $t$. Suffixes 1 and 3 prescribe the corresponding eighth $t\bmod8$. Indeed one may exchange the sibling eighths 5 and 1 or 7 and 3 and transport finer descendants along. This preserves the quarter of 88, the prescribed eighth of 112, both halves and all ternary restrictions. There are $24\cdot3=72$ comparisons.

## Physical counts and prices

Write $x\equiv z+3j\bmod27$ in $R_z$. The ordinary counts in $R_0$ vary with $j$ only on ninth 0 in D and F, where 270 acts.

* In $R_0$ on $H$ add 200 thousandths at 5 for 180 on its three ninths in B and C. In D and F take just two ninths of the third of 180, both distinct from ninth 0. Such a choice always exists. Before the increase each selected cell has length 448 thousandths.
* In $R_1$ on a prescribed numeric eighth of 240 add 200 thousandths at 5, omitting that increase wherever the resulting length would exceed 648 thousandths. This marks the single condition from $240=16\cdot3\cdot5$. In H leave 240 unmarked.

For the first rule one may use $j=0,3,6$ in B and C and $j=3,6$ in D and F as representatives. Indeed, whichever two or three ninths are selected, the multiset of the nine rows of cell data, including all binary positions in each row, is the same. In the [physical comparison](../common0Q/README.md#physical-counts-and-prices) these rows are sorted or summed. Neither ternary union applies, the mixed prices only see the sorted discounts, and the [296 additional deductions](../all296DV/README.md) only use $R_1$. This use of representatives makes no assumption that 180 and 270 occupy the same third.

The marks leave at least six ordinary ninths in each progression, so the three smallest discounts agree at each binary rank. Keep ordinary mixed prices for 180 and 240 in full, the original credits and clipped prices in $R_0$, the grouped pair 70 and 210, the mark of 330, the rectangle of 462 and all 296 deductions. The mark at 180 is disjoint from the quarter where clipping applies.

Every margin is positive, which excludes the supposed position of 240.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) shared by B and C, and by D and F. Recompute the prices and physical counts in each comparison. Normalize the base, intersection saving and each increment by the total regional weight, round each down in units of $10^{-15}$ and sum. The 72 comparisons use 8,850 regional tests per mode. The least resulting floor at `0DL21011H` is 21036262510 in [fast mode](fast.txt) and 21036262511 in [signed mode](signed.txt). The [audit](audit.py) checks the permutations at 240, the row multisets for all three positions at 180, the [addresses, cells and deductions](audit.txt). The [price review](review.py) checks [10,857 clipped prices](review.txt) by direct integration. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
