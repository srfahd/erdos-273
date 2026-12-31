# Locating 240 when 40 and 150 agree modulo 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to place 270](../right150W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose that 40 and 150 agree modulo 5.

**The class of 240 occurs in $R_0$ and has a private point.**

## Cases

Use [the placement of 396 and odd residues for 112 and 240](../more150W/README.md) together with the preceding placements, in particular [336 and 378](../ninth150W/README.md). Deleting a redundant 240 would preserve the hypotheses and contradict the necessity of 240. Thus this class has a private point and cannot be in the progression of 6. Suppose it is in $R_1$.

Use [transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity. Write $H$ and $K$ for the halves with even and odd $t$ respectively. Put 40 on quarter 1, 126 on third 0 of $R_1$ and 270 on ninth 0 of $R_0$. The initial digit of a tag is the quarter of 88. Use 0, 1 or 3 by permuting quarters 0 and 2, transporting descendants. The second character gives the placement of 240 in $R_1$.

* H allows the entire even half of $t$, without marking 240.
* 1 and 3 indicate the eighth of $t$ on which 240 is marked. These suffice for $K$ by interchanging the sibling eighths 1 and 5 or 3 and 7, preserving quarters.
* X takes all of $R_1$, without marking 240.

The tests `0H`, `01`, `03` and `33` need no further subdivision. In the rest we have quarter 1 or 3 for 88 and can move the even eighth supporting 336 to 0 by permuting the two even quarters and their respective pairs of eighths. This preserves $H$, both odd quarters and the imposed placement of 240. The transformed residue of 336 is then 16 modulo 48.

The last digit in these longer tags gives the ninth of 378. Use 0 on the third of 126, otherwise 1, by permuting the other two thirds and permuting ninths within each third. These permutations in $R_1$ leave 270 in $R_0$ unchanged. For `1X` the two possibilities suffice. For `3H` and `31` additionally use the penultimate digit for the third of 198. Thus the two-digit suffix runs over `00`, `10`, `01`, `11` and `21`, since for ninth 0 the other two thirds remain interchangeable. This yields 16 cases.

## Coefficients and prices

Retain the [ninth cut of 70](../ninth150W/README.md) in $R_0$, the grouped pair of 70 and 210 in $R_1$, and the mark of 330 there. Use the same singleton reduction on quarter 1 in $R_0$ and the same mixed saving in $R_1$. Impose the placements above in the prices, retaining only region information for 198, 270 and 378 on the ternary axis.

In $R_1$ add 200 to the nominal length in thousandths at 5 on the indicated eighth of 240 only when the second character is 1 or 3. This gives length at most 648. The [grouped evaluator](../pairedFast/accel.py) retains all four binary ranks for the resulting discounts. For tags longer than two characters add a column at 7 for 336 in eighth 0 and another for 378 on the indicated ninth. As in [the comparison at 396](../more150W/README.md), retain at most four individual columns at 7 for the physical bound and its saving, keeping the complete mixed price list. With four-character tags add a column at 11 for 198 in the indicated third. Use these counts before sorting.

All 16 margins are positive, excluding $R_1$ and proving the claim.

## Verification

The [verifier](check.py) uses [eight lists](weights.gz) and 2,293 regional tests per mode, 508 grouped. The least margin at scale $10^{-15}$ occurs at `3121` and equals 950941265 in [fast mode](fast.txt) and 950941266 in [signed mode](signed.txt). The [audit](audit.py) checks [93,312 nominal placements, 503,552 address projections and 45,468 physical cells](audit.txt) with multiplicity. The [price review](review.py) independently integrates the mixed prices of both large regions. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
