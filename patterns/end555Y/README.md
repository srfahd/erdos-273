# Finishing 555T in orientation 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In [tuple `555T`](../thirds0103/status.md#counting-the-remaining-assignments), **at least one of 40 and 100 agrees with 28 modulo 4**.

Suppose that both differ. The [preceding exclusions](../severalY/README.md#conditional-theorem) leave only `1110Y-ESL`, code `001`, with 750 in region 0. Thus the third of 180 misses the ninth $Y$ of 270. Take the four even octants $j$ of 336 in region 1 separately.

## The half marks

Both large regions retain all 81 rows in this tuple. Apply the [comparison with 196 and 396](../last333Y/README.md#the-two-half-marks) to this code on the `555T` grid, taking 352 on the small parity and 448 on the large parity. The two half marks use only [necessity of 196](../parityY/README.md) and [396 in region 1](../loc1110Y/README.md), both available here. Use the same price and length rules and the [uniform quarter credit](../last333Y/README.md#a-uniform-quarter-credit). On the transformed large parity write $x=2q$.

* For 196 on the small parity or on odd $q$, leave the half of 396 free.
* For 196 on even $q$, consider both halves of 396 separately.

Unless 196 has even $q$ and 396 has odd $q$, the previous bound with the lesser of the two savings at 810 suffices. For the last pair of halves take address zero modulo 4 at 196 and address 10 modulo 12 at 396, whose charge was already restricted to addresses 4 and 10. Separate the two positions of 810 as follows.

## An additional credit at 810

Write $b_i$ for the coefficient of a thousandth on one ninth in quarter $i$ of region 0, as in the [earlier calculation](../rest333Y/README.md#credits-before-810). Let $L_r$ denote the accumulated charge at 810 for transformed address $r$ modulo 6, $M$ its maximum and $S$ the integer price scale. Outside region 0 subtract $(M-\max_{r\ne0} L_r)/S$ from the low sum. Inside region 0 subtract

$$
\frac{M-L_0}{S}+32b_1+\frac{\min(104b_1,80b_3)}{3}.
$$

In both cases retain the earlier additional credit $\min(104b_1,96b_3)$ at 270. We justify the extra terms for 810 inside region 0.

Write $D$ for the common digit modulo 5 of 100 and 150. The class of 810 adds 200 thousandths throughout a twenty-seventh of region 0. Each credit on that twenty-seventh therefore has one third the weight of the same credit on a ninth. The seven ninths in the uniform quarter credit are chosen outside $Y$ and the ninth of 810.

* **Digit different from $D$.** In quarter 1 the four other digits are covered by 10, 30, 60 and 40. Adding 810 repeats a whole digit and gives 200 of further overlap there. Off $Y$ the nominal sum before adding 810 is 896 and there is no previous credit in the cells used. On $Y$ the previous sum is 1096 and the previous credit is at most 200. Thus in either case the sum after addition and subtraction is at least 896. This gives $200b_1/3$.
* **Digit $D$.** In quarter 1 keep the [ordinary saving of 96](../rest333Y/README.md#using-the-charge-of-810). In quarter 3 the digit of 810 covers the two distinct children at 100 and 150, adding 80 of overlap. If the digit of 270 is also $D$, the twenty-seventh misses $Y$ because 270 divides 810 and [810 has a private point](../parityY/README.md). If 270 uses the digit of 40, its extra credit is in quarter 1 only. Hence no credit in quarter 3 has already used this overlap. There the old nominal sum is at least 696, so the new one less 80 is at least 816. This gives $(96b_1+80b_3)/3$.

The minimum of the two savings gives the formula above. All credited sums satisfy [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds), with unchanged physical widths and mixed prices. All comparisons have positive margins, contradicting the nonpositive bound required of a cover.

## Verification

The [verifier](verify.py) uses six vectors in [20 comparisons](replay.txt). Each line gives $j$, the half or small parity of 196, the half of 396, the vector name, regional test count, grouped event count and normalized lower bound rounded down at scale $10^{15}$. At 196 the code $-1$ means small parity, and at 396 it means either half. The 2,542 tests include 672 grouped events. The minimum margin is **409,782,828**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with them to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

### Independent check of both quarter credits

The [overlap audit](overlap.py) uses 125 points and normalizes the digits of 10, 30, 60, 40 and 100 to 0 through 4, with the two marked children of $D$ at 4 and 9 modulo 25. For each of the two digits of 270 and each ordered pair of leaves, it tests 810 outside region 0 or on any of five digits in a twenty-seventh inside or outside $Y$. It allows coincident leaves and even the coincidence of 270 and 810 at the same digit on $Y$.

In each odd quarter it sums the [available truncated overlap](../next180Y/transfer.md#credit-from-the-physical-union) over all 27 bands. This sum weighted by $b_1,b_3$ must dominate three times the claimed credits, including ordinary excess. The two minima are linear between the rays $(1,0),(12,13),(10,13),(0,1)$, so checking those rays suffices on the nonnegative quadrant. The [transcript](overlap.txt) covers 343,750 profiles and 1,375,000 inequalities. Run `python3 -Bu overlap.py` here.
