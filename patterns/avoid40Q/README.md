# Excluding the quarter of 40 for 240 after the paired rows comparison

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate the pair](../zone198DV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111` with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 198 is absent or outside $R_1$.

**The class at 240 lies in the progression of 30 and differs from 40 modulo 8.**

## Proof

By [the progression test](../right240DV/README.md), 240 lies in $R_0$. In the [normalization of the paired rows](../height55DV/README.md#the-44-comparisons), the quarter of 88 is 0 and the eighth of 112 is 0 or 2. Quarter 1 of 40 consists of transformed addresses $x\equiv2\bmod8$. Its intersection with $x\equiv0\bmod6$ in $R_0$ is $x\equiv18\bmod24$.

Use the [physical counts and clipped prices for locating the pair](../zone198DV/README.md#the-ninth-of-378), omitting the individual condition of 378 but keeping its full price and its placement in $R_1$. Keep the rectangle of 462 and the mixed intersection saving at 70, 210 and 330. Use [the required addresses at 352 and 400](../quarter55DV/README.md) and transformed region 5 for both 198 and 396, with their ordinary separate prices there. At 240 require transformed residue 18 modulo 24, without a physical mark. It remains an optional member of the clipped price calculation.

The eight prefixes `0dLi` use B, C, D or F at 270 and $i=0,2$ at 112. All eight margins are positive, excluding the proposed address.

## Verification

The [verifier](check.py) uses [four lists](weights.gz) in 550 regional tests per mode. It uses each B list also for C and each D list also for F with the appropriate physical counts. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floors at `0DL2` are 90933151040 in [fast mode](fast.txt) and 90933151041 in [signed mode](signed.txt).

The [audit](audit.py) checks [251,776 projected addresses and 12,276 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks [6,721 prices on thirteen distinct clipped tests](review.txt) by direct integration. Use the [external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
