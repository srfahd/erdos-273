# Five placements if 198 is by 42 and 378 is elsewhere

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 420](../even420V/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`. Write $R_0,R_1$ for the progressions modulo 6 of 30 and 42, and $H$ for the half of 28. Put 150 in $R_0$ and 210 in $R_1$. Let 70 and 210 have the digit of 60 modulo 5. Suppose the classes at 112, 240, 250 and 270 have odd residues, 270 has a private point, and 198 and 330 lie in $R_1$.

**If 378 is absent or outside $R_1$, then 280 lies on $H$, 336 lies in $R_1$ on $H$, 396 and 462 both lie in $R_1$, and 400 has odd residue. Each of these five classes has a private point.**

## First four placements

Use [the sixteen normalized prefixes](../fourOddDV/README.md#proof) with the hypotheses of this theorem at 198 and 378. Put 198 at transformed residue 4 modulo 6. At 378 exclude transformed residue 4 modulo 6, including absence by nonnegativity. Use the same restrictions at 112, 240, 250, 270, 280, 330 and 420. In particular 280 initially has even transformed address and the transformed address of 420 is 0, 4 or 10 modulo 12. The second letter distinguishes B and C for 270 in $R_1$ and D and F for 270 in $R_0$.

Keep the [individual counts, singleton credits and clipping](../small280V/README.md#cases-and-individual-counts), the [mark at 330](../even112DV/README.md#six-simultaneous-requirements) and the [intersection saving with 70, 210 and 330](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1). The individual counts before marks in $R_1$ are at most four at 7 and three at 11 except for the addition at 198 below. At 5 the compulsory length is at most 648 thousandths there. None of the five tested classes has an individual mark at this step.

Use the [simultaneous inequality](../fiveFV/README.md#one-inequality) with the following requirements in transformed coordinates.

| Label | Required residue |
|---|---|
| 280 | 0 modulo 4 |
| 336 | 4 modulo 12 |
| 396 | 4 modulo 6 |
| 462 | 4 modulo 6 |

For each label subtract the maximum price over violations from the initial maximum. The maximum over violations is nonnegative, so it admits absence. If any requirement in a tested group fails, the gain is at least the minimum of the listed differences in that group.

* In A use all four requirements together.
* In P use the first two requirements. For suffixes `P0`, `P1` and `P2` give 198 its third $y=0,1,2$ inside $R_1$, normalized with 126 on third 0. For a transformed address $x\equiv1+3j\bmod27$ there, add one individual condition at 11 on $j\equiv y\bmod3$. This raises the count to at most four. The [high and pure formulas for 330](../exterior60V/README.md#two-steps) apply since the count with its mark is at most five. Recompute the intersection saving with the same individual count. Keep the full maximum over $R_1$ in the price for 198. In `P9` leave 198 unmarked.
* In Q use the last two requirements and leave 198 unmarked.

In `0BL0`, `0CL0`, `0BL2` and `0CL2` use `P0`, `P1`, `P2` and Q. In `0DL2` and `0FL2` use `P9` and Q. All other prefixes use A. All margins are positive, establishing the four placements.

## Fifth placement

Use suffix T on each prefix. Impose all four conclusions in the price maxima. Keep the mark at 330 and add [the rectangle at 462](../markRightFV/README.md#the-rectangle-of-462) to the high and pure terms in $R_1$. The [same comparison](../restore112DV/README.md#three-comparisons) uses the ordinary domains of stage S with no lift reduction. The counts before marking are at most four at 7 and three at 11, leaving 198 and 396 unmarked. Keep the same intersection saving.

The sole requirement tested in T is even transformed parity at 400. Each margin is positive. Removing any redundant one of the five classes preserves the original hypotheses, including privacy of 270. This proves the five private point assertions.

## Verification

The [verifier](check.py) uses [nineteen integer lists](weights.gz). Each B list is also used for C and each D list for F, recalculating prices and physical counts. For a fixed prefix the same P list applies to all its thirds. There are 46 comparisons and 5,784 regional tests with multiplicity per mode. Normalize the base, credit and each difference separately by total regional weight, round each down in units of $10^{-15}$ and add the minimum difference to the base and credit. The smallest final floor occurs at `0DL0A` and is 436272902 in [fast mode](fast.txt) and 436272903 in [signed mode](signed.txt).

The [audit](audit.py) checks [1,447,712 projected addresses and 104,292 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [47,047 individual prices over 91 distinct clipped tests](review.txt).

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
