# Private points on a common binary and ternary fibre

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. Assume 210 lies in $R_0$, so that [150 lies in the progression of 30 and 126 in the progression of 42](../jointR0/README.md). Write $A,D$ for the classes at 70 and 210. Write $G$ for their [common digit at 5](../unionGrid/README.md). Their digits at 7 differ. By [the location theorem](../near0100/README.md#consequences-at-210), $A$ has private points in both progressions.

Fix $n=280$ or $420$. By the [comparison for 280](../odd280R/README.md) or [the one for 420](../odd420R/README.md), the class $F$ at $n$ exists, is odd and has a private point. It is disjoint from $A$ since otherwise it is contained in $A$. At 420 it is also disjoint from $D$. At 280 the possible intersection with $D$ needs separate treatment.

Choose $M=2^a3^b$ with $a\ge3$ and $b\ge1$, large enough to contain the binary and ternary parts of every modulus of the finite cover. A fibre is a residue class modulo $M$. A label is active there if its binary and ternary requirements hold throughout the fibre. Call a label eligible here if it is present in the cover, is in the [mixed price list](../rederive339/README.md#3-derivation-of-the-low-prices), and its modulus after removing **all** factors of 2 and 3 is exactly 5, 7 or 35. These labels include 10, 28, 30, 40, 42, 60, 70, 126, 210, 280 and 420.

**There is one fibre with $F$ active, in $R_0$ or $R_1$, on which $F$ and every other active eligible label except possibly 70 and 210 have private points.** In this same fibre the additional requirements are as follows.

| Fibre | Further labels required to have private points |
|---|---|
| In $R_1$ | 70 |
| In $R_0$, with $F$ on digit $G$ at 5 | Both 70 and 210 |
| In $R_0$, with $F$ off digit $G$ at 5 | At least one of 70 and 210 |

All these private points are distinct integers congruent modulo $M$. The conclusion applies separately to either choice of $n$. At 280 the fibre lies in the quarter modulo 8 of $F$. If 280 and 210 agree modulo 70, their traces coincide on every active fibre in $R_0$, so the witness must be in $R_1$. At 420 the witness lies in its own progression and half modulo 4.

**An obstruction at 5.** In the witnessing fibre all active eligible labels of type 5 must have pairwise distinct digits by privacy. They must avoid the digit of $F$ and the digit $G$ since $F$ and at least one of $A,D$ have private points there. If these digits differ, at most three such labels can be active. In particular 10, 30, 40 and 60 cannot all be active. Thus if 280 differs from $G$ at 5, agrees with 40 modulo 8 and agrees with 60 modulo 4, its simultaneous witness must be in $R_1$.

## Retaining the local comparisons

We use [the variation of digits within fibres](../half420R/README.md#why-the-low-digits-may-vary) for the comparison against a missing $n$. In a large region keep the binary and ternary supports of every label other than $n$. At each fixed pair of binary and ternary coordinates we may change the individual digits of eligible labels at 5 and 7, keeping each type unchanged. In $R_0$ the two marked labels 70 and 210 must still use one digit at 5 and two distinct digits at 7. Region $R_1$ has only one marked label, 70.

Indeed the [low argument](../rederive339/README.md#3-derivation-of-the-low-prices) conditions on the binary and ternary coordinates before choosing the measures on the other axes. The compulsory individual lengths count each label with multiplicity. They are unchanged even if a substituted singleton coincides with another. The marked targets still allow the same [enlarged event bounds and mixed credit](../six/events.md) and [grouping](../group420/README.md#grouping-the-targets) whenever used. The low upper functions on sublists depend on supports and types with the indicated marked pair. Compression and telescoping therefore have the same prices. Every label retains its original projected address for the [weighted comparisons](../quarter70/README.md#weighted-comparisons), including labels whose digits at other primes now vary. The original high labels and their budgets are unchanged. The small regions use their original coverage since $F$ is odd, with a nominal small address for the missing $n$. These local lists need only give coverage to contradict the positive comparisons. They are not asserted to form a new system of residue classes.

## Proof by omission on each fibre

Suppose no fibre satisfies the assertion. Keep all original labels except $F$ where $F$ is inactive. In each fibre inside $R_0$ or $R_1$ with $F$ active, proceed as follows.

* If $F$ has no private point there, omit it. In particular this works on the possible overlap of 280 with 210 in $R_0$.
* Otherwise, if another active eligible label $L$ outside $A,D,F$ has no private point there, remove its old local condition. Replace it by the projection of $F$ to its type, namely the digit of $F$ at 5, its digit at 7 or both. This covers all of $F$ in that fibre. Every point lost from $L$ outside $F$ already had other coverage, and any points covered only by $F$ and $L$ are covered by the replacement.
* In the remaining situation $F$ has a private point and the corresponding row of the table fails. In $R_1$ replace the condition of $A$ by that of $F$. In $R_0$ with $F$ on digit $G$, replace a marked label having no private point by $F$. Its digit at 7 differs from that of the other marked label, since otherwise $F$ could not have a private point here.
* In $R_0$ with $F$ off $G$, failure of the table means **neither** marked label has a private point here. Their traces are disjoint, so their removal loses no coverage outside $F$. Use the condition of $F$ for one marked label and its digit at 5 together with any different digit at 7 for the other.

In all cases omit the separate label at $n$. The comparison just justified gives a contradiction since coverage survives on every relevant fibre. This proves the theorem.

## Concentration and exchange at 280

Suppose **all private points of 70 lie in one quarter modulo 8**. Denote the intersection of that quarter with $A$ by $E$, a single class modulo 280. Put $F$ equal to the old class at 280. Then

* **280 uses digit $G$ at 5 and the very same quarter as $E$.** In particular if the digit at 5 of 280 differs from $G$, the private points of 70 occupy at least two quarters.
* The digits of 70, 210 and 280 at 7 are pairwise distinct. Both 70 and 280 have private points in each of $R_0,R_1$.

To prove this, project $F$ to a class $B$ at 70 and put 280 on $E$. This is [the exchange for multiples of 70](../both70/README.md#exchange-for-multiples-of-70). Since $F$ is disjoint from $A$, every point of $A$ outside $E$ has coverage by unchanged classes. Also $B$ contains $F$. Thus the exchange gives a genuine cover, preserving the frame, word, geometry and the classes at 126, 150 and 210. The private points of the new 70 are precisely the old private points of 280. Indeed $B$ is disjoint from $A$, and every point of $B$ outside $F$ had coverage by unchanged classes.

Apply the [digit theorem](../unionGrid/README.md) to the new cover. The projection $B$ uses $G$ and differs from $D$ at 7. It also differs from $A$ at 7 because the two projections are disjoint and agree at 5. The private points in both progressions transfer from $B$ to the old $F$. Now apply the fibre theorem above to the **original** cover at 280. Since $F$ uses $G$, in either progression the witness contains private points of $A$ and $F$ together. Its quarter must therefore be the one defining $E$.

## Finite control

The [check](audit.py) tests the local replacements on the 35 pairs of digits at 5 and 7. It treats overlaps explicitly and checks the projection of each low type. It also verifies the exchange at 280 on the common modulus 840, using the least coverage required from unchanged classes. The [transcript](audit.txt) records the cases tested. The arbitrary-depth assertion follows from the fibre argument.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
