# Private points at 280 and 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the location theorem at 420](../even420V/README.md#conditional-theorem). In particular 70, 210 and 60 agree modulo 5. Call a class large if its original residue is odd and small if even. A private point belongs only to its own class of the covering.

**The class at 280 must occur and have a private point.** Moreover the following hold.

* For a large 280, removing 280 and 420 together exposes at least three residues modulo 840 in $R_0\cup R_1$.
* For a small 280, the private points of 420 meet both quarters of its half. The quarters are the two lifts of this class modulo 840.
* If 420 is in the half of 60 and agrees with 40 modulo 5, then 280 is large and has a private point in each of $R_0$ and $R_1$.

Here a residue is exposed if it contains a point uncovered after the stated removals. The first claim counts jointly exposed residues, including residues with points originally covered by both classes and by no other.

## Two comparisons

Start with the original cover. The [location theorem](../even420V/README.md) puts 420 in one of the two large progressions. Retain all the hypotheses, assignments and estimates on the *other* labels from its proof. We use two alternatives for the low labels in the comparison.

1. Delete 280 and 420, using up to two arbitrary classes modulo 840 on the large parity instead.
2. Keep a small 280 and replace 420 by up to one arbitrary class modulo 840 on the large parity.

Neither alternative can cover. To see this, apply [the same nineteen comparisons](../even420V/README.md#physical-comparison) to these lists. Nothing in that physical calculation marks either 280 or 420, or uses either as a singleton. The same applies to the new labels, whose exponents at $2,3,5,7,11$ are $(3,1,1,1,0)$. For the mixed prices each new label therefore enters an ordinary increment in the order at its specified position. In particular it is outside the initial group of 70 and 210. In transformed coordinates use a separate even address modulo $\gcd(840,144)=24$ per label, maximizing after summing prices across tests. The small 280 in the second comparison keeps its original exponents and a transformed odd address modulo 8. An unused slot may be filled arbitrarily on its allowed parity.

The auxiliary labels are only used to bound coverage. Indeed $841=29^2$, so 840 is not an allowed modulus of the original problem. The [low-price construction](../rederive339/README.md#3-derivation-of-the-low-prices) uses the exponents and counts the active restrictions with multiplicity. Its telescoping comparison works for separately indexed restrictions, even when their exponents coincide. The [unlisted costs and high estimates](../rederive339/README.md) are those for the original cover, since the changes affect only these two listed slots. In particular no structural theorem about shifted-prime covers is invoked on a modified list. The argument excludes these two replacements with the other original data fixed.

## Consequences

If 280 were absent or removable, the two lifts modulo 840 of the original 420 would give the first alternative. Thus 280 has a private point.

If 280 is large, its contribution outside $R_0\cup R_1$ is covered by 6. If at most two residues were exposed inside that union, two auxiliary labels would suffice. If 280 is small and the private points of 420 are in just one quarter, that quarter gives the second alternative.

Finally suppose 420 lies in the half of 60 and uses the digit of 40. Then 40 covers its entire quarter 1. Its private points are therefore confined to quarter 3, forcing 280 to be large. After both deletions, all exposures in the two large regions lie in just three possible residues modulo 840. These are quarter 3 of 420 and the two traces of 280, one in each region, since $\operatorname{lcm}(280,6)=840$. All three must be distinct and exposed. A point exposed in either trace of 280 cannot be on 420, because quarter 1 of 420 is still covered and its quarter 3 is a different residue. Hence each trace contains a private point of 280.

## Verification

The [verifier](check.py) uses the two dictionary keys $840$ and $-840$ to distinguish independent labels of the same positive modulus. It reuses the weights at [the preceding step](../even420V/README.md#verification). The two-label minimum floor is 50070877018 in `0D` in both modes. With one label and a small 280 it is 74311629688 in [fast mode](fast.txt) and 74311629689 in [signed mode](signed.txt), in `0F`. Units are $10^{-15}$.

The [independent projection check](audit.py) keeps the original positive names and calculates the two maxima directly from addresses modulo 24. It recovers [all 38 signed margins](audit.txt) without the signed keys. Every test starts at ternary rank at least one, so ternary exponents zero and one give identical activity within a test. In particular the change to the mixed integrand is exactly the removal of the old 420 at binary rank two. The [price check](review.py) integrates the difference on this rank and compares it with the difference of the rounded prices. The former, rounded up, can exceed the latter by at most one unit. See [the results](review.txt).

Use [the preceding inputs and evaluators](../even420V/README.md#verification) in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
for name in audit review
do
    python3 -Bu "$name.py" "$NOTE25" "$UPDATE" --signed | diff -u "$name.txt" -
done
~~~
