# The other three parity strings of 333T in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. In `333T` use the [parity strings](../next180Y/README.md#reductions) at 112, 352 and 448. For each of **ELL, ELS and ESS**, both 180 and 750 lie in the progression of 30 modulo 6 (region 0). The third of 180 misses the ninth of 270.

## Proof

Use the [joint comparison in 1110Y](../next180Y/README.md). In addition to the three codes for 180, split by the region $r=0,1$ of 750 and by the four even octants $j$ of 336 in region 1. Both classes have the prescribed [parities](../parityY/README.md) and [336 has its stated location](../why336Y/README.md). A private point at 750 rules out the progression of 6, so the two regions exhaust it.

Test all three codes if $r=1$, and codes `000` and `110` if $r=0$. Keep the price addresses of the joint comparison. As in the [calculation with 750 in region 1](../away750Y/README.md#adding-two-physical-lengths), include $1/125$ at 5 in **whichever** region contains 750, in the mixed discounts and in high and pure bounds. No mark at 400 is used. On the ninth $Y$ of 270 in region 0, count three whole digits outside the common digit $G$ of 70 and 210. They come from 10, 30 and 270. This applies also at the intersection with 180. Otherwise use the earlier counts outside $G$.

Write $e=[r=0]$. For quarter $i$ let $b_i$ be the sum of $v/(216(1000-a))$ for region 0 tests containing that quarter, where $v$ is the weight and $a/1000$ the cap at 5. This is the coefficient of a thousandth on one quarter and one ninth. Write $b_{\ast}$ for the same sum over tests containing both odd quarters.

### Credits before 810

Use the [credit on the ninth of 270](../next180Y/README.md#saving-on-the-ninth-of-270) with one leaf for 250 and, when $r=0$, a second leaf for 750. The ordinary excess on quarter 1 of $Y$ is $88+8e$. The additional credit on odd quarters is at least

$$
\min\big((112-8e)b_1,\ 80b_3+(8+8e)b_{\ast}\big).
$$

Indeed, [270 uses one of two digits](../G270Y/README.md). If it uses the digit $C$ of 40 the total credit on quarter 1 of $Y$ is 200. If it uses the digit $D$ of 100 then it covers both children of 100 and 150 in quarter 3 of $Y$. Each leaf outside $C$ repeats one of the four whole digits in this cell, and a leaf in $C$ repeats 40 in quarter 1 on a different ninth. Use these leaf contributions only in a test containing the whole odd half. The lengths before subtraction in the cells used for the leaves are $888+8e$, sufficient to retain at least 800.

For code `000` add $40(b_0+b_2)$. On even $q$ of $Y$ both 270 and 180 are present and use $C$ or $D$ by [the digit condition on 180](../G180Y/README.md). Equal digits give an overlap of 200, and otherwise $D$ covers the child of 150. The nominal sum is $848+8e$.

### Using the charge of 810

Apply the [two alternatives at 810](../odd540Y/README.md#using-the-charge-of-810). With $L_i$ its accumulated charge at address $i$ modulo 6, $M$ the maximum and $S$ the price scale, the further saving is at least

$$
\min\left(\frac{M-\max_{i\ne0} L_i}{S},
\frac{M-L_0}{S}+\frac{88+8e}{3}b_1\right).
$$

When 810 lies in region 0 it contributes 200 on one twenty-seventh. In quarter 1 off $Y$ the old nominal sum was $888+8e$, giving the new credit of $88+8e$ by ordinary excess. Choose any ninth for the supplementary leaf credits different from $Y$ and the ninth of 810. On $Y$ in quarter 1 even the largest previous credit, 200, leaves

$$
1088+8e+200-200-(88+8e)=1000
$$

on the intersection with 810. Thus [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds) permits the stated saving with unchanged prices and widths. The factor of one third is the ratio of a twenty-seventh to a ninth.

All margins are positive, contradicting the nonpositive bound required of a cover. Only code `001` with 750 in region 0 remains for each of the three strings.

## Verification

The [verifier](verify.py) uses 12 vectors in 60 comparisons. The [transcript](replay.txt) gives the string, code, region of 750, octant of 336, regional test count, grouped event count and normalized lower bound rounded down at scale $10^{15}$. The 5,300 regional tests include 1,992 grouped events. The minimum margin is **1,198,115,788**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` together with them to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
