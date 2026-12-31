# Excluding 270 in the progression of 42 when 88 lies on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 420](../other420Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 to be zero. Let $R_0,R_1$ be the progressions of 30 and 42 respectively modulo 6, and $H$ the half of 28.

**The class at 270 lies in $R_0$.**

## The 32 comparisons

Suppose 270 is in $R_1$. By [the overlap with 126 and 378](../double126Q/README.md) it is outside the third of 126. Use [the normalized tags](../tripleDV/README.md#the-688-positions) with $y=e\ne0$ and $3\mid u$ by [the calculation on the two pairs](../common0Q/README.md). Thus 270 lies on ninth 1 of $R_1$ in group C, while 378 lies on ninth 0. Take the eight tags `0CLiy0yh`, with $i=0,2$ the eighth of 112, $y=1,2$ the third of 198 and 396 and $h=0,1$ the half of 396.

In transformed coordinates write $x=2t$ on the large parity. Append the eighth $f$ of 400 and the sixteenth $r$ of 352, writing 9 for a position left unspecified within its known domain.

| $i$ | $h$ | Suffixes | Comparisons |
|---|---|---|---:|
| 0 | 0 | `99` | 2 |
| 0 | 1 | `09`, `19`, `29`, `39`, `49` | 10 |
| 2 | 0 | `09`, `19`, `29`, `39`, `69` | 10 |
| 2 | 1 | `09`, `10`, `29`, `30`, `69` | 10 |

To normalize 400 exchange sibling eighths, fixing the eighth of 112. In `10` and `30` the sibling eighths 0 and 4 remain interchangeable. As 352 lies in quarter 0, exchange these eighths and the sibling sixteenths of eighth 0 as necessary to reach $r=0$. All permutations transport descendants and preserve every prescribed quarter and ternary position.

## Physical counts and prices

Use the [comparison for the first half of 420](../half420Q/README.md#proof) with these changes.

* Require $x\equiv0\bmod12$ at 420 by [its location](../other420Q/README.md). Include the extra event at 7 for 420 in $R_0$ on $H$, only in the high and pure bounds. Use [the same event rule](../markRightFV/README.md#additional-marks-at-7-and-11), now with one initial event from 70 of width $W_1$ and one additional event of width $W_2$. Here $b\le2$. Keep the mixed price for 420. Leave 280 unmarked on $H$.
* Leave 336 unmarked on $H$ in $R_1$. Keep the 180 mark at 5 on $H$ in third 0 of $R_0$. In C we may permute the thirds of $R_0$ independently of the position of 270.
* For $f\ne9$, require $x\equiv2f\bmod16$ at 400 and in $R_1$ add 40 thousandths at 5 on eighth $f$ whenever this leaves at most 648 thousandths.
* For $r=0$, require $x\equiv0\bmod16$ at 352 in the price. Add one condition at 11 in both progressions on sixteenth 0, where $x\equiv0\bmod32$. The count at 11 is at most six. Omit the increment of 352 from the [296 additional deductions](../all296DV/README.md) in this case alone.

## Overlap with the pair at 11

Use [the increment before sorting](../discount126Q/README.md#an-increment-before-sorting) on a test of $R_1$. Keep the same fixed labels for $b,c$ and the rectangle of 462. In particular 352, when marked, only occupies a sixteenth, so is never needed in $c$.

In the complete physical lists the third of 198 occupies all the test columns on three ninths. If the test lies entirely in half $h$ of 396, the condition from 396 occupies exactly the same cells. Put $n=2$ in this situation and $n=1$ otherwise. On the family of lists with the fixed labels and, when $n=2$, the two indicators constrained to agree, subtract

```math
\tau I,\qquad \tau=P(b,c+n)-P(b,c)
```

from the rank-zero pair loss $C$. Here $I$ is the indicator of the third of 198. By increasing differences the cost of inserting the block of $n$ labels together is at least $\tau$. The restricted family is closed under minima and maxima, and the subtraction is modular. Hence $C-\tau I$ is increasing, nonnegative and supermodular as in [the nested case](../double126Q/README.md#nested-indicators-in-the-rank-zero-loss).

At each $t$ all ordinary ninths have the same discount $D(t,0)$ at 5, and the exceptional ninth 1 has $D(t,1)\ge D(t,0)$. Even where the mark of 400 is omitted on ninth 1 its individual length exceeds the ordinary length by 160 thousandths. When $y=1$, the common third contains the exceptional ninth. The [sorting argument](../discount126Q/README.md#keeping-the-modular-contribution) gives the deduction

```math
\frac{\tau}{864}\sum_{t\in T}\big(D(t,1)-D(t,0)\big).
```

For $y=2$ take zero. The original prices are unchanged. In particular the condition on the complete lists need not hold on price prefixes.

Every margin is positive. This excludes $R_1$ and leaves $R_0$ by [the placement of 270](../tripleDV/README.md#the-688-positions).

## Verification

The [verifier](check.py) uses [16 integer lists](weights.gz), one for each choice of $i,h,f,r$. Recompute the prices and counts for both values of $y$. Normalize the base, intersection saving, additional deductions and overlap separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 4,380 tests per mode. The least resulting floor at `0CL0202139` is 97810350 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [768 placements and 44,676 physical cells](audit.txt) as well as the price domains and deductions. The [price review](review.py) checks [8,272 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Quarter 0 is impossible

Under [the hypotheses used for the two coincidences](../meet378threeDV/README.md#both-coincidences), **88 lies on the half opposite to 28, in the quarter different from 40**. Indeed [quarter 1 is excluded](../freeQ1DV/README.md). In the normalization of [the 688 positions](../tripleDV/README.md#the-688-positions), quarter 0 accounts for both quarters on the half of 28. In that case the present proof puts 270 in the progression of 30, whereas [the other calculation](../close02Q/README.md) excludes that progression. This leaves quarter 3. By [the location of 352](../third352DV/README.md) the two classes at 88 and 352 share that quarter.

## Combined replay

After [the previous five blocks](../other420Q/README.md#combined-replay), [the replay](replay.py) checks the position of 352 for quarter 3 and the two incompatible restrictions on 270 for quarter 0. The [three blocks](check.txt) give 210 comparisons with 28,940 tests per mode. The remaining eight tuples describe the positions of 88, 112, 270, 198, 378 and 396 in the stated subfamily. The full option regenerates 12 transcripts.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
~~~
