# Excluding the common digit of 70 and 210 for 100 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 420](../try023/README.md#conditional-theorem) with orientation `101`. Thus the word is `0100100`, the geometry is `555T`, 150 is in the progression $R_0$ of 30 and 210 is in the progression $R_1$ of 42. The first witness set consists of quarters 0, 2 and 3. The second contains every quarter. Suppose 70 and 210 have common digit $G$ modulo 5.

**The digit of 100 modulo 5 differs from $G$.**

## Placements

Suppose instead that the digit of 100 is $G$. By [the first comparison](../pair100W/README.md) and [the exclusion of three choices for 270](../cut100W/README.md), 250 is odd, 270 is in $R_0$ and 150 also has digit $G$. Moreover 100 and 150 occupy distinct lifts of $G$ modulo 25 by [the first witness on the half of 100](../close111/README.md).

Use [the preceding positions](../cut100W/README.md#cases-and-addresses) without splitting by 420 or 396. Keep 420 in any of its three allowed locations, without a physical mark. Use 330 in region 1 with its mark at 11. Write $x=2t$ and $x\equiv z+3j\pmod{27}$ in region $z$. Normalize 126 to third 0 of region 1 and 270 to ninth 0 of region 0.

Each tag has three characters. First take the quarter of 88 in 0, 1, 3. For each such quarter consider the following six possibilities.

* X9 permits 378 absent or outside region 1 and leaves 198 unrestricted. Absence can use the small parity as a nominal location.
* Otherwise take the ninth of 378 in region 1 as the second character and [the third of 198 in that region](../place198W/README.md) as the last character. As before we may interchange the two thirds different from 0 and permute the ninths within each third. This leaves 00 and 01 if 378 is under third 0, and 10, 11 and 12 otherwise.

## Two lifts of the same row

Use the [shared event calculation](../pair100W/README.md#physical-calculation) with the mark of 330 as in [the preceding comparison](../cut100W/README.md). Add 8 thousandths at 5 on the large parity for 250 and 200 on ninth 0 of region 0 for 270. Take the nominal sums, without an overlap discount for 270. Use the same omission of 150 on quarter 1 of region 0. Denote the number of excluded lifts used to shorten the first event by $k$. In region 1 this is one for odd $t$ and zero otherwise. In region 0 it is given by

| $t\bmod 4$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $k$ | 1 | 0 | 1 | 2 |

On the even quarters 150 excludes one lift. On quarter 3 both 100 and 150 exclude their lifts. On quarter 1 the local reassignment can change the positions, so no lift is used.

On any test entirely inside the even half or entirely inside quarter 3 in region 0, use [the fractional charge at 5](../n5V/README.md#a-fractional-charge-at-5). Here $k$ is constant. The nominal sum $a$ at 5 and the cap $d$, both in thousandths, satisfy $d\le488\le a$. Consequently there is no suppression on the full physical list. Write $v=200/(1000-d)$ and $T=(5-k)v/5$. The event at 70 occupies at most $T$. It can use the ordinary price of 70 with weight $1-k/4$ and the price with exponent two at 5 with weight $k/4$. The common ordering keeps 70 in its slot. Indeed on the strip between $v/5$ and $v$ all other positive-depth inputs have constant status and the shortened interval occupies fraction $1-k/4$. No other price change is needed for the rank-zero term. As in the cited proof, each price is evaluated with its own prefix rules.

For clarity, let $b,c$ be the counts at 7 and 11 before the event. With the caps $d,e,f$ write

```math
U=\min\left(1,\max\left(v,\frac{1000-a}{1000-d}\right)\right),\qquad
B_i=\left(1-\frac{1000(7-b-i)}{7(1000-e)}\right)_+,\qquad
C_0=\left(1-\frac{1000(11-c)}{11(1000-f)}\right)_+.
```

In the tests using the fractional charge, the mixed saving is

```math
C_0\big((U-T)B_0+TB_1\big).
```

Indeed there is one event at 7 and no additional mark at 11 in this region. The previous calculation restores the width $v$ and adds $(1-C_0)(v-T)(B_1-B_0)$ to the ordinary intersection saving $C_0((U-v)B_0+v B_1)$. Subtracting $(v-T)(B_1-B_0)$ gives exactly the displayed expression. Both $b$ and $k$ are constant on the test. The verifier applies this correction multiplied by the test measure $1/(3\cdot 2^\ell)$ at binary depth $\ell$. All other tests retain the previous restoration rule, with $k$ as above. The pure and high terms always use the physical shortened widths.

## Verification

The [verifier](check.py) uses [three lists](weights.gz) and reuses three lists from the [preceding calculation](../cut100W/weights.gz) for X9. There are 18 comparisons and 2,717 regional tests per arithmetic mode. The least margin at 301 is 3,387,306,824 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 120 nominal placements, 566,496 projected residues and 42,624 physical cells with multiplicity. It recomputes the shortened intersection savings directly. The [price review](review.txt) integrates the two strips for each fractional charge. Use the same external files and compiled evaluators as in [the shared event calculation](../pair100W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
