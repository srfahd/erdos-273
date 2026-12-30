# The half of 420 if it lies with 30 and the common digit is that of 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 420](../even420V/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 lies in the progression $R_1$ of 42 and the classes at 70 and 210 agree with 60 modulo 5. Write $H$ for the half of 28 and $K$ for the opposite half, containing 60.

**If 420 lies in $R_0$, it must be on $H$.** This holds for every position of 250 and 270 and requires no restriction on 112 or 280.

## Proof

By [the location theorem](../even420V/README.md), 420 lies in $R_0$ or $R_1$. Suppose it lies in $R_0$ on $K$. Require its [transformed address](../routes389/README.md#proof) to be 6 modulo 12. Leave 280 and 112 unrestricted. Use the [same comparison as in the parity calculation](../small280V/README.md#cases-and-individual-counts), with the same individual counts, omission of 70 in $R_0$ on $K$, the pair throughout $R_1$, and the [clipped prices in quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0). Neither 280 nor 420 contributes to the compulsory counts or marks. Thus their address restrictions affect only their respective price maxima.

Use the same normalizations. In each tag the first character is the quarter of 88, one of 0, 1 or 3 after exchanging quarters 0 and 2 as necessary and transporting all finer placements. This preserves $H$ and $K$. The second character records the contribution of 270.

| Case | Location |
|---|---|
| X | Even, absent or removed as redundant |
| B | In $R_1$ on the third of 126 |
| C | In $R_1$ outside that third |
| D | In $R_0$ on the digit of 40 or 60 |
| F | In $R_0$ on the digit of 100 and 150 |

The remaining digits of 270 in $R_0$ allow its removal because 10 or 30 already covers it. In D delete the contribution of 270 on its ninth in quarter 1, where both 40 and 60 are active. Retain the nominal length elsewhere even if a further deletion would be possible. For the third character take S for an absent or even 250 and L for an odd 250.

For each of the 30 tags use the list indexed by its first character, except for `0DL`, which has its own list. Recompute the prices and physical counts in each case. The positive margins contradict the comparison required of a cover.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) over 2,289 tests with multiplicity. The smallest normalized floor occurs in `0DL` and is 2932901863 in [fast mode](fast.txt) and 2932901863 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [944,160 projections and 47,970 cells](audit.txt) with multiplicity. A [literal integration](review.py) checks [20,163 prices on 39 clipped tests](review.txt).

Use [the external inputs and evaluators](../even420V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
