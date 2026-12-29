# Simultaneous private points on the half of 28 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Assume 210 lies in $R_0$. Write $H$ for the residue of 28 modulo 4, viewed as a set of integers.

Let $M=2^a3^b$ be divisible by 12 and by the binary and ternary parts of every modulus in the finite cover. A fibre is a residue class modulo $M$. A label is active on a fibre if its binary and ternary requirements hold there. Use the [eligible labels](../quarter280/README.md#conditional-theorem), namely the present labels on the mixed price list with residual modulus exactly 5, 7 or 35 after removing all factors of 2 and 3.

**There is one fibre in $H\cap R_0$ where every active eligible label has a private point.** This includes 70 and 210 simultaneously. In that fibre each active eligible label of residual modulus 5, including 10 and 30, has **at least two private points with different residues modulo 7**. Consequently **210 differs from 28 modulo 7**. The implication applies to all [35 geometries](../loss0100/README.md#geometry).

## Local reduction

The [placement comparison](../jointR0/README.md) puts 126 in $R_1$ and 150 in $R_0$. By [the digit theorem](../unionGrid/README.md), 70 and 210 have a common digit at 5 and distinct digits at 7. Both are active throughout $R_0$ on the first two axes.

First suppose that in each fibre in $H\cap R_0$ at least one active eligible label lacks a private point. We apply the [local replacement](../cellGrid/README.md#local-replacement) inside this set alone. In each fibre choose an active eligible label without a private point. If it is 210, omit 210 there. Otherwise replace the chosen label by the projection of the 210 condition onto its type, and omit 210. This projection specifies the digit at 5, the digit at 7 or both. It covers the whole old 210 condition on that fibre. Points lost from the chosen label outside 210 already had other coverage.

The first two coordinates of each remaining label in these fibres are unchanged. Only the low digits at 5 and 7 may vary. This affects neither the compulsory individual lengths nor the support or type used in the mixed prices. The only marked target here is 70. Even if its digits change, no equality to another marked target is needed here. Leave all conditions unchanged elsewhere. In particular 70 and 210 retain their original common digit in the other half of $R_0$. The high budgets for the original cover still apply, as in [the fibre argument](../half420R/README.md#why-the-low-digits-may-vary).

## A second label of type 420

The retained part of 210 occupies the half opposite 28 in $R_0$. Its binary depth has increased from one to two, giving a virtual label of the same type as 420. The **actual** 420 remains a separate label with every destination allowed, including absence by a nominal assignment.

Use the [transformed regions and orientations](../halve70/README.md#eight-comparisons-per-geometry), with $q$ the binary eighth, $j$ the ternary ninth, $s,h,p$ the orientation bits of 40, 60 and 100, and $z=0,1$ a large region. The half of 28 has even $q$. Put the third of 126 in region 1 at zero. Use the [physical lengths for 210 in region 0](../odd420R/README.md#proof) with the following modified number $g$ of marked targets at 7 on a single digit of 5.

```math
\begin{aligned}
1000a &=200+240[z=0]+40[q\equiv p\bmod2]+200[q\equiv s\bmod4]\\[1pt]
      &\quad +200[z=0][q\equiv h\bmod2],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z,\\[1pt]
g &=1+[z=0][q\text{ odd}].
\end{aligned}
```

Write $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$. Use the [enlarged event](../six/events.md) with no further targets, and set $J=w_1(a)(H_7(b+g/7)-H_7(b))$. Use the pure coefficient $(UV-J)W$. For joint rank zero of 5 and 7 take $\max(0,(U-v_5)(V-v_7)-J)$ before the factor at 11. Use separate discounts at the other ranks and if a reference width vanishes. Apply [compression through binary eighths](../octQ0/README.md#tests-at-depth-four) and the [actual deleted row counts](../unionGrid/README.md#proof). No mixed intersection credit or overlap correction enters.

In transformed coordinates the retained label at 210 has address 6 modulo 12. Use the original key 210 and the original projection 0 modulo 6 with the following rules.

* In a whole test in region 0, use ordinary mixed prices with the increased binary depth. The label occupies half the binary axis.
* In tests contained in the even half of $q$ in region 0 omit the price of 210 by [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation).
* In tests contained in the odd half of $q$ in region 0 both 70 and the shortened 210 are compulsory throughout the test. Use [grouped prices](../group420/README.md#grouping-the-targets) for these two labels when $2v_7\le1$ and ordinary prices otherwise.

These rules use one fixed address across all tests. All other labels keep their original projections. The local digits enter the pointwise counts only after conditioning on the two base coordinates. The high and pure bounds and the mixed increments therefore remain valid for the local replacements before taking weighted sums. Use [the same maximization](../quarter70/README.md#weighted-comparisons) of the combined prices for each label.

Each resulting comparison contradicts the nonpositive bound required of a cover. This proves the claimed fibre. Agreement of 210 and 28 modulo 7 would cover every point of the 210 class in $H$ by the 28 class, contradicting the private point there.

## Multiplicity in the witnessing fibre

The same comparison gives the stronger [grid conclusion without a prescribed pair](../cellGrid/README.md#without-a-pair) in $H\cap R_0$. Indeed on this half the only marked label remaining is 70. All active eligible labels may be assigned arbitrary digits of their own types on each fibre there, as in the local reduction. Thus in some fibre the grid of pairs at 5 and 7 left by the ineligible classes cannot be covered after losing one cell position, even by reassigning the other rows, columns and cells. This implies all the private points above on that fibre. In the actual covering the cells of 70 and 210 use one row and two different columns. The row exchange in that argument therefore forces at least two private points with different residues modulo 7 for each active eligible singleton at 5.

## Verification

The [verifier](check.py) uses 280 comparisons across the 35 geometries. The [audit](audit.txt) tests 8,834,112 projected residues and 855 physical profiles, including the correspondence with the retained address 6 modulo 12. Among 19,565 regional tests, 1,579 use grouping and 966 omit 210 locally. The minimum normalized floors are 12560204972 in the [fast replay](fast.txt) and 12560204973 in the [signed replay](signed.txt), in units of $10^{-15}$. Both minima occur in `333T` with orientation `111` and were recalculated with the Python grouped evaluator.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). The archived full runs also use the [grouped accelerator](../pairedFast/README.md). Omit `--paired` to check every grouped test with Python integers instead. Run the scripts in separate processes with assertions enabled because the verifier changes the binary depth in the shared mixed table.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 1 --minimum
done
~~~

## A transfer from either progression

Let $D$ be the class at 210 in **either** progression. Suppose all its private points lie in a single half $K$ modulo 4. Write $E=D\cap K$, a class modulo 420. The following restrictions use the theorem above only for covers in which 210 lies in $R_0$.

* The class $F$ at 420 must occur. Otherwise place 420 on $E$ and delete 210, contradicting [the necessity of 210](../even210/README.md).
* If $F$ is disjoint from $D$, **420 is odd and has a private point**. If $F$ lies in $R_0$, it must be in the half $H$ of 28. Its digit at 5 agrees with that of 70, and its digit at 7 differs from those of 70 and 28. In this case 150 lies in $R_0$ and 126 in $R_1$.
* Otherwise $F$ is contained in $D$. This can only occur with $D$ in $R_1$ by [the parity and necessity of 420 in the other case](../odd420R/README.md). Here $F=D\setminus E$, and some point of $F$ is covered only by $D$ and $F$.

Indeed in the disjoint case put 210 on the projection $B$ of $F$ modulo 210 and put 420 on $E$. The old points of $D$ outside $E$ had coverage by unchanged classes. Also $B$ and $D$ are disjoint, so the new private points of $B$ are exactly the old private points of $F$. This follows because every point of $B$ outside $F$ already had unchanged coverage. Apply [the odd placement](../even210/README.md) to this new 210. If it lies in $R_0$, apply the [location](../jointR0/README.md), [digit](../unionGrid/README.md) and [half](#conditional-theorem) conclusions in that cover. A private point on $H$ transfers back to $F$, and 420 is divisible by 4.

In the nested case $F$ cannot equal $E$, since $D$ must have a private point. Removing $F$ leaves a cover. After deleting $F$, some private point of $D$ must lie outside $K$ by the absent case. Such a point was covered only by $D$ and $F$.

Consequently, whenever $F$ lies in $R_0$, **the private points of 210 occupy both halves** if any one of the conditions on $H$, the digits of $F$, or the placements of 150 and 126 in the second item fails. The nested case is then impossible.

If $D$ lies in $R_1$ with its private points confined to $K$ and $F$ lies in $R_0$, apply [the simultaneous result for 420 in the progression of 42](../half420R/README.md) to the exchanged cover. It gives simultaneous private points of 70 and the new 420 in a fibre of $R_1$ inside $K$. There the two covers agree up to exchanging the two labels, so the original 70 and 210 have simultaneous private points on that fibre.

The [exchange check](exchange.py) works on the common period 420. It verifies the local replacements for the minimum required coverage by the unchanged classes. Adding further unchanged coverage preserves the private-set identity.

~~~sh
python3 -B exchange.py | diff -u exchange.txt -
~~~
