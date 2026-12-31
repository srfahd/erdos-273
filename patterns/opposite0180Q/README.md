# The half of 180 when it lies with 30 and 88 occupies quarter zero

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the quarter of 88 to be zero and the normalized eighth of 112 to be 0 or 2. Write $R_0$ for the progression of 30 modulo 6 and $H$ for the half of 28.

**If 180 lies in $R_0$, it must be on $H$.**

## Proof

Use the normalized tags `0dLiyueh` of [the triple comparison](../tripleDV/README.md#the-688-positions). For $i=0$ we have [equality of thirds for 198 and 396](../meet198DV/README.md) and [equality of thirds for 126 and 378](../meet378DV/README.md). For $i=2$ apply [the corresponding equality for 198 and 396](../meet02DV/README.md) and [that for 126 and 378](../meet378twoDV/README.md). Thus $y=e$ and $3\mid u$. With each value of $i$ there are four choices for $(y,u)$ in B, three in C and two in each of D and F. Either half $h$ is allowed. This gives 44 cases.

Suppose 180 lies in $R_0$ on the half opposite to $H$. Apply the [same comparison as in quarter 3](../opposite180Q/README.md#proof) with the actual quarter of 88 and eighth of 112. Use transformed addresses 6 modulo 12 at 180, 0 modulo 4 at 280, 4 modulo 12 at 336, even at 400 and 4 modulo 6 at 462. These use [the placement of 280](../half280Q/README.md), [the placement of 336 for eighth 0](../even336DV/README.md) or [for eighth 2](../all296DV/README.md) and [the parity of 400](../parity400Q/README.md).

Keep the ordinary individual counts with 462 marked, the grouped pair 70 and 210, the mark of 330, the clipped prices, separate credits and the [296 increments](../all296DV/README.md). Neither ternary union applies. Leave 180, 280, 336 and 400 individually unmarked. All margins are positive, excluding the assumed half.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) indexed by $i,h$ and the group B/C or D/F. It recomputes all prices and physical counts. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. The 44 comparisons use 5,892 tests per mode. The least resulting floor at `0DL01011` is 18350898925 in [fast mode](fast.txt) and 18350898925 in [signed mode](signed.txt). The [audit](audit.py) checks [1,384,768 addresses and 69,534 cells](audit.txt) as well as the increments. The [price review](review.py) checks [5,687 clipped prices](review.txt) by direct integration. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
