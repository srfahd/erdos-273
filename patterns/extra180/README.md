# Locating 180 in 550T for the other three choices of parities

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The orientation `550T-1010Y` is impossible for `ELL`, `ELS` and `ESL`.** Together with [the exclusion of ESS](../odd180/README.md), this covers all choices of parities for 352 and 448 when 112 lies in the half of 28. Here E is the [normalized placement of 112](../t355/aligned/README.md#address-of-112) and each L or S denotes the large or small parity. Either parity can be assigned to an absent 352 or 448.

## Comparison

Use [the three alternatives at 5](../odd180/README.md#conditional-theorem) with the same physical placements of 10, 28, 30, 40, 60, 70, 100, 112, 126, 150, 198, 210, 250 and 270. The classes defining the geometry are unchanged. Keep all 80 rows in region 0 after the removal for 486, and all 81 in region 1. In every comparison use the [support bound for unlisted moduli](../tail355/README.md#support-before-the-low-primes).

Under G150 use the [same shortened event of 70](../extend355/vertical.md#the-last-four-cells) for caps at 5 up to $448/1000$. This comparison does not fix a location of 180. Under H0 in `ELL` and `ELS` use the saving $1/25$ on eight rows of the even half in the ninth of 270, leaving 180 unrestricted as well.

For H0 in `ESL`, and G270 with any of the three choices of parities, use the following partition. The code `X` places 180 in either small region. The code `zht` prescribes the large region $z$ of 180, the half $h$ of $q$ and the third containing its ternary rows. In region 0 use $t=0$ for the third containing the ninth of 270. In region 1 use $t=0$ for the third of 126. Use $t=1$ for either other third. These alternatives exhaust the [physical histograms](../oct240/README.md#addresses) before any row deletion. The [calculation](confirm.py) includes the contribution of 180 at 5 on its whole support when assigned to a large region. Its low price is still charged once, on a single address. A filename using only the first two digits of this code can supply the weights for either third. The actual coefficients are computed for each third separately.

* **H0 in ESL.** Except in `000`, the class of 180 misses the intersection of the ninth of 270 and the even half. The saving remains available on at least eight rows of that ninth, with no ordinary excess there. Use it only when needed, and only in the test on the even half. In `000` use just the ordinary physical excess. Thus there is no duplication of the saving when 180 meets 270 in the even half.
* **G270.** The [first shortening](../fine70/short.md#the-even-half-of-60) of 70 is available in every case. The position `011` for `ESL` requires a further distinction by the digit of 180.

## The third outside the ninth

Apply the [two alternatives for 180](../odd180/README.md#the-last-address) with 240 unrestricted. In particular no contribution of 240 is used in the compulsory lengths. All its possible addresses are retained in the final maximization. In this calculation the sum of the **counted** lengths at 5 in quarter 1 is exactly $888/1000$ in both sets of rows, irrespective of the physical location of 240. This supplies the same lower bound for the full list and there is no ordinary excess correction in that quarter.

* When 180 has a different digit from the common digit $G$ of 70, 210 and 270, use the same saving of $1/25$ in quarter 1 on eight rows. It follows from 150 meeting a whole digit on one of the two sets of rows or from 180 repeating a whole digit. The [weights](550T-1010Y-ESL-G270-01.gz) for the odd half are sufficient.
* When 180 has digit $G$, omit 70 on all 36 rows of the two disjoint sets in tests entirely within the odd half of region 0. Use the same weights $18/53$ and $35/53$ on the ordinary and shortened mixed prices. The [new weights](550T-1010Y-ESL-G270-011-G.gz) on tests include no overlap saving in this case.

## Verification

The [verifier](confirm.py) enumerates 48 combinations of region, half and third of 180 and the equality flag for its digit whenever splitting by the location of 180. The flag is used only in the final distinction above. The two optional savings for the split cases are added only when an ordinary signed comparison has a negative margin. All signs are checked in rational arithmetic before rounding down.

The [replay](replay.txt) checks 42 comparisons, using 29 files for the weights. It counts 5,082 regional tests with repetitions, including 1,921 double events, and 993 sets of widths. The smallest margin divided by weight and scaled by $10^{15}$, rounded down, is 386,911,573.

Use the [two external inputs](../choice389/README.md#replay) and run from this directory.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

The flags `--fast --paired` enable the optional accelerators. Add `--cross` to compare each modified kernel with the Python computation.
