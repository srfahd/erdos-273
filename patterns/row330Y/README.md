# One missing row in region 0 of 330T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates and [tuple `330T`](../thirds0103/status.md#counting-the-remaining-assignments), **at least one of 40 and 100 agrees with 28 modulo 4**.

Suppose they both differ. As in [the orientation calculation](../loc1110Y/README.md) only `1110Y` remains. Use [the three codes for 180](../next180Y/README.md#reductions) and both possible regions of 750, which is on the large parity with a private point and so avoids the progression of 6. Keep the two compatible charges at 336, at addresses 4 and 16 modulo 24, and do not add a physical length there.

## Lengths and credits

Use the [geometry after deleting a row for 486](../allT/README.md#reduction-and-comparisons). Region 0 has 80 retained rows and region 1 has 81. Use [the physical sums](../next180Y/README.md#physical-calculation) with the length of 750 in whichever region contains it. For 750 in region 1 this is [the increment of eight thousandths](../away750Y/README.md#adding-two-physical-lengths) with 400 left unmarked and unrestricted. All mixed discounts include this length. Use the same high and pure bounds and the same counts outside the common digit as in the joint calculation.

To see the effect of deleting one row, expand each ternary ninth nine times. For each high or pure binary band, removing one copy of the least value gives an upper bound for the retained order statistics. The inner bound uses the maximum, the outer high average uses the smallest 53 retained entries, and the pure average uses all 80. The mixed discount calculation uses lower bounds, deleting a largest value and using the first entry and the mean of the largest 53 retained entries respectively. For ordinary excess discard a largest row sum. These separate bounds hold for any common choice of the deleted row.

Write $Y$ for the ninth of 270 and $e=1$ for 750 in region 0, zero otherwise. At least eight of the nine rows of any specified ninth survive. For a test in region 0 of weight $v$ and cap $i/1000$ at 5 use the factor

$$
\frac{8v}{24\cdot81\cdot(1000-i)}
$$

for each of the following additional credits on a quarter contained in the test. The denominator uses 81 because a row keeps its original absolute weight.

* In `000` take 40 in each even quarter on $Y$. The [two digits of 180](../G180Y/README.md) and [two digits of 270](../G270Y/README.md) are those of 40 and 100. If they agree they repeat a whole digit. Otherwise one covers 150. The nominal sum is $848+8e$.
* For 270 with the digit of 40, take $112-8e$ on quarter 1 of $Y$, increasing the credit to 200 after ordinary excess.
* For 270 with the digit of 100, take 80 on quarter 3 of $Y$ from 100 and 150. In tests containing both odd quarters increase this to $88+8e$. Indeed each of the leaves at 250 and, when $e=1$, 750 repeats a whole digit in this cell if outside the digit of 40. Otherwise it repeats 40 on quarter 1 of a different ninth, where again at least eight rows survive.

Every credited cell retains at least 800 thousandths after subtraction. Thus [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds) applies. Take the smaller of the two totals for the digit of 270 after summing over tests. The even credit in `000` is common to both alternatives. These additional credits use eight rows even when the ordinary excess calculation itself permits more.

The four strings at 112, 352 and 448, the three codes for 180 and the two regions for 750 give [24 positive margins](replay.txt). Each contradicts the required nonpositive margin for a cover.

## Reproduction

The [verifier](verify.py) uses 24 vectors with 2,114 regional tests, including 700 grouped events. The minimum normalized lower bound rounded down at scale $10^{15}$ is **23,903,636,831**. Each row gives the string, code, region of 750, test and grouped event counts and margin.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with those flags to verify the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
