# An excluded half for 180 in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. **If 180 belongs to the progression of 30 modulo 6, it agrees with 28 modulo 4.**

By [the regional comparison](../loc1110Y/README.md) the orientation is `1110Y`. Use the [digit result and signed comparisons](../digit1110Y/README.md). In transformed coordinates on the large parity $x=2q$ the half of 28 uses even $q$, and 40 uses quarter $q\equiv1\bmod4$. In region 0, the progression of 30, the digit of 60 is $G$, common to 70 and 210. The two children at 100 and 150 are disjoint lifts modulo 25 of the remaining digit, denoted here by $D$.

Suppose 180 is in region 0 at odd $q$. Its [private point](../private60/more/README.md) rules out the digits of 10, 30 and 60, as each would give containment. Thus it has either the digit of 40 or $D$. Let $T$ be its ternary third and $Y$ the ninth of 270. No relative position is prescribed. Both are taken inside region 0.

## An overlap in two quarters

Use units of $1/1000$ on the 5-axis in each physical cell. Before accounting for 180 the compulsory sum at 5 is $888+200[y\in Y]$ in quarter 1 and $688+200[y\in Y]$ in quarter 3. Throughout $T$ in both quarters add 200 from 180. Keep the ordinary excess credit of $88[y\in Y]$ in quarter 1. This **replaces** the [44-unit calculation on the whole half](../t355/joint.md#recovering-the-overlap-at-5). Apply the following additional credits within $T$.

| Digit of 180 | Quarter 1 | Quarter 3 |
|---|---:|---:|
| Digit of 40 | 200 | 0 |
| $D$ | 88 | 80 |

In quarter 1 this is immediate from the compulsory sum $1088+200[y\in Y]$ and, in the first case, the repeated whole digit. In particular on $T\cap Y$ the total credit in the first case is 288 and the sum is 1288. In quarter 3, when the digit is $D$, the whole digit at 180 contains both children of 100 and 150. Their combined length is 80. The compulsory sum in this case is at least 888, so 808 or more remains after the credit.

## Compatibility with the price bounds

Return to ordinary units. At a credited point let $a$ be the sum of all individual singleton lengths at 5, $O$ their overlap (sum minus union length) and $u$ the total credit specified above. The calculation proves

$$
O\ge u,\qquad a-u\ge 4/5.
$$

It is enough to use the [truncated overlap argument](../quarters1103/octaves.md#how-much-can-enter-a-certificate) without increasing any of the physical widths in the signed comparisons. Indeed, put $\gamma=1/(1-\delta_5)$ with $\delta_5\le4/5$. The full union has length at most $a-u$, so we can take mass $\gamma(1-a+u)_+$ in its complement with density at most $\gamma$. Its loss is at most $\gamma(a-\delta_5)-\gamma u$. No spare capacity or target suppression is required there. Since the mass is at most $\gamma/5$, the old capped survival bound, which allows at least $\gamma/5$, still applies. In particular the mixed prices retain their old discounts and 70 remains omitted on odd $q$ because the measure avoids the digit of 60.

For the high and pure bounds the [width outside the common digit](../full331/README.md#an-additional-discount-off-the-common-digit) also allows at least $\gamma/5$. At this mass the extra discount is zero. Increasing the survival bound to its old value with the outside restriction retained cannot decrease the resulting upper bound. In the [two-layer calculation](../full331/audit.py), the term involving the ordinary survival width is nondecreasing, and the term involving its minimum with the outside bound is nondecreasing with nonnegative multiplier. The positive-rank factor at 5 is constant. Thus the original physical bounds suffice throughout. Only the fixed integral of the credit is subtracted before compression.

## Reusing the signed comparisons

There are $n=81$ retained rows of region 0 except in `330T`, where $n=80$. At least $n-54$ of these rows are in $T$. For $s=1,3$ let

$$
b_s=\sum \frac{v}{24\cdot81\cdot(1000-i)}
$$

over the region 0 tests containing quarter $s$, with weight $v$ and cap $i/1000$ at 5. Let $b_1^*$ restrict this sum to depths 1 and 2. A quarter has absolute mass $1/24$ before division into 81 rows. Starting from the **F** margin before normalization, change it by at least

$$
(n-54)\min(200b_1,88b_1+80b_3)-[n=81]\cdot88\cdot9 b_1^*.
$$

The minimum takes one digit choice across all tests. The subtracted term removes exactly the extra credit for whole-region and half tests at 81 rows. At 80 rows the original comparison used only the ordinary excess.

The [verifier](verify.py) uses the [signed transcript](../digit1110Y/replay.txt) and the same weight files. As in that transcript, divide by the total test weight and scale by $10^{15}$. Round the change down separately before adding it to the old rounded bound. This gives a valid lower bound since the sum of two floors is at most the floor of the sum. The [36 new lower bounds](replay.txt) are all positive, with minimum **164,682,619,230**. This contradicts the required nonpositive margin for a cover.

After reproducing [the original comparisons](../digit1110Y/README.md) run here

~~~sh
python3 -B verify.py
~~~
