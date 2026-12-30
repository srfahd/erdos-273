# The digit of 420 in two of the three positions

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used at 180](../left180T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively. Let $G$ denote the [common digit of 70 and 210 modulo 5](../allLeft/README.md).

**If 270 lies in $R_0$, then 420 must use $G$ when it lies either on the half of 28 in $R_0$ or on the opposite half in $R_1$.** The case on the half of 28 in $R_1$ is left open here.

## Proof

Assume 270 lies in $R_0$ and 420 has a different digit from $G$. Use [the comparison locating 112](../low112T/README.md#proof) with transformed residue 0 modulo 4 at both [112](../low112T/README.md) and [280](../low280T/README.md). Exclude transformed residues 6 and 4 modulo 12 at 180 by the [first](../left180T/README.md) and [second](../leftOpp180T/README.md) half restrictions. Keep 270 on ninth zero in region 0 and 126 on third zero in region 1. Leave 88 at its original parity restriction. In `00` and `11` respectively prescribe transformed residue 0 and 10 modulo 12 at 420. These are precisely the two positions of the assertion.

Only change the mixed prices on tests entirely inside the prescribed half of the prescribed region. All high, pure, unlisted and mixed credit formulas stay the same. In particular only the usual marks of 70 in either region and of 210 and 330 in region 1 enter those formulas.

### A union with unequal column counts

In any physical fibre of such a test let $a$ be the compulsory singleton length at 5. Use $v=\gamma_5/5$, $U=1-H_5(a)$, $T=\min(U,2v)$ and the [singleton measure](../six/events.md#suppression-order-and-events) of mass $m\le U$. All these tests have $\delta_5\le a$, so there is no suppression on the full physical list. In particular these fibres are outside the quarter of region 0 where the first witness test can change the digits.

At 7, count one column on the union of the two digits at 5 of 70 and 420. In `11` there are two columns on $G$, so count a second column there. The mass of the union is at most $T$ and that of $G$ is at most $v$. Enlarge the union to mass $\min(m,2v)$, and within this set enlarge $G$ to mass $\min(m,v)$, splitting atoms with an auxiliary uniform variable if necessary. At each point of the enlarged union impose one individual requirement at 7, and in `11` impose two on the enlarged $G$. Preserve the actual restrictions first. For example, on any part of the digit of 420 added to the enlarged $G$ in `11`, keep its column and supply one auxiliary column. Outside $G$ the two real columns on $G$ need not both be imposed. All these individual requirements have length $1/7$. As in [event enlargement](../q0180/enlargement.md), the conditional pair loss uses only their counts.

In `00` at least one such column is imposed on the enlarged $G$. In `11` at least two are imposed there. Thus the same complementary-event bounds and the same intersection credits as in [the several-event comparison](../six/events.md) apply. Indeed, the first $v$ of comparison length contains the prescribed one or two columns, and the extra stretch $T-v$ has nonnegative marginal contribution to the intersection saving. The event at 11 from 330 is unchanged. The enlargement can be made anew for each physical cell and test.

### Mixed prices

Use [the two-digit union calculation](../unionR1L/README.md#union-in-region-1). The extra column on the union occurs on the initial interval of length $T$. In `11` the second column occupies its first $v$. To see this, integrate the increasing supermodular pair comparison by placing the enlarged union first, followed by the other events in decreasing order of mass bounds. At rank zero of 5 the two terms are

$$
(U-T)C+(T-v)C^+,
$$

where $C$ uses the labels prime to 5 and $C^+$ adds one individual condition at 7. At all positive ranks start with that added condition. In `11` include one further ordinary target over the first $v$. The singleton term together with the positive ranks is increasing and supermodular by the shifted interpolation argument of the union calculation. In `11` place 10, 250 and 100 before the ordinary target. They are present throughout that test and already 10 and 250 have singleton length $0.208=\delta_5$. Thus every prefix containing the ordinary target has zero suppression. The two coefficients at rank zero are nonnegative and nondecreasing in $U$, so both use the same order when sorting the physical masses.

For clarity, the following values give $1000$ times the lengths before scaling by $\gamma_5$.

| Case | $1000\delta_5$ | Physical cells | $1000a$ | $1000T/\gamma_5$ | $1000(U-T)/\gamma_5$ |
| --- | --- | --- | --- | --- | --- |
| `00` | 248 | ninth zero | 648 | 352 | 0 |
| `00` | 248 | other ninths | 448 | 400 | 152 |
| `11` | 208 | quarter 1 | 448 | 400 | 152 |
| `11` | 208 | quarter 3 | 248 | 400 | 352 |

For `00` the three largest $T$ agree. The outer six average to $392\gamma_5/1000$, and $U-T$ averages to $152\cdot5\gamma_5/6000$ on them. In `11` the two quarters have equal width on a half test. Use the larger $U-T$ for ranks at least three. On tests entirely inside a quarter the values are constant.

All compressed cells of positive weight in these tests have binary rank at least two and ternary rank at least one. Hence 70, 210 and 420 have identical eligibility there, and the same low type. The verifier permutes their names to use the union kernel. Its virtual 210 represents the first column and is charged to 420. Its skipped 70 represents 70 in `00` and 210 in `11`. In `11` the kernel label 420 represents the ordinary target at 70. Prices are mapped back before maximizing over addresses. The two positive margins contradict the assumed difference of digits.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 239 regional tests including 36 grouped tests and 29 union tests. The smallest certified margin in units of $10^{-15}$ occurs at `11` and is 6107131063 in [fast](fast.txt) and 6107131064 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 62,944 projected residues, physical and rank profiles and the grouped prices. It also recomputes all 14,993 union increments by integrating both terms at rank zero directly. The signed prices round up by at most two further units when the two terms are evaluated separately.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
