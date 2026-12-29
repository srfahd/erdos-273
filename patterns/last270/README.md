# Joint ninths of 270 and 378 in the progression of 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$ and 270 in $R_1$.

**At least one of 40, 60 and 100 agrees with 28 modulo 4.** Thus orientation `111` is excluded. No further binary placement is assumed.

## Proof

Suppose all three disagree with 28. Use [the placements of 270, 462 and 378](../chain462L/README.md) and their prerequisites. Both large regions receive 10, 22, 28, 40, 70, 88, 100 and 250. Region 0 receives 30, 150 and 210. Region 1 receives 42, 60, 66, 126, 198, 270, 330, 378, 396 and 462. Keep 420 in either large region. Allow every placement of 112.

Apply the [comparison on ninths](../ninth555T/README.md) with the following changes. Write $q=\lfloor x/2\rfloor\bmod8$ and $j=\lfloor x/3\rfloor\bmod9$ in the transformed coordinates. Put 28 on even $q$, 40 on $q\equiv1\pmod4$, and 60 and 100 on odd $q$ within their respective regions. Normalize 126 in region 1 to $j\equiv0\pmod3$. Denote the ninths of 378 and 270 there by $k$ and $t$ in that order. Both labels have ternary valuation three.

Within each third we can permute the last ternary digit. Send the ninth of 378 to the first in its third. If 270 is in a different third, send it to the first ninth there. If both are in the same third, their ninths may coincide or be different. In the latter case send 270 to the second ninth in that third. This leaves exactly the following list of representatives for this normalization.

$$
 k\in\lbrace 0,1,2\rbrace,\qquad t\in\lbrace 0,1,2,k+3\rbrace.
$$

### Physical widths

Use lengths $L/1000,b/7,c/11$ at 5, 7 and 11. For large region $z$ put

```math
\begin{aligned}
 L &=208+240[z=0]+40[q\text{ odd}]+200[q\equiv1\bmod4]\\[1pt]
 &\quad+200[z=1,\ q\text{ odd}]+200[z=1,\ j=t],\\[1pt]
 b &=[q\text{ even}]+[z=1]\big(1+[j\equiv0\bmod3]+[j=k]\big),\\[1pt]
 c &=1+[z=1].
\end{aligned}
```

These count 10, 250, 30, 150, 100, 40, 60 and 270 at 5, then 28, 42, 126 and 378 at 7, and 22 and 66 at 11. We omit the physical discounts from 88, 112, 198 and 396. All labels retain their ordinary mixed prices.

Keep the [joint correction at ranks zero of 5 and 7](../more198Z/README.md#the-common-digit-at-five) for high and pure bounds. The [common digit](../digitL/README.md) of 70 and 210 at 5, denoted by $G$, contributes two extra conditions of length $1/7$ in region 0 and one in region 1. Off $G$ there are at most two available digits in region 0 because 10 and 30 exclude distinct digits different from $G$. In region 1 at most three remain by 10, and at most two on odd $q$ by [the separation from 60](../half70L/README.md). The digits of 30 and 60 differ from that of 10 by their [private points](../routes389/README.md), since 10 divides both. These upper bounds remain valid whatever the digit of 270.

### Combining the twelve possibilities

For each test, sort the widths and weights as in the comparison on ninths. In `555T` all 81 rows of each large region remain intact. The mixed discount at 5 only depends on the sorted lengths. Its array is independent of the pair since every choice of $t$ adds the same length on exactly one of nine equal rows of the physical calculation. Take the coordinatewise maximum over the twelve choices separately for high and pure coefficients. Each coefficient bounds a nonnegative contribution, so these replacements bound the cost for every joint position. We take no separate intersection credit. Keep small regions unchanged.

The [certificate](111.gz) contains 72 regional tests and 382 further records (109 shape inequalities, 176 increment inequalities and 97 signed coefficients). The [checker](check.py) uses one permitted address per label for the sum over all tests, as in the comparison on ninths. The two normalized margins, rounded down in units of $10^{-15}$, are 90735906116 with the [Note 25 kernel](fast.txt) and 90735906117 with the [signed kernel](signed.txt). Their positivity contradicts the nonpositive comparison required for a cover. The [audit](audit.txt) enumerates allowed addresses of 517 mixed labels, all 81 pairs of ninths and their 11,664 physical cells.

## Elimination of the branch

Still assuming `0101100` in `555T`, suppose 210 is in $R_0$. The [other seven orientations](../end270L/README.md) force `111`. By [the location of 270](../chain462L/README.md) it is in one of the two large progressions. [The comparison with 270 in the progression of 30](../ninth555T/README.md) and the present one exclude these two alternatives. Thus **210 must lie in the progression of 42** by [its parity and private point](../odd210L/README.md).

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
