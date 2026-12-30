# Six parities when 150 needs just the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101`, 150 in $R_0$ and 210 in $R_1$. Let the two sets of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) be $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$. In this orientation 28 and 60 meet the same half of the odd integers. The class at 40 meets quarter 1 and 100 meets quarters 1 and 3.

**The six classes at 112, 240, 280, 336, 420 and 462 occur and are odd.** Among these, the four classes with modulus divisible by 3 lie in $R_0$ or $R_1$.

## Proof

Use [the placement of 126](../force126T/README.md) with 42 in $R_1$. By [the distinct-digit theorem](../allLeft/README.md), 70 and 210 agree modulo 5. Their digits at 7 differ, since otherwise 70 covers 210, precluding a witness for 210.

Suppose one listed class is absent or even. Use a nominal even address if absent. In [transformed coordinates](../routes389/README.md#proof) this requires odd parity for that class. A class confined to the progression of 6 can first be deleted, preserving both witness sets in the two other odd progressions.

In region 0 use the local choices on quarters 1 and 3 to remove 150 there. These choices preserve the other active low types, possibly changing their digits at 5 or 7. Keep all of region 1 unchanged. This gives the [grouped comparison with full second support](../fourTwo/README.md#retaining-the-common-digit-in-the-full-region). In region 1 group 70 and 210 when $2\gamma_7/7\le1$ and use ordinary prices otherwise. In region 0 the retained support of 150 is exactly a binary interval of depth two. Use the [prescribed lengths](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on intersection with each test.

Normalize 126 to third zero of region 1. For region $z=0,1$, binary eighth $q$ and ternary ninth $j$ the compulsory individual lengths are

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+240[z=0][q\text{ even}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

At 7 mark 70 and in region 1 also 210. There is no mark at 11. Use the [enlarged event bounds](../six/events.md) and [binary and ternary compression](../octQ0/README.md#tests-at-depth-four). The [six positive integer comparisons](fast.txt) contradict coverage in every proposed case.

## Verification

The [verifier](check.py) uses 828 regional tests. The smallest final floor in units of $10^{-15}$ is 28066202649 in [fast](fast.txt) and 28066202650 in [signed](signed.txt) arithmetic for 336. The [audit](audit.txt) checks projections, physical counts, complements, interval integrals and rank profiles separately.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
