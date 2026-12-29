# Necessary classes and nine parities in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In all nine tuples **each of the following 26 moduli occurs with a private point**, with the additional parities indicated.

| Original residue | Moduli |
|---|---|
| Odd | 180, 280, 420, 490, 630, 750, 1050 |
| Even | 432, 576 |
| No parity assertion in this calculation | 196, 240, 400, 540, 600, 640, 660, 672, 700, 756, 768, 810, 990, 1008, 1152, 1296, 1320 |

Some of these necessities already follow from earlier arguments, including [180, 240 and 420](../thirds0103/status.md#restrictions-throughout-f1). The parity conclusion for 432 and 576 extends [the earlier result for odd 256](../pure576/README.md#conditional-theorem) to even 256 under the present assumptions. We do not extend the earlier numerical lower bounds on their numbers of private points.

## Bounding a union of alternatives

Use [comparison F](../digit1110Y/README.md#the-three-alternatives) on its four strings in each tuple. In particular use the omitted part of 70 in region 0, the shared digit with 210 in region 1, the physical marks of 198 and 378, and the regional restrictions on 330, 378 and 396. Keep 336 unrestricted in the first stage. None of the 26 labels in the table has a prescribed price address or supplies a compulsory physical length in this calculation.

For each of those labels $m$ let $d=\gcd(24,m)$ and let $L_m(r)$ be its weighted charge summed over all tests meeting the single transformed address $r\bmod d$. This uses the ordinary [address maximum](../loc1111/README.md#proof) for mixed labels and the corresponding weighted geometric charge for pure labels. Both enter the low sum at the common scale $S$. Write $M_m$ for the maximum of these quantities. Omitting $m$ saves $M_m/S$. Requiring transformed parity $e$ saves

$$
\frac{M_m-\max_{r\equiv e\bmod2}L_m(r)}{S}.
$$

The transformed parity is opposite to the original one. In particular, even transformed addresses represent original odd classes. Restricting one address does not change any other price in these tests. A redundant label may first be removed since the assumptions on the cover are preserved. Apply all previously established structural conditions to the resulting cover.

1. For each string take the **minimum** of the 26 absence savings and the seven savings from contrary parities for 280, 420, 490, 630, 1050, 432 and 576. Subtract this minimum once from the ordinary charge. A cover violating any one of these 33 assertions would satisfy the resulting inequality. The margin is positive in every string, ruling out the union. This includes absence and proves the private-point assertion.
2. Now impose the seven parities just established and the [address of 336](../why336Y/README.md) in region 1 in the half of 28. Its only possible transformed addresses modulo 24 are 4 and 16. Test 750 on the original even parity.
3. Retain the same restrictions and also require 750 on the original odd parity. Test 180 on the original even parity.

For steps 2 and 3 the reductions concern different labels whose charges were previously maximized separately, so we add them. Both steps have positive margins everywhere. As a consequence, [the restriction on 180 in region 0](../odd180Y/README.md) leaves only the half of 28 there or a position in region 1. Also, 420 is in a large region. Of the 36 nominal small-region positions of 420 over the nine tuples in `1110Y`, six had been excluded by [earlier projections](../more420/projections.txt). The [joint count](../thirds0103/remaining.txt) removes 30 additional assignments when recording 420.

## Verification

The [verifier](verify.py) uses the 36 digit vectors and 20 further vectors, four for step 2 and sixteen for step 3. The [transcript](replay.txt) evaluates 108 vectors counting reuses, with 10,043 regional tests, 3,981 double events and 1,260 bounds. The last column before each stage summary counts alternatives handled by the same evaluation. The minimum normalized margins in order, scaled by $10^{15}$ and rounded down, are **1,384,318,617**, **5,572,325,787** and **28,232,525,662**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
