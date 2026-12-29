# Five quarters for the two progressions together

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 lies in $R_1$.

Use the [two fibre tests modulo 25 and 7](../liftR1/README.md#two-tests-on-the-same-grid). Let $A$ be the set of quarters modulo 8 in which some fibre of $R_0$ passes the first test, and $B$ the set for the second test in $R_1$. Thus on a witnessing fibre in $A$ even a local rearrangement cannot save one lift of type 25. On one in $B$ it cannot save one cell of type 35.

**In all eight orientations**

```math
|A|\ge2,\qquad |B|\ge2,\qquad |A|+|B|\ge5 .
```

Consequently one quarter has witnesses in both progressions, on necessarily distinct fibres since the progressions are disjoint. At least one of 150 and 210 has private points on at least three quarters. At every witness in $B$ all active eligible labels of types 5, 7 and 35 have private points, including 70, 210 and whichever of 280 and 420 are active there.

## One quarter of 210

The [comparison for 150](../quarters150/README.md) already gives the first inequality. Suppose $B$ is contained in one quarter $i$. Retain the original classes there and in $R_0$. On all other fibres in $R_1$ use the failing choices of the second test after omitting 210. This leaves an auxiliary class modulo $\operatorname{lcm}(210,8)=840$ on the retained quarter. An auxiliary class provides a bound in the comparison and need not be among the permissible moduli of the original problem.

Use [the same orientation bits and symmetry](../quarters150/README.md#comparison) to test $i=s,s+2,1-s$. Retain [the unshortened individual lengths](../tryR0/README.md#calculation) including 150 on all of $R_0$. In particular the physical contribution of 150 is $40[z=0]$ in thousandths. At each binary eighth $q$ of region $z$ use [the ordinary targets](../twoWeak/README.md#two-ordinary-targets) with

```math
J=\big(w_1(a)+[z=1][q\bmod4=i]w_2(a)\big)
\big(H_7(b+1/7)-H_7(b)\big).
```

In the mixed calculation assign binary depth three to 210. Omit its price in region 1 for a test at depth $l$ and address $u$ if $u\not\equiv i\pmod{\min(4,2^{l-1})}$. As in the comparison for 150 this uses the same quarter in all tests. The resulting 24 positive comparisons exclude the proposed concentration of $B$.

## Two quarters each

Suppose now that both $A$ and $B$ have size two. In $R_0$ retain 150 only on $A$ and in $R_1$ retain 210 only on $B$. Elsewhere in their respective progressions use failing choices of the corresponding fibre tests. These [local replacements](../cellGrid/README.md#local-replacement) take place on disjoint fibres. No other support changes. Count the individual lengths with multiplicity but **ignore** 150 and 210 in the lower bounds for the compulsory lengths and marked events. Thus these are exactly [the physical bounds with only 70 marked](../even210/README.md#physical-lengths).

Both shortened labels are still charged in the mixed calculation. Give each binary depth two, keeping its ternary depth one and all remaining factors. In any fixed ternary row their binary supports each have length at most $2/8=1/4$ on the full binary axis. Even on opposite halves the union of two quarters has intersection of length at most $\min(u,1/4)$ with any tested part of width $u$. This is precisely the hypothesis of [the initial interval argument](../rederive339/README.md#compression-and-one-hand-calculation). The ternary restriction is unchanged across the binary support. Do not impose any binary address or omit any mixed price on the basis of the two quarters. The one region for each charge remains fixed in all tests.

Thus each orientation takes just one comparison for all 36 choices of the two pairs. All eight margins are positive. This proves the sum bound, and the shared quarter follows since there are only four odd residues modulo 8. The private point conclusions follow from [the fibre tests](../liftR1/README.md#two-tests-on-the-same-grid).

## Verification

The [verifier](check.py) takes no overlap or extra mixed credit. The [audit](audit.py) checks the choices of quarters, mixed depths and physical coefficients in both sets of comparisons. The table gives minimum normalized floors in units of $10^{-15}$.

| Comparison | Tests | Minimum case | Fast | Signed |
|---|---:|---|---:|---:|
| [One quarter of 210](audit.txt) | 2,767 | `1010` | [163024339](fast.txt) | [163024340](signed.txt) |
| [Two quarters each](both-audit.txt) | 532 | `001` | [16598385738](both-fast.txt) | [16598385739](both-signed.txt) |

The first run omits the incompatible price in 431 tests. The weights were obtained by linear programming. Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run each command in its own Python process with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --both | diff -u "both-$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B audit.py --both | diff -u both-audit.txt -
~~~
