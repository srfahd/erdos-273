# Simultaneous private points of 70 and 210 in every quarter

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at five moduli](../fiveFV/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T` and the orientation is `111`. The classes at 150 and 210 lie respectively in the progressions $R_0$ of 30 and $R_1$ of 42 modulo 6. The four classes at 70, 100, 150 and 210 have a common digit $F$ modulo 5. There is no assumption on the region of 270.

**In each quarter of $R_1$ there is a single fibre with simultaneous private points of 70, 210 and every active mixed label of type 5, 7 or 35.** In particular this includes 420 in each of quarters 0 and 2, and 280 on its own quarter. The four columns of 28, 42, 70 and 210 modulo 7 are pairwise distinct.

Use the [fibre definitions](../liftR1/README.md#two-tests-on-the-same-grid) with the full binary and ternary coordinates fixed. Only the mixed list of the comparison is used for these three types. An active label has both those coordinates compatible with the fibre. Its type is the remaining part of its modulus after removing powers of 2 and 3. Thus 5 gives a row modulo 5, 7 a column modulo 7 and 35 one cell. A private point belongs only to its own class.

## A local test

On such a fibre fix all other labels, including the lifts at 100 and 250 whenever active. Let $V$ consist of the pairs modulo 5 and 7 attained on the fibre by integers uncovered by the fixed labels. Write $r,t,k$ for the active counts of rows, columns and cells. The two positions at 70 and 210 ensure $k\ge2$.

In each quarter some fibre satisfies the following stronger assertion. **No choice of $r$ rows, $t$ columns and $k-1$ cells, one of these cells required to be on row $F$, covers $V$.** Repetitions are permitted.

This implies the private points. If a cell lacks one, drop it. At least one of the two cells on $F$ from 70 and 210 is retained. If a row or column lacks one, move it over the cell of 70 and drop that cell, keeping 210. This works also for an intersection with the moved label since the cell of 70 is now covered entirely. Both operations contradict the assertion. Apply the result on an even quarter, where 28 and 42 are both active. The four stated columns must differ by privacy and the common digit of the two cells. The assertions on 280 and 420 use their placements from [the comparison with 270 by 30](../moreLeftFV/README.md) or [the one with 270 by 42](../moreRightFV/README.md).

Suppose the stronger assertion fails in one quarter $Q$. On every fibre of $Q$ in $R_1$ take a successful choice. Put its chosen cell on $F$ in the position of 70, drop 210, and assign the other $k-2$ cells to the remaining active cell labels. Use the chosen rows and columns as well. Leave all other fibres unchanged. This is a [local replacement](../cellGrid/README.md#local-replacement) inside the comparison.

Only low digits on active fibres have varied. The binary and ternary supports used for the price maxima are unchanged except for removing the indicated part of 210. The comparison for $R_1$ needs the individual lengths of the rows and columns with multiplicities, their supports, and the common row $F$ for the marks. All of these remain available with one mark on $Q$ and two elsewhere. The actual lifts at 100 and 250 and the position of 330 are fixed. In particular any row at 270 in $R_1$ is used only through its length and support. No structural result is applied to the modified choices.

## The second target on part of a test

Use the integer lists, cases and all preliminary placements in the two comparisons linked above. We use **none** of the new restrictions in their support tables in the price maxima. Only the tests of $R_1$ meeting $Q$ change. On $Q$ use the same reduced width at 5 in the physical bounds as for the pair, now with just one target at 7. Thus the jump in the loss at 7 is $H_7((b+1)/7)-H_7(b/7)$ instead of $H_7((b+2)/7)-H_7(b/7)$ for the compulsory count $b$. For `3N0` retain the [mark at 11 from 330](../newLeftFV/README.md#the-mark-at-11) with this smaller jump. Recompute the sorted pure and high coefficients with the changed physical factors. The rank-zero discount at 5 depends only on the individual lengths at 5 and stays unchanged.

Each test in $R_1$ is contained in one half. A test inside $Q$ has just the first target. In a test on the whole half containing $Q$, the second target remains on one entire quarter. To compress this shortened support we need increasing differences in the indicator of the second target.

Use [the two endpoint prices at 5](../even250FV/README.md#mixed-prices) with $N=1$. At the ordinary endpoint with the marks at exponent two the usual increasing differences apply. At the endpoint with exponent one put the first target permanently in the list. Write $C$ for the count of other targets of type 35, $A$ for the singleton length at 5 and $`t=(\delta_5-A)_+/(4/25)`$. Use $f$ for the [convex interpolation of the loss on rank one](../ninthFV/README.md#increasing-differences-with-the-indicator-of-the-pair), extended constantly on negative arguments. With just one target the normalized cost there is $f(C+1-t)$. With two, the common digit is suppressed first. If $t\ge1$ the two values agree. For $0\le t\le1$ the second value is $(1-t)f(C+2)+tf(C)$. Thus the increment is

```math
(1-t)_+\big(f(C+2)-f(C+1)\big).
```

This is nonnegative and increases weakly with both $C$ and $A$. For all other inputs on this rank use increasing differences with respect to the target count. The other ranks have the ordinary increment or zero. At fixed indicator the ordinary and [grouped comparisons](../group420/README.md#increasing-differences-in-the-optional-labels) give increasing differences in all remaining labels. This proves the required property.

The first target fills the binary support of the test. In the half test the second occupies binary length $1/8$ before normalization, hence [compression](../rederive339/README.md#compression-and-one-hand-calculation) uses it from binary rank 3 onwards. At exact binary rank 2 price the first target alone. Both have full ternary support within their binary intervals. At exponent one of 5 use the grouped kernel exactly where both targets occur. At exponent two use the ordinary kernel. Keep the two marks first when present, maintain the supplied order among all other labels, and round each endpoint and its weighted mean upwards. On tests entirely within $Q$ the omitted 210 is put last at zero price.

The twelve positive margins contradict the comparison required for the local replacements, proving the stronger assertion.

## Verification

The [verifier](check.py) uses 2,396 tests with multiplicity. The smallest normalized floors occur in `3NB` for quarter 3 and are 54407831070 in [fast mode](fast.txt) and 54407831072 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [30,672 physical cells](audit.txt) of region 1 with multiplicity. A [literal integration](review.py) checks the [modified mixed prices](review.txt) across both the binary and the lift strips.

With [the external inputs and evaluators](../grouped40V/README.md#verification) and assertions enabled, run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
