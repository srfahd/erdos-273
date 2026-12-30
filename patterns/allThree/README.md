# Locating 198, 330 and 396 for any two sets of three witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three.

**The classes at 198, 330 and 396 all occur in $R_1$.** Each differs from 66 modulo 66 and from 22 modulo 22. Also 396 differs from 198 modulo 198.

## Proof

When both sets are `012` the result is [already proved](../powerThree/README.md#conditional-theorem). For the remaining nine pairs up to the [exchange of quarters 0 and 2](../all378/README.md#proof) use [the four odd classes](../allPair/README.md) and [the location of 378](../all378/README.md). In transformed coordinates put 126 and 378 in region 1, keep 250 and 280 on the large parity and each of 270 and 420 in one of the two large regions. Normalize 126 to third zero of region 1. Leave the ninth of 378 and the quarter of 88 free throughout.

First test each of 198 and 330 separately for absence or occurrence outside region 1. Forbid residue 4 modulo 6 to the selected label and leave the other two unrestricted. If the class is absent, give it a nominal small address. Once these comparisons are positive, impose region 1 on **both** 198 and 330, then test 396 for absence or occurrence outside region 1 in the same way. Denote the label under test by $m$.

Retain 150 only on $A$ in region 0 and 210 only on $B$ in region 1. Use the same [local replacements and mixed prices](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on the shortened supports, with a binary strip average in every depth-one test of either large region. The [compulsory lengths](../powerThree/README.md#proof) count 250 throughout and 126 on the specified third, with multiplicity even where the low digits can vary. Write $q$ for the binary eighth, $j$ for the ternary ninth, $z$ for the region and $h$ for the middle orientation bit.

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

Use [ordinary event prices](../six/events.md) with $g=1$ for 70, $p=z[q\bmod4\in B]$ for 210 and $r=z[m=396]$ for 330. The last event is available throughout region 1 when testing 396, since 330 has residual type 55 and its position cannot move in the local replacements. The other tests require no such event. No digit agreement is needed. The bounds have $7b+p\le4$ and $11c+r\le3$. Evaluate the physical mixed intersection credit on the full list and apply [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) to the original prices. No singleton excess arises.

All margins are positive, contradicting each proposed absence or displacement. The assertions about congruences follow by deletion as [for the pair `012`](../powerThree/README.md#proof). Each of the divisors and the corresponding larger label has residual type 11 or 55. Under containment the union of the fixed labels would be unchanged on every fibre after deletion, preserving both sets of witnesses.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) in two parts. The first is a list of orders shared across comparisons. For a regional test in the second part the last entry of the test key is a zero-based index into that list. A tag `111-013-013-396` specifies orientation `111`, $A=B=\lbrace 0,1,3\rbrace$ and $m=396$.

The [audit](audit.txt) covers 90 relative positions using 54 comparisons, 5,345 regional tests and 472 strip averages. It checks the dictionary of 620 orders, 1,699,488 projected residues and 2,088 physical profiles. The minimum normalized floor is 1845028616 in [fast](fast.txt) and [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-013-023-396`. All recorded credit floors are zero.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
