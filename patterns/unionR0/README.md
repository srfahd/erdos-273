# The two digits of 70 and 210 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose the classes at 150 and 210 lie in $R_0$ and the class at 126 lies in $R_1$.

**The classes at 70 and 210 agree modulo 5 and differ modulo 7.** There is no restriction on the locations of 180, 198, 250, 270, 330, 396 or 420 in this implication. In particular we use the charge of 70 in both large regions.

## Proof

By the [private point theorem](../near0100/README.md), 70 and 210 are disjoint. Both are odd, so agreement at 5 implies disagreement at 7. Assume their digits at 5 are distinct. In the [transformed regions](../routes389/README.md#proof) let $q$ denote the binary eighth and $j$ the ternary ninth. Use the same [binary orientations](../halve70/README.md#eight-comparisons-per-geometry) $s,h,p$ of 40, 60 and 100 relative to 28, which is on even $q$. Put 126 on the first third in region 1. In both regions $z=0,1$ use the following compulsory individual lengths at 5, 7 and 11 before the events for 70 and 210.

```math
\begin{aligned}
1000a &= 200 +240[z=0]+40[q\equiv p\bmod2]+200[q\equiv s\bmod4]\\[1pt]
      &\quad +200[z=0][q\equiv h\bmod2],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

These count 10, 30, 150, 100, 40 and 60 at 5, 28, 42 and 126 at 7, and 22 and 66 at 11.

**Region 0.** The two distinct digits of 70 and 210 at 5 form an event with one extra individual condition at 7. The digit at 7 can depend on the digit at 5. Both labels are present throughout region 0 on the binary and ternary axes, since 70 is odd and 210 lies in $R_0$. Thus the [enlarged union argument](../other0100/README.md#enlarged-union-in-region-1) applies here with the regions exchanged. Write $U=1-H_5(a)$, $v=\gamma_5/5$, $T=\min(U,2v)$. Enlarge the union to mass $\min(m,T)$, where $m$ is the total mass at 5. The extra condition then applies throughout this event, and the mass off it is bounded by $U-T$. The [mixed price](../unionR1L/README.md#union-in-region-1) has rank-zero term $(U-T)C+(T-v)C^+$ at 5, in the notation of that argument. Its value at the empty optional list is charged to 210. The increment for 70 in region 0 is zero **only because both labels have already been incorporated in this event**. The distributions of $U$ and $T$ are independent of $j$, as required by the strip comparison.

**Region 1.** There is a single marked target at 7 from 70. Keep ordinary mixed prices, including 70. Use the [enlargement for one target](../six/events.md) with its first comparison length $T=w_1(a)$.

In both regions let $V=1-H_7(b)$, $Y=1-H_7(b+1/7)$ and $W=1-H_{11}(c)$. Use the pure coefficient $((U-T)V+TY)W$. For joint rank zero of 5 and 7 take the signed width

$$
\max\big(0,(U-v)(V-v_7)-T(V-Y)\big)
$$

before the factor at 11. Keep the separate bounds for positive rank of either 5 or 7. Apply the [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) with the actual `555T` diagrams. No mixed intersection credit, overlap correction or extra location hypotheses enter these inequalities.

## Verification

The [verifier](check.py) uses the [two-digit price implementation](../unionR1L/check.py) with region 0 as the source for every strip of the enlarged union. The [audit](audit.txt) tests 251,776 projected residues and 26,532 physical cells with multiplicity, including the sorted strip bounds. Across the eight orientations there are 904 regional tests, 640 shape records, 1,471 increment inequalities and 810 slope records. The minimum normalized floors are 48130328692 in the [fast replay](fast.txt) and 48130328693 in the [signed replay](signed.txt), in units of $10^{-15}$, both in `111`. All are positive, contradicting the nonpositive bound required of a cover.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). Run here with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
