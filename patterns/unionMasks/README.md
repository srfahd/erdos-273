# Distinct digits exclude simultaneous losses of quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 lies in the progression $R_1$ of 42 modulo 6. Write $A,B$ for the sets of [witnessing quarters modulo 8](../sixQuarters/README.md#conditional-theorem).

**If the digits of 70 and 210 at 5 are distinct, then at least one of $A,B$ contains all four quarters.** In particular if both sets have size three, 70 and 210 must agree modulo 5 and differ modulo 7. The latter follows since 210 has a private point and would otherwise be contained in 70.

## Retaining the two rows on selected tests

Assume the two digits are distinct. Use [the previous placements](../unionThree/README.md#conditional-theorem) and their prerequisites. In the [transformed regions](../routes389/README.md#proof) impose region 1 on 126, 198, 330, 378 and 396, large parity on 250 and 280, and either large region on 270 and 420. Normalize the third of 126 to zero in region 1. Keep no further locations of these labels.

Suppose $i$ is outside $A$ and $j$ is outside $B$. In quarter $i$ of region 0 use the [first local replacement](../liftR1/README.md#two-tests-on-the-same-grid) after omitting 150, and in quarter $j$ of region 1 use the second after omitting 210. The supports of the other labels do not change. The prohibition of simultaneous losses applies even when either set has fewer than three elements, since we remove just one quarter per region. A tag `101-03` refers to orientation `101`, $i=0$, $j=3$. Quarter 1 contains 40. Exchanging quarters 0 and 2 as in [the six-quarter comparison](../sixQuarters/README.md#five-retained-quarters) preserves the hypotheses, leaving ten representatives per orientation.

For a binary test entirely in the three retained quarters of region 1 the original 70 and 210 have distinct digits at 5 throughout the test. Use [the union of these two rows](../union126/README.md#proof). No relation on the missing quarter is needed. Every other test uses ordinary prices. The [binary strip average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for a shortened label applies only in ordinary tests since a whole-region test meets the omitted quarter. As there, a shortened position absent from the test is put last and its charge is discarded. Every test uses the same fixed supports.

## Physical bounds

Use region $z$, binary eighth $q$, ternary ninth $y$ and the middle orientation bit $h$. Put $p=[z=1][q\bmod4\ne j]$. Count the individual lengths before marking targets.

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\ne i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid y]),\qquad 11c=1+z .
\end{aligned}
```

This counts 250 everywhere on the large parity. The column of 126 counts with multiplicity even on fibres that can reassign it. In a union test use the [same physical bounds](../union126/README.md#proof) at these lengths. The length $a$ is independent of the ninth.

For ordinary tests mark 70, 210 if $p=1$, and 330 in region 1. These are the [ordinary event bounds](../six/events.md#high-and-pure-bounds) with a single initial target at 7. No mutual restrictions on the digits are needed. Write $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$ and use the [suppression widths](../six/events.md#suppression-order-and-events). Set

```math
\begin{aligned}
D&=H_7(b+1/7)-H_7(b), &F&=z\big(H_{11}(c+1/11)-H_{11}(c)\big),\\[1pt]
J&=(w_1(a)+p w_2(a))D, &K&=v_5F.
\end{aligned}
```

The pure coefficient is $UVW-JW-KV+JF$. For the high coefficient at joint rank zero use the positive part of this expression with $U,V,W$ replaced by $U-v_5,V-v_7,W-v_{11}$, dividing by the product of reference widths. Use the usual separate factors if a reference width vanishes. At positive ranks omit corrections involving any such rank and use the ordinary positive widths. The extra event at 11 from 330 is not altered by the local replacements, as its type is 55.

Apply [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) with ternary rank averages, then combine all tests before maximizing over the address of each label. Use no additional mixed or overlap credit. All comparisons are positive, contradicting coverage.

## Verification

The [verifier](check.py) uses 20 comparisons and 2,772 regional tests including 418 union tests. The [audit](audit.txt) checks all 32 possibilities by symmetry, the projected addresses, the shortened lengths, physical coefficients and union strip averages. The minimum normalized floors are 1094076220 in [fast](fast.txt) and 1094076223 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-03`. Verification uses only integer weights from the linear programming search.

Use the [external inputs and price evaluators](../sixQuarters/README.md#verification). Run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
