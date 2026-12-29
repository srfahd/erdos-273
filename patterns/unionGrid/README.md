# The two digits of 70 and 210 in all geometries

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose the classes at 150 and 210 lie in $R_0$ and the class at 126 lies in $R_1$.

**In all 35 geometries, the classes at 70 and 210 agree modulo 5 and differ modulo 7.** The [location comparison](../jointR0/README.md) supplies the assumptions on 126 and 150 when 210 lies in $R_0$.

## Proof

Use the [contradiction for `555T`](../unionR0/README.md) and its notation. For the other 34 [geometries](../loss0100/README.md#geometry) assume again that the two digits at 5 are distinct. The compulsory lengths and event choices are unchanged. In particular 70 is charged in both large regions, through a union with 210 in region 0 and alone in region 1. No positioning of 180, 198, 250, 270, 330, 396 or 420 is assumed.

Use the actual [row and column deletions](../columns1100/README.md#simultaneous-rows-and-columns) and charge every retained auxiliary label over its allowed addresses. In each large region $z$ let $d$ be the number of deleted rows out of 81. Use the [deleted-row comparison](../unionLossR1/README.md#physical-factors-on-the-surviving-rows) as follows.

* The individual length at 5 depends only on the binary position. In region 0 the two labels still occur together above every retained binary and ternary position. The coefficients $U-T$ and $T-v$ in the union price therefore have identical binary histograms in all surviving rows. The ordinary mixed discount in region 1 has this property as well. Use the actual number of rows in the compressed strip weights.
* The physical high and pure bounds in region 1 can vary with the third of 126. Normalize that third to zero by a permutation in region 1. Keep the third unrestricted in the mixed comparison. Only the number of removed rows enters the following estimates, so their possibly changed locations impose no condition.
* For a given binary band, denote by $v_1\ge v_2\ge v_3$ the three high factors before deletion, one per ternary third. Each has multiplicity 27. The inner 27 rows have factor at most $v_1$. For the outer $54-d$ rows take the mean after deleting the $d$ smallest entries and the 27 largest ones, namely

$$
\frac{27v_2+(27-d)v_3}{54-d}.
$$

Indeed the ordered list after arbitrary deletions is bounded entry by entry by the original list with its smallest $d$ entries removed. All outer rows have ternary rank one, with the same compressed charge, so only their sum enters. For a pure label use the largest factor when 9 divides its modulus, and the mean of the largest $81-d$ entries otherwise. Apply these estimates separately, including in region 0 where the three factors coincide.

This gives the same family of necessary nonpositive comparisons as in `555T`. All computed floors are positive. As the two odd classes are disjoint, their forced agreement at 5 implies disagreement at 7.

## Verification

The [verifier](check.py) recomputes all prices for each of the 272 additional comparisons. It reuses weights from `555T` in 53 of them. The other 219 certificates are stored by geometry. The [audit](audit.txt) reconstructs the projections, geometry, compulsory physical factors and surviving bands from the literal lists of 81 rows. It also checks the two coefficients used for the union in region 0.

The audit checks 32,000 pure fees, 8,582,336 projected residues and 763 distinct physical profiles. There are 22,191 regional tests, of which 4,129 use the two-digit union. The minimum normalized floors in units of $10^{-15}$ are 230691839 in the [fast replay](fast.txt) and 230691840 in the [signed replay](signed.txt), both in `553D` with orientation `111`.

The [direct calculation](direct.txt) evaluates the two rank-zero coefficients by [independent integration](../unionR1L/direct.py) at the signed minima of both this step and the preceding one. It gives 230691840 here and 48130328693 in `555T`, both positive.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled. The last number in the replay command gives the number of workers. Appending `--minimum` replays the comparison with the smallest archived margin for that mode.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -Bu direct.py "$NOTE25" "$UPDATE" | diff -u direct.txt -
~~~
