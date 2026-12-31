# Four simultaneous placements if 198 lies outside the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 420](../even420V/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`. Write $R_0,R_1$ for the progressions modulo 6 of 30 and 42, and $H$ for the half of 28. Put 150 in $R_0$ and 210 in $R_1$. Let 70 and 210 have the digit of 60 modulo 5. Suppose the classes at 112, 240, 250 and 270 have odd residues, 270 has a private point, and 330 is in $R_1$.

**If 198 is absent or outside $R_1$, then 280 lies on $H$, 336 lies in $R_1$ on $H$, and 378 and 462 both lie in $R_1$. Each of these four classes has a private point.**

## Proof

Use [the placement of 112](../half112DV/README.md), [the parity of 280](../small280V/README.md) and [the placement of 420](../quarter420DV/README.md). In transformed coordinates the allowed addresses of 420 are 0, 4 and 10 modulo 12. The class at 112 lies on $H$. Interchange the two even quarters where necessary, then the two eighths in the quarter of 112, transporting the finer positions. This gives the following normalized pairs of quarter of 88 and eighth of 112.

```math
(q,i)=(0,0),(0,2),(1,0),(3,0).
```

If the quarter of 88 is even, normalize it to 0 first. If it is odd, either even quarter of 112 may be taken to 0 without changing the quarter of 88. Use transformed address $2i$ modulo 16 for 112.

The [four active cases](../small280V/README.md#cases-and-individual-counts) for 270 give tags `qBLi`, `qCLi`, `qDLi` and `qFLi`. In B and C it lies in $R_1$, on or off the third of 126 respectively. The normalization places 126 on third 0 and 270 on ninth 0 in B or ninth 1 in C. In D and F it lies in $R_0$, on the digit of 40 or 60 in D and on that of 100 and 150 in F. A class on 10 or 30 there has no private point. Use ninth 0 of $R_0$ for D and F.

Use the [ordinary individual counts and clipping](../small280V/README.md), with 250 contributing eight thousandths to the length at 5 in both regions, and 112 one individual condition at 7 on its eighth. Retain the singleton credits in D and F. In $R_1$ apply [the mark of 330](../even112DV/README.md#six-simultaneous-requirements) for high and pure terms and [the mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) for the grouped pair 70 and 210 and the mark of 330. The length at 5 is at most 648 thousandths even on the ninth of 270. The individual counts before these marks are at most four at 7 and three at 11. None of the four tested labels contributes an individual condition or mark.

Allow all transformed addresses outside 4 modulo 6 for 198. In the initial maxima of our four labels use only the already known transformed even parity of 280. Apply the [simultaneous inequality](../fiveFV/README.md#one-inequality) to the following requirements in transformed coordinates.

| Label | Required residue |
|---|---|
| 280 | 0 modulo 4 |
| 336 | 4 modulo 12 |
| 378 | 4 modulo 6 |
| 462 | 4 modulo 6 |

For each label take the drop in its maximum cumulative price upon violating its requirement. Take the least of the four drops and add it to the base margin and credits, rounding each term down. All four prices are nonnegative, so any absent label may receive a violating address. Every margin is positive. Removal of a redundant class at any tested label would preserve the hypotheses, including privacy of 270. This proves the private-point assertions.

## Verification

The [eight lists](weights.gz) share B with C and D with F. The [verifier](check.py) uses 1,238 regional tests with multiplicity over sixteen tags. The minimum normalized floors occur at `0BL2` and are 1379037739 in [fast mode](fast.txt) and 1379037740 in [signed mode](signed.txt) in units of $10^{-15}$.

The [audit](audit.py) checks [503,552 projected addresses and 28,692 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [26,884 clipped prices](review.txt) over 52 tests. Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
