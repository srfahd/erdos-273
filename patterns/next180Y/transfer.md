# Repricing the 24 comparisons of 333T-ESL

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses and notation](README.md#conditional-theorem) and restrict to `333T-ESL`. Thus 112 is in the half of 28, 352 is on the small parity and 448 on the large parity, allowing nominal assignments for missing labels. Write $a_m$ for the residue at $m$. Let $F$ consist of the **three** residues modulo 25 congruent to $D$ modulo 5 other than the reductions of $a_{100}$ and $a_{150}$ modulo 25. Here $D$ is the common digit of 100 and 150, and $C$ is that of 40.

**Code `000` is impossible.** In particular 180 cannot meet 270 in the binary and ternary coordinates simultaneously. The following table gives all alternatives left by these tests, independently of the even octant of 336. The conditions in each row are simultaneous.

| 180 | Region of 750 | Digit of 270 | Necessary condition modulo 25 |
|---|---:|---|---|
| `001` | 0 | $C$ or $D$ | $a_{250}\in F$ or $a_{750}\in F$ |
| `001` | 1 | $C$ or $D$ | $a_{250}\in F$ |
| `110` | 0 | $C$ or $D$ | $a_{250}\in F$ or $a_{750}\in F$ |
| `110` | 1 | $D$ | $a_{250}\in F$ |

The table describes necessary conditions. It makes no claim that any row is realizable. In `001` the third of 180 misses the ninth of 270 in region 0. In `110` the class of 180 lies in region 1. Thus the two classes are disjoint in either case. If both have private points in only one lift modulo 540, the [permutation argument](../even180Y/exchange.md) applies.

## Credit from the physical union

Use the [six vectors and 24 signed bounds](README.md#exhaustion-and-obstruction) without changing any prices. Recompute just the credit in region 0. Relabel the five distinct digits of 10, 30, 60, 40 and 100 as 0 through 4 in order. Within digit 4 relabel the two distinct children at 100 and 150 as 4 and 9 modulo 25. This preserves all intersections and leaves every residue modulo 125 available for each finer class.

Consider each pair $(q,y)$ of a binary quarter and ternary ninth in region 0. The classes at 10, 30, 150 and 250 occur throughout. Count 750 throughout only if in region 0. On odd $q$ count 60 and 100, and in quarter 1 also count 40. Include 270 at $y=0$. In the first two codes include 180 at even $q$ in its third. This third is represented by $y\equiv0\pmod3$ for `000` and $y\equiv1\pmod3$ for `001`.

On the 125 points of the 5-axis each whole digit occupies 25 points, each child occupies five and each leaf occupies one. Let $A$ be eight times the sum of those counts with multiplicity and $U$ eight times the size of their union, both in thousandths. Take

$$
s(q,y)=\min\lbrace A-U,\max(0,A-800)\rbrace.
$$

By [truncation](../odd180Y/README.md#compatibility-with-the-price-bounds) this may replace the previous credit, leaving unchanged the high and pure bounds and the mixed discounts. In particular every positively credited cell retains at least 800 thousandths after subtraction. On the odd half the surviving measure still avoids $G$.

An important extra contribution in `000` is on **even** $q$ in the ninth of 270. There $A$ is 848 or 856 according as 750 is in region 1 or 0. If the digits of 180 and 270 agree, they repeat a whole digit. Otherwise one of them covers the child at 150. Thus at least 40 is available there. The enumeration also counts the contributions of 250 and 750 wherever the nominal sum permits them.

## Updating the signed bounds

For each of the six vectors put

$$
b_q=\sum\frac{9v}{24\cdot81\cdot(1000-i)}
$$

over tests in region 0 containing quarter $q$, with weight $v$ and cap $i/1000$ at 5. Let $h$ restrict the sum for $b_1$ to tests containing the whole odd half. Write $e=1$ if 750 is in region 0 and zero otherwise. The earlier total credit before normalization was

$$
B=(88+8e)b_1+\min\lbrace (112-8e)b_1,80b_3+8h\rbrace.
$$

Indeed, the first term is the ordinary excess and the minimum is the previous additional saving. The new total for the same vector is $B'=\sum_q b_q\sum_y s(q,y)$. For each of the four original rounded margins add

$$
\left\lfloor 10^{15}(B'-B)/V\right\rfloor
$$

where $V$ is the sum of weights of all regional tests. This is a lower bound because the sum of two floors is at most the floor of the sum. A positive result contradicts the required nonpositive margin for a cover.

The [verifier](transfer.py) ranges over both digits for 270, both digits for 180 in region 0, all 125 leaves for 250 and all 125 leaves for 750 when in region 0. In `110` the digit of 180 does not affect the credit. Nor does the leaf of 750 when it is in region 1. This gives 157,500 profiles. Applying each to four octants gives [630,000 bounds](transfer.txt). Of these, 545,100 are positive, with minimum **2,358,517,777**. The other 84,900 are negative, with maximum **−2,168,793,535**. The verifier checks the sign separately for each profile and octant against the table. These counts include nominal assignments and concern only the specified comparison.

After reproducing [the original signed bounds](README.md#verification), run here

~~~sh
python3 -Bu transfer.py
~~~
