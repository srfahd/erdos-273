# A shorter interval at 5 when 100 shares the digit of 70

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100`, [geometry `555T`](../loss0100/README.md#geometry) and relative orientation `111`. **If 100 and 70 agree modulo 5, then 250 occurs with odd residue.** This excludes `GT-A` of [the comparison at 100](../caseB555T/README.md). Together with the exclusion of `GT-B` there, the agreement also requires 126 to lie in the progression of 42 modulo 6.

Suppose that 250 is absent or has even residue. Use exactly the placements and high, pure and unlisted bounds of `GT-A`. In particular 250 can be charged on the small parity and no location of 126 or 198 is assumed. The two large regions, numbered 0 and 1, are the progressions of 30 and 42 in the transformed coordinates. With $q=\lfloor x/2\rfloor\bmod8$, the class at 28 lies on even $q$, 40 on $q\equiv1\pmod4$, and both 60 and 100 on odd $q$. The class at 60 is in region 1. The [common digit](../unionR1L/README.md) of 70 and 210 at 5 is denoted by $G$. On the binary and ternary coordinates 70 is present throughout both regions, and 210 throughout region 1.

## The change in mixed prices

Use the [ordinary mixed bound](../loss0100/README.md#constant-term-at-rank-zero) with the following refinement. Do not add any of the separate mixed savings of `caseB555T`.

A test in large region $z$ has level $l=1,2,3$ and takes the eighths $q\equiv r\pmod{2^{l-1}}$. Use the refinement only for whole-region tests or tests contained in the odd half of $q$. The price order must start with the following list, constructed in the indicated order.

1. Begin with 10 and append 30, 150 if $z=0$.
2. For $l\ge2$ append 100 and then also 60 if $z=1$.
3. For $l=3$ and $r=1$ append 40.

Let $d/1000$ denote the cap at 5. Require the singleton lengths of this prefix to sum to at least $d/1000$. Each of its conditions at 2 and 3 holds throughout the test, also after compression. Therefore by [the singleton procedure](../rederive339/README.md#singleton-loss-and-spare-capacity) the physical list needs no target suppression. The same holds for all compressed prefixes with any pair term. Before the prescribed prefix is complete there are only singletons. Consequently we may use the ordinary rank decomposition without suppression to calculate every increment in the order. The sublist comparison beyond the mandatory prefix uses the increasing supermodular loss at each rank.

Put $v=200/(1000-d)$ and $\eta=40/(1000-d)$. A digit at 5 has upper mass $v$. At odd $q$, the class at 100 forbids one of the five lifts of $G$ modulo 25. The singleton measure has density at most $1000/(1000-d)$, hence the upper mass of $G$ there is $v-\eta$. Since $v/5\le v-\eta$, **the reduction concerns only exact rank one of 5**. On the final strip of width $\eta$ in that rank, omit the condition at 70 and, in region 1, also the condition at 210 wherever $q$ is odd.

For a test contained in that half the omission holds throughout. For a whole-region test these two labels now have binary support of at most half the width in every row on this strip. Apply [initial interval compression](../rederive339/README.md#compression-and-one-hand-calculation) to this part separately. Both labels can be kept on the inner half and omitted on exact binary rank one. The other binary supports keep their ordinary lengths. No ternary subdivision changes. Thus the strip is modified throughout the test at levels 2 and 3, and just at binary rank one at level 1. This argument uses nonnegative widths on all pieces before compression. In region 0 label 210 is absent, so it may be omitted on this strip as well when forming the price order for the full list.

Let $C_1$ be the [pair loss](../rederive339/README.md#pair-loss) at 7 and 11 for labels with valuation at most one at 5 and a positive valuation at 7 or 11. Let $C_1^-$ be the same loss omitting 70 and 210. In the affected binary ranks replace a piece of width $\eta$ carrying $C_1$ by a piece of width $\eta$ carrying $C_1^-$. Equivalently the change in the mixed price vector is

$$
-\eta \operatorname{price}(C_1)+\eta \operatorname{price}(C_1^-)
$$

on these ranks. Each price uses the stored relative order. In particular the change applies also to increments of the other pair labels. No assertion about supermodularity of the difference is needed. The ordinary rank-zero discount at 5 is unchanged.

## Exact checks

The [verifier](check.py) evaluates both pair terms with zero exponent of 5 on the indicated labels. The fast route puts them first and prices the requisite binary strips separately. The signed route evaluates the pair maximum over the requisite rank events directly. For subtraction use each upward-rounded integer decreased by one with lower bound zero, then round the product with $\eta$ down. For addition round each fee and the final product up. Both routes use the same summation of [binary assignment and increment bounds](../quarters0100/README.md).

The [audit](audit.txt) checks all mandatory prefixes, the affected rank widths and both transcripts. The file contains 148 tests, 105 shape inequalities, 158 increment inequalities and 100 signed coefficients. The 52 refined tests consist of 15 whole-region tests, 3 halves and 34 quarters. The normalized floors in units of $10^{-15}$ are **22745796619** and **22745796620** in the [fast](fast.txt) and [signed](signed.txt) runs. They are positive, contradicting the nonpositive comparison required by a cover.

In addition, the [integer cross-check](direct.py) computes all 26,884 potential price changes directly on the grid of 25 pairs of breakpoints. Of these, 11,247 change after rounding. Both the [fast](direct-fast.txt) and [signed](direct-signed.txt) replays overestimate each adjusted fee by at most two units relative to the original rounded fee with the exact adjustment applied.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu direct.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "direct-$mode.txt" -
done
~~~
