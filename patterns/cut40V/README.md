# Locating the digit of 70 in orientation 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). We are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct residues of 70 and 210 modulo 5.

**Neither 70 nor 210 agrees with 40 modulo 5. Thus 70 agrees with 60 modulo 5, and 210 agrees with either 30 or 150 modulo 5.**

Indeed once the first assertion is proved, use [the five distinct digits](../private32V/README.md#conditional-theorem) $10,30,40,60,F$ with $F$ shared by 100 and 150. The private point of 70 in $R_0$ excludes 10 and 30, and [the lift comparison](../n5LeftV/README.md) excludes $F$. The [private point of 210](../liftR1/README.md#conditional-theorem) excludes 10, and the hypothesis excludes the digit of 70.

## Proof of the first assertion

Suppose one of 70 and 210 agrees with 40 modulo 5. Use [the quarter theorem](../quarterDistinctV/README.md#proof) with the region of 270 and its relative ninth denoted by L, B or C. The next two digits are the quarter of 88 and the eighth of 112. With 270 in $R_1$ the cases are `B30` and `C30`. With 270 in $R_0$ use `L00`, `L02`, `L30i` and `L30o`. For the last two use [the same subdivision for 352](../n5LeftV/README.md#seven-comparisons), including its physical contribution in `L30i`. No digit of 270 is prescribed here. Keep the pooled overlap correction with parameter 88 in the four L cases. This parameter is a length in thousandths.

Only the union in $R_1$ needs a change. Write $a$ for the compulsory length at 5, $U=1-H_5(a)$ and $v=\gamma_5/5$. All our tests there have $\delta_5=208/1000\le a$. In quarter 1 the class at 40 is present and occupies its entire digit. On the selected measure the two marked labels therefore require at most one digit, since one of them has already been covered. Enlarge the union on the selected mass $m$ to $\min(m,T)$, using

$$
T=\begin{cases}
v & \text{in quarter 1},\\
\min(U,2v) & \text{elsewhere}.
\end{cases}
$$

In every case $v\le T\le U$. Use this $T$ in the [high and pure bounds](../union126/README.md#proof). On the enlarged event there is one additional condition at 7. Both the total mass bound $U$ and the off-event bound $U-T$ hold for the same measure.

For mixed prices use [the union calculation](../unionR1L/README.md#union-in-region-1). The event starts first in the interval comparison since all other positive depths at 5 have length at most $v$. Thus the event remains present throughout every positive rank of 5. At rank zero the two terms are

$$
(U-T)C+(T-v)C^+ ,
$$

where $C$ is the loss from the optional labels prime to 5 and $C^+$ is the same loss with the extra condition at 7. Both coefficients are nonnegative. They need no common ordering. Apply [level set sorting](../loss0100/README.md#sorting-the-discount) to each term separately. Each loss is increasing, nonnegative and supermodular in the optional labels, so both upper bounds use the same compressed list. In particular, in a test meeting both odd quarters one must sort the two arrays separately.

At fixed binary position, adding the exceptional ninth of 270 can only decrease each coefficient. In quarter 1 they are $U-v$ and zero. Elsewhere they are the [ordinary two coefficients](../union250/README.md#the-union-across-ninths), both nondecreasing in $U$. Sort first across binary positions. The exceptional sorted row is still bounded entrywise by each of the eight identical ordinary rows. Thus the ternary sorting and averaging over the six outer ninths are valid separately in each term. The verifier uses the equivalent subtraction of $1-T$ from the coefficient $1-v$ of $C^+$ and the addition of $U-T$ times $C$.

All six comparisons give positive margins, as required.

## Verification

The [verifier](check.py) uses [five lists](weights.gz) for 703 regional tests. Both minima in units of $10^{-15}$ occur in `L30i`, with 2466257524 in [fast mode](fast.txt) and 2466257527 in [signed mode](signed.txt). The [audit](audit.txt) enumerates 4608 placements and checks 188832 projections, 10962 physical cells with multiplicity and both sorted coefficients.

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
