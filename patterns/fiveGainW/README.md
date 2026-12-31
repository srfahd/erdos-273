# Five mixed increments for orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5. Let $G,J$ denote the [distinct digits](../lift270W/README.md) of 150 and 270 modulo 5.

**If 70 has digit $G$ and 100 has digit $J$, then 240 lies outside quarter 3.** Number the quarters with 40 on quarter 1 and 28 on the even quarters.

## Seven comparisons

By [the restriction on 70](../restrict70W/README.md), 88 occupies quarter 3. Put 112 on eighth 0 and suppose 240 occupies quarter 3 in [its required progression](../finish240W/README.md) $R_0$. As in [the simultaneous restrictions](../cross70W/README.md#placements), take ninth 0 for 270 in $R_0$ and third 0 for 126 in $R_1$.

* In `o39`, 352 lies outside quarter 3. Exchange eighths 3 and 7 if necessary to put 240 on eighth 3. Leave 336 free on the half of 28 in $R_1$.
* Otherwise normalize 352 to sixteenth 3. In `iek` use both possible eighths $e=3,7$ for 240 and take $k=0,2,4$ for the eighth of 336. The exchange of eighths 2 and 6 preserves all other prescribed addresses.

Carry the descendants along in each permutation. Use the same price domains, physical counts, full prices of 240, 336 and 352, and weighted test in region 3 as in the cited comparison. Leave 600 unrestricted. No assumption on the digit of 240 enters. On ninth 0 of $R_0$ the class of 270 covers 100 wherever active. Remove its 40 thousandths there, with the corresponding singleton credit. After removal the length $a$ of the compulsory singletons at 5 is at most $848/1000$ in $R_0$ and $448/1000$ in $R_1$.

In $R_0$ the lift of 150 is excluded from the digit of 70. Use [the fractional charge](../n5V/README.md#a-fractional-charge-at-5) with one excluded lift on the entire region. There is no shortening in the ternary direction. In $R_1$ use the [union of 70 and 210 with the conditions at 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), retaining the high and pure bounds there.

## Saving on the comparison intervals

Work on a physical cell in $R_z$ before compression. Write $a,b/7,c/11$ for the compulsory individual lengths on the three axes before the additional conditions of 70, 210 and 330. Here $b\le5$ and $c\le4$. With $\gamma_p=1/(1-\delta_p)$ use

```math
B(i)=\gamma_7((b+i)/7-\delta_7)_+,\qquad C(i)=\gamma_{11}((c+i)/11-\delta_{11})_+.
```

Put $v=\gamma_5/5$, $U=\min(1,\gamma_5(1-\min(a,4/5)))$ and

```math
T=\begin{cases}
4v/5 & z=0,\\[2pt]
\min(U,2v) & z=1 .
\end{cases}
```

Use the [local product argument](../pair555T/product.md#local-bound) on the list after enlarging the events as in the two cited comparisons. When the further individual counts at 7 and 11 are $i,j$, the difference between the ordinary pair loss $Q$ and its improvement $Q^*$ is

```math
D(i,j)=C(0)B(i)+B(0)C(j)-B(0)C(0).
```

As in [the joint correction](../six/events.md#mixed-intersection-term), the improved upper bound is nonnegative, increasing and supermodular in the varying inputs. The bounds $B(0)\le1-\gamma_7/7$ and $C(0)\le1-\gamma_{11}/11$ hold. The same enlarged deletions at 7 and 11 remain available for the high and pure terms.

Use the initial interval comparison at 5 for both pair bounds. The constant term uses the upper bound $U$ on selected mass. In $R_0$ every varying label divisible by 5 uses length at most $v\le U$. The fractional event at 7 uses the interval of length $T$ within it. In $R_1$ we have $v\le T\le U$. The union supplies one extra condition at 7 on length $T$, and 330 supplies one extra condition at 11 on length $v$. With $P$ the base list independent of 5, $P^+$ that list with the union condition added and $P_s$ the full list on the comparison intervals, the upper bound for either pair function $L$ in this region is

```math
(U-T)L(P)+(T-v)L(P^+)+\int_0^v L(P_s)\,ds.
```

Thus the two nonnegative coefficients of the [union comparison](../unionR1L/README.md) apply unchanged. In $R_0$ the analogous expression is $(U-v)L(P)+\int_0^v L(P_s)\thinspace ds$. These statements rely on upper lengths only, even when actual selected mass is less than $v$. Subtract the bounds on the full physical list before sorting and telescoping the original upper bound. With just the specified marks the saving is at least

```math
C(0)\big(U B(0)+T(B(1)-B(0))\big)+z B(0)v(C(1)-C(0)).
```

This includes the constant term once. All other inputs can only increase the saving.

## Additional labels at consistent addresses

For each of 420 and 630 use the [lower length](../all296DV/README.md#increment-for-one-more-label) on the comparison intervals

```math
w=\gamma_5\left(1/5-\min(4/25,(\delta_5-a)_+)\right).
```

Indeed the full singleton sum is at least $a$. The reduction of any individual target at 7 is at most the initial spare capacity times $\gamma_5$ and at most $4\gamma_5/25$. In $R_0$ all tests have $\delta_5\le448/1000\le a$, so $w=v$. For 1050 use $w=v/5$ since the exponent of 5 is two. For each of these three labels put $p=\min(w,T)$. Its extra saving is at least

```math
C(0)\big(p(B(2)-B(1))+(w-p)(B(1)-B(0))\big).
```

For 990 and 2970 use length $v$, with no suppression at 11. Each gives at least $B(0)v(C(z+1)-C(z))$. The five savings are simultaneous by convexity of $B,C$, since inserting any earlier labels can only increase each marginal difference. This calculation uses the untruncated functions. The high and pure coefficients are unchanged.

For each such modulus $n$ its full binary and ternary part is $r=\gcd(n,864)$. At a residue $x\bmod864$ in either large region, sum the extra saving times the weight of each test containing $x$. Divide the sum by 864, taking zero on the other residues. For every $i\bmod r$ add these results over $x\equiv i\bmod r$. As in [the consistent address calculation](../all296DV/README.md#summing-at-a-consistent-address), for each permitted price address $y\bmod\gcd(n,144)$ subtract the least result over the lifts $i$ of $y$ from that cumulative price. Then maximize over the permitted addresses and zero for absence. A single physical address is used across all tests.

Round down the base, the combined singleton and initial intersection credit, and each of the five price improvements separately after normalization. All seven margins are positive. This exhausts the placements and proves the theorem.

## Verification

The [verifier](check.py) uses [five integer lists](weights.gz) and recomputes 1,185 regional tests in each mode. The least floors in units of $10^{-15}$ occur at `i74`, with 1381363366 in [fast mode](fast.txt) and 1381363368 in [signed mode](signed.txt). The [audit](audit.py) checks [256 placements, 220,304 projections, 20,970 physical cells and 486 event endpoints](audit.txt). It also integrates all 32 subsets of the extra labels for each local profile and checks 756 charges. The [price review](review.py) checks the [mixed prices with one excluded lift](review.txt) directly. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Consequence for 100

Under the hypotheses of the conditional theorem above, with no restriction on the digit of 70 beyond those hypotheses, **100 and 150 agree modulo 5 and differ modulo 25**.

Indeed by [the two remaining digits](../avoid270W/README.md#the-common-digit-of-40-and-60) and [the location of the digit of 270](../lift270W/README.md), 70 and 100 each have digit $G$ or $J$. If 70 uses $J$, apply [the simultaneous restrictions at 3 and 5](../cross70W/README.md). If 70 uses $G$, then [240 occupies quarter 3](../quarter240W/README.md), and the present theorem excludes $J$ at 100. In both cases the distinct lifts of $G$ follow from [the first witness in quarter 1](../allLeft/README.md).
