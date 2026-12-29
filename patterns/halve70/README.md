# Shortening 70 on the half outside 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). The sole remaining word is `0100100`. In [geometries](../loss0100/README.md#geometry) `555T` and `553T` the residues at 70 and 28 **differ modulo 7**. The locations of 126, 150, 210, 250 and 270 are unrestricted.

## The exact replacement

The original classes at 28 and 70 are odd by [the parity of 28](../trim108/README.md) and [the necessity of 70](../near0100/README.md#proof). Suppose their digits modulo 7 coincide. Write $A$ for the class at 70 and $B$ for that at 28. Then $A$ splits into two lifts modulo 140. Exactly one of them lies inside $B$ since $\gcd(28,70)=14$ and $\operatorname{lcm}(28,70)=140$. Replace $A$ by the other lift $A\setminus B$. This preserves the union with $B$ exactly.

We use 140 as an auxiliary class in the low comparison. No admissibility of 140 is needed. The original 70 still accounts for exactly one label. Its location at 5 and 7 is unchanged in both progressions. The only change in the mixed price table is that the binary depth of that label increases from one to two. The high-stage budgets for the original cover are unchanged. All low comparisons apply to the shortened list because it has the same forbidden set.

Use [the transformed regions](../routes389/README.md#proof) with binary sixteenth $t$, eighth $q=t\bmod8$ and large region $z$. Normalize 28 to even $q$. The retained lift uses **odd** $q$ simultaneously in regions 0 and 1. In a whole-region test its binary length is half that of the old class. In a test contained in the even half omit the label by [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). In a test in the odd half retain it throughout. The verifier keeps the key 70 for summing the weighted prices. Its even transformed parity together with the omission rule gives exactly the same tests as the single address 2 modulo 4 of the retained lift. In particular there is no separate choice of half in the two regions.

## Eight comparisons per geometry

Use [the orientations](../traceOneFull/README.md#proof) $s,h,p$ of 40, 60 and 100 relative to 28. Here [100 is odd](../even100C/README.md), 60 lies in region 0 and 66 in region 1. On the binary and ternary axes, before the shortened target, the following are lower bounds on the individual lengths at 5, 7 and 11.

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\bmod2=p]+200[q\bmod4=s]\\[1pt]
      &\quad +200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z .
\end{aligned}
```

The first line uses 10, 30, 100, 40 and 60. The other lengths use 28, 42, 22 and 66. In particular there is no discount from the location of 210. This label is still priced over every allowed region, in the same list as the shortened 70.

Use [the enlarged event at 5](../six/events.md) with one marked target at 7 on odd $q$, none on even $q$ and no further marked targets at 7 or 11. When present, suppress the target first and use its first comparison length $w_1(a)$. With no marked target the ordinary separate factors suffice. In detail let $g=[q\text{ odd}]$, $U=1-H_5(a)$, $V=1-H_7(b)$, $Y=1-H_7(b+g/7)$ and $W=1-H_{11}(c)$. The extra joint deduction before the factor at 11 is $w_1(a)(V-Y)$. The pure coefficient is

```math
\big((U-w_1(a))V+w_1(a)Y\big)W.
```

Use the [signed bound for high charges](../six/events.md#high-and-pure-bounds). Apply [the compression through single eighths](../octQ0/README.md#tests-at-depth-four) and [the actual small-region grids](../other553T/README.md#proof). The implementation includes [the mixed intersection term](../six/events.md#mixed-intersection-term), which is zero for all sixteen saved comparisons. No overlap or grouped correction is used.

## Verification

The [verifier](check.py) uses eight files in `555T`. Reusing the weights in `553T` gave a negative floor for `111`, so that comparison uses a ninth file. Both the [fast](fast.txt) and [signed](signed.txt) runs yield positive normalized floors with minimum 1904856071 in units of $10^{-15}$ in `555T` at `111`. The [audit](audit.txt) covers 2,007 regional tests, 352 local omissions, 503,552 projected residues and 239 distinct profiles. The [mask check](halfmask.txt) tests the projection rule for 8,960 combinations of geometry, orientation, region and binary address. It makes no claim about the signs for the other geometries. This proves the contradiction in the two stated geometries.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). Run the programs as separate processes because the verifier changes the binary depth in the shared low table. Run with assertions enabled.

~~~sh
python3 -B halfmask.py | diff -u halfmask.txt -
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
