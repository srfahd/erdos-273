# Six quarters for orientations 101 and 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 is in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Let $A,B$ denote the sets of quarters modulo 8 admitting the respective witnesses of [the two grid tests](../liftR1/README.md#two-tests-on-the-same-grid).

**Both sets have at least two elements and**

```math
|A|+|B|\ge6,\qquad |A\cap B|\ge2 .
```

In particular at least two odd residues modulo 8 contain private points of both classes, in their respective progressions. If either set contains only two quarters, the other contains all four. The [digit consequences](../sixDigits/README.md) include constraints on the positions of 280 and 420.

## Five retained quarters

The [five-quarter theorem](../fiveQuarters/README.md) reduces a failure to sizes two and three in either order. Retain the actual labels in the indicated quarters. In each remaining fibre of $R_0$ or $R_1$ remove respectively 150 or 210 and use the failing choices of the corresponding test. These are disjoint [local replacements](../cellGrid/README.md#local-replacement). The other labels keep their binary and ternary support. No agreement or disagreement of 70 and 210 is imposed. No condition on 126, 280 or 420 is needed here.

Quarter 1 is that of 40 and the half of 28 consists of quarters 0 and 2. Interchanging those two quarters, with all their finer binary addresses, preserves every prescribed orientation and the geometry. For either order of the sizes there are 24 ordered pairs of sets, four fixed by the interchange and ten orbits of size two. Thus the 96 possibilities over both orientations require 56 comparisons. A tag such as `111-013-13` gives the orientation followed by the two retained sets in order.

## Physical lengths

Let $q$ number the binary eighths and $z=0,1$ the large regions. The middle bit $h$ specifies the half of 60. Use

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A],\\[1pt]
7b &=[q\text{ even}]+z,\qquad 11c=1+z,\\[1pt]
J&=\big(w_1(a)+[z=1][q\bmod4\in B]w_2(a)\big)
\big(H_7(b+1/7)-H_7(b)\big).
\end{aligned}
```

These are the [ordinary event bounds](../twoWeak/README.md#two-ordinary-targets), retaining the lift of 150 in $A$ and the second mark of 210 in $B$. The physical lengths count the individual conditions with multiplicity. There is no overlap or extra mixed credit. Use [the same compression](../fiveQuarters/README.md#two-quarters-each) with the following refinement for the mixed prices.

## Three quarters in a mixed test

The shortened label in a given large region is 150 or 210, never both. On the full binary axis one quarter of the odd parity has length $1/8$. The labels retain their ternary depth one. At binary test depth $l$ the width before any other restrictions is $2^{-l}$. Use the actual intersection with the tested address. Place absent labels among 150 and 210 last in the price order and set their prices to zero. Since they are absent in the test, the increments of the preceding labels suffice.

* At depth one, two quarters have length $1/4$. Use binary depth two for that label.
* At depth two, a single compatible quarter has length $1/8$. Use depth three. Two compatible quarters fill the test.
* At depth three or four, an intersecting quarter fills the test. For a full test of depth at least two, depth two suffices since the [initial interval bound](../rederive339/README.md#compression-and-one-hand-calculation) clips its length at the tested width.

It remains to charge three quarters in a depth-one test. Every large ternary row in `555T` has the full binary width $1/2$. In compressed coordinates the shortened label occupies the interval of length $3/8$. This includes every rank at least two and half the strip of exact binary rank one, the interval from $1/4$ to $1/2$. On this strip the rest of the compressed list is constant at each ternary rank. Thus for **each prefix** the ordinary cost is the mean of the costs computed with the shortened label at depths one and two.

There is one point to check for [the varying discount](../loss0100/README.md#sorting-the-discount). At rank zero of 5 the cost it multiplies uses only the labels coprime to 5. Both 150 and 210 are divisible by 5. Consequently at every prefix this cost is identical on the two halves of the strip. One may use the same physical strip average of the discount in both computations. Subtracting consecutive prefix bounds now gives the mean of **all** the prices in the two runs with the same permutation. Average the two integer upper prices for each label and round upwards. The [direct strip check](split.py) instead inserts the intermediate threshold and evaluates the two half strips in one pass.

The [positive comparisons](fast.txt) contradict the nonpositive bound required of a cover. Inclusion and exclusion on the four quarters give the second inequality.

## Verification

The [verifier](check.py) uses 8,070 regional tests with integer weights from a search by linear programming. The minimum normalized floor is 91043281 in units of $10^{-15}$ at `111-13-123` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates all pairs, checks their lengths in eighths and recomputes the physical factors. The [independent calculation](split.txt) checks all 232 uses of averaging, with 81 distinct requests. Of 41,877 individual integer prices, 41,858 agree exactly with a single rounding after integration. The other 19 were rounded up by one additional unit.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run each command in its own Python process with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -Bu split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
