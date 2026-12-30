# Five necessary placements among eight labels when the first witness set is proper

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**At least five of the eight labels below meet their indicated placement condition.** In fact each failure incurs its listed weight, including when a label is absent. The sum of the failure weights is at most **12**.

| Label | Required placement for success | Failure weight |
|---:|---|---:|
|240|Either region|5|
|250|Odd original residue|7|
|270|Either region|8|
|280|Odd original residue|8|
|330|Either region|3|
|336|Either region|4|
|378|Region of 42|5|
|600|Either region|2|

Here the two regions are $R_0,R_1$. Among 240, 250, 270, 280, 378 and **either** one of 330 and 336, at least four of the six succeed.

**A further restriction concerns 270 and 280. At least one of the following holds.**

1. The class at 270 occurs in $R_0$ or $R_1$.
2. The class at 280 occurs with odd residue.

**If either statement fails, at least six conditions hold. In particular 240 occurs in one of the two progressions, 250 occurs with odd residue and 378 has a private point in the progression of 42.** Both statements may hold. The theorem leaves both possible proper sets up to symmetry unresolved.

## Seven domains

By [the three-quarter theorem](../closeCross/README.md) and [the mandatory first witness in quarter 1](../locate270T/quarter.md), $A$ misses exactly one of quarters 0, 2 and 3, and $B$ is full. Apply [the simultaneous interchange of 0 and 2](../full420/README.md#proof) to $A$, the quarter $q$ of 88 and all other addresses. This leaves seven domains.

| $A$ | Missing | $q$ |
|---|---:|---|
|`012`|3|0, 1, 3|
|`013`|2|0, 1, 2, 3|

The [location of 420](../full420/README.md) gives transformed residue 0 or 4 modulo 6. Keep both halves in each region. Use the same physical comparison as in that proof, including [126 in the second region](../force126T/README.md) and [the common digit of 70 and 210](../allLeft/README.md) there. Only in the missing quarter in region 0 do we use the failing first test to omit 150. In particular **retain 150 in quarter 1**. Retain 210 throughout region 1. Do not mark 420 and do not assume any position of 270 or 280.

## Nine exclusions

Write `*` at 240, 270 or 378 for any transformed address outside the two regions, and `0` at 378 for region 0. Write `1` at 250 and `*` at 280 for odd transformed parity, meaning even original parity. Each exterior or even-original case also tests absence by giving a missing label a nominal address there. At these labels a missing class contributes no coverage and the nominal price is nonnegative.

The table reports strict lower bounds on the margins in units of $10^{-15}$. Each entry holds with all other positions left free subject to the domain. The final row tests the two column conditions together.

| Second restriction | `270=*` | `280=*` |
|---|---:|---:|
|`240=*`|41,120,231,277|65,030,813,012|
|`250=1`|66,169,314,477|89,891,326,827|
|`378=*`|22,572,119,581|29,585,099,201|
|`378=0`|1,598,145,510|4,963,853,144|
|Both column conditions|144,252,100,027|same comparison|

The [independent direct verifier](audit.py) checks all nine joint restrictions in all seven domains. It constructs the allowed residues itself. For each comparison it chooses an existing list of regional tests, orders and multipliers, then recomputes all prices with the current masks, the projection of 88 and the two extra restrictions. Some lists were found in [another configuration](../even280T/README.md). No placement assumption from that search is imported. The verifier also checks the support lengths of 150 and 210 and the permutations with missing labels moved to the end. The grid choices and grouped price are exactly those of [the parent calculation](../full420/README.md). The additional credit is zero. There are 6,607 regional tests in the 63 comparisons. Both [fast](audit-fast.txt) and [signed](audit-signed.txt) arithmetic give a minimum direct margin of 1,598,145,512. The table above uses the slightly weaker separate floors from the signed calculation below.

Thus both column conditions cannot hold together. Either one rules out each of the four row conditions. In particular, if either column condition holds, 378 must be in region 1. If redundant, remove it. Region 0, and hence $A$, is unchanged. The second test still has witnesses in every quarter because removing a column in region 1 cannot give a new way to omit a cell. Absence of 378 contradicts the same exclusions. This proves the assertion concerning 270 and 280.

## Integer cuts

Here is the calculation used to find the nine restrictions and to screen larger products. The direct verifier checks the nine pair exclusions without the batch calculation. The eight-label bounds use the additional integer calculations below.

Fix one domain and one list of multipliers. Keep the physical comparison unchanged. In [the exact verifier](../more198Z/check.py), $P_m(r)$ is the sum of all weighted charges at label $m$ and residue $r$ modulo $\gcd(m,144)$. Each address is common to all the tests in a list. With $D_m$ the allowed addresses, write $M_m=\max_{r\in D_m}P_m(r)$. The cost for these terms is $\sum_m M_m/S$ for the price scale $S$. No other term in this fixed comparison depends on narrowing the sets $D_m$. Let $W$ be the sum of regional test weights and $b$ the original margin rounded down in units of $10^{-15}$.

For a nonempty restriction $U_m\subseteq D_m$ on a selected label use
```math
g_m(U_m)=\left\lfloor
\frac{10^{15}}{WS}\left(M_m-\max_{r\in U_m}P_m(r)\right)
\right\rfloor .
```
These savings are nonnegative. The new margin in the same units is at least $b+\sum_m g_m(U_m)$, using each label at most once. This follows by subtraction before rounding. For one partial assignment, maximize that **whole** expression over the four available lists separately in each of the seven domains. A positive minimum over the domains proves exclusion for that assignment with the other axes free. [The enumerator](rules.py) finds the nine pairs and 81 further sufficient triples not containing one of the nine pairs. The [output](rules.txt) uses the displayed separate floors. These are sufficient conditions under this particular choice of lists.

## The weight bound

### The cardinality bound from just one list per domain

For the first list alone in each domain, use the multipliers from [the parent calculation](../full420/weights.gz) with 420 now allowed either half of either region. Put $T=1-b>0$. For each of the eight labels $m$ let $f_m$ be the minimum saving for a failure. For 378 take the lesser of the savings outside both regions and in region 0. For the other labels a failure is one address group as specified below. Absent labels may be given an exterior or even-original nominal position. These eight labels are charged only through nonnegative prices in this calculation.

In the order of the table, [the seven rows of integers](eight.txt) give $T$ followed by the eight values $f_m$. The [check](eight.py) gives
```math
\left(\min_{\text{domains}}\left\lfloor\frac{33 f_m}{T}\right\rfloor\right)_m
=(15,17,21,19,7,9,11,6).
```
Use these eight coefficients temporarily. If the coefficients for the failed conditions sum to 33 or more, the corresponding savings in the single list of that domain sum to at least $T$. Thus the margin is at least one, a contradiction. Thus the sum with these temporary coefficients is at most 32. The four smallest coefficients sum to 33. In the two indicated groups of six the three smallest sum to 33 and 35 respectively. This proves both cardinality bounds.

### The sharper inequality using four lists per domain

Let $F$ be any subset of the eight labels proposed to fail. For each domain $D$ and list $i$ recompute the minimum saving for each failure as above. Write $w_m$ for the **failure weight in the theorem**, in order 5, 7, 8, 8, 3, 4, 5, 2. Use
```math
L(F)=\min_D\max_i\left(b_{D,i}+\sum_{m\in F} f_{D,i,m}\right).
```
Positive $L(F)$ rules out simultaneous failure on $F$. For 378 taking the minimum over its two failure groups before choosing the list is conservative. [Enumerating all 256 subsets](eight.py) gives the following [extrema](eight.txt).

| Sum of failure weights | Subsets | Bound on the score |
|---|---:|---:|
|At least 13|217|Minimum 1,598,145,510|
|At most 12|39|Maximum −3,428,272,369|

Thus the total failure weight cannot exceed 12. Failure at 270 or 280 costs 8, leaving at most 4. Two more failures cost at least $2+3=5$. The only possible additional failures are at 330, 336 or 600. This proves the remaining assertions. **The projection of the undecided tuples onto these eight failure indicators is exactly the 39 subsets of weight at most 12.** For each of them, in each domain, choose on every axis a compatible address group minimizing the saving in the first list, breaking ties by the group name. The check finds at least one domain where the resulting single tuple fails to give a positive score on any of the four lists. This only establishes survival of the symbolic tuple in this calculation. It does not show existence of a covering system for any of the 39 subsets.

### Smallest integral threshold for this projection

Consider any representation of exactly this 39-subset family by integer weights $a,b,h,h',d,e,c,f$ in the order of the table, accepting a subset precisely when its weight is below the integer $T$. Comparing accepted and rejected subsets gives
```math
\begin{aligned}
a+c+f &< T\le a+c+d,\\[1pt]
b+d+f &< T\le b+e+f,\\[1pt]
h+e   &< T\le h+d+f,\\[1pt]
h+e   &< T\le h+a .
\end{aligned}
```
The last two hold for $h'$ as well. Hence $d\ge f+1$, $e\ge d+1$, $f\ge e-d+1\ge2$ and $a\ge e+1$. Since $a+d+e<T$, we get $T\ge13$. At equality $(f,d,e,a)=(2,3,4,5)$ and $h=h'=8$. Finally $c+d+e<T\le h+c$ gives $c=5$, and the second displayed comparison gives $b=7$. Thus the weights in the theorem are unique at the least integral threshold. This optimality concerns only the finite projection of the listed comparisons.

## Screening the product

The [exporter](export.py) takes one list from the [parent table](../full420/weights.gz) and three from the [earlier table for 280](../even280T/weights.gz) in each domain. Even when using a quarter-zero list in quarter 2, the entire comparison is recomputed in its new domain. The exporter checks the stored parent margin by restoring its original constraint on 420. The [integer data](cuts.json) use `--signed`.

| Labels | Choices in transformed coordinates |
|---|---|
|112, 280|`0` to `3` for even residues $2q$ modulo 8, `*` for odd parity|
|250|Parity `0` or `1`|
|420|Region followed by half, `00`, `01`, `10` or `11`|
|180, 198, 240, 270, 330, 336, 378, 396, 462, 600|Regions `0` and `1` or `*` for the rest|

The [CPU and GPU implementations](computing.md) test $5^2\cdot 2\cdot 4\cdot 3^{10}=11{,}809{,}800$ tuples per domain. The [reference count](check.txt) gives 69,502,043 positive tuples and 13,166,557 undecided tuples among 82,668,600. These are tuples in a chosen product of abstract address groups. Some may already be impossible. Neither the number nor the fraction measures progress on the full problem. An undecided tuple gives no construction of an integer cover.

The [residual table](frontier.txt) breaks the undecided tuples down by the exact subset of failed conditions and the seven domains. The [calculation](frontier.py) intersects the undecided bitsets with the failure patterns on the first seven axes and combines these counts with the failures on the other seven. The smallest group has failures precisely at 240, 378 and 600. Its 288 tuples all occur with `013` and 88 in quarter 3. These are grouped address choices, and surviving the test only means the supplied lists have not excluded them.

## Reproduction

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled. Run in this directory.

~~~sh
python3 -B export.py "$NOTE25" "$UPDATE" --signed | diff -u cuts.json -
python3 -B rules.py | diff -u rules.txt -
python3 -B eight.py | diff -u eight.txt -
python3 -B frontier.py | diff -u frontier.txt -
for mode in fast signed
do
    python3 -B audit.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "audit-$mode.txt" -
done
sh run.sh cpu
~~~

A direct margin can differ by one unit between arithmetic modes. The separate floors are derived from the signed inputs. For independent device tests and instructions to save the residual see [the batch computation](computing.md).
