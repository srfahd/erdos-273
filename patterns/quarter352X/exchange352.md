# Exchanges among the multiples of 11

Assume [the hypotheses of the quarter theorem](README.md#conditional-theorem). Work in the original coordinates. Let $R_1$ be the progression of 42 modulo 6, $B$ the third of 198 in $R_1$ (specified by $a_{198}\bmod 9$), and $Q$ the quarter $a_{88}\bmod 8$. Write $d_m=a_m\bmod 11$.

**Removing all admissible classes that are multiples of 11 and divisors of 15840 leaves exposed points in at least 17 residues modulo 15840.** Here a residue counts as soon as one integer in it is exposed.

## What is preserved under exchanges

The two results forcing [22 odd](../loss0100/README.md#conditional-theorem) and [66 odd](../force66/README.md#conditional-theorem) with private points hold for the twelve-pair frame under the external estimates, independently of the word. We use only these results in contradictions where an exchange changes the word.

For every other exchange below, 22 and 88 stay odd and 66 stays in $R_1$. None of the other entries of the word or the hypotheses on geometry, orientation, 150, 210 and 270 changes. Thus the results under the quarter theorem's hypotheses apply afresh. In particular

```math
C=\{22,66,88,198,330,352,396,660\}
```

are compulsory and have private points. For 198, 396 and 660 use [the support table](../supportX60V/README.md). For 330 use [the location theorem](../exterior60V/README.md) with [the common digit at five](../markLeftFV/README.md). The [quarter theorem](README.md) gives privacy at 352. If 88 were redundant we could move it to any other odd quarter without changing 352, contradicting that theorem.

The [two pairs theorem](../thirdX/README.md) and the quarter theorem put 198 and 396 together in $B$, and 88 and 352 together in $Q$. Also 330 is in $R_1$. The digits within each of the following lists are pairwise distinct.

```math
(d_{22},d_{66},d_{198},d_{396}),\qquad (d_{22},d_{88},d_{352}).
```

Indeed within each list the moduli form a divisibility chain and the prescribed locations agree at every coordinate except possibly 11 on each smaller modulus. Coincident digits would make a larger class redundant.

## Exchanges of private points

For two disjoint classes, replacing them by classes covering all their private points preserves coverage. Every other point of their union already belongs to some unchanged class. The following consequences concern private points of the full cover.

* If the private points of 22 occupy just one quarter modulo 8, this quarter is $Q$. Put 22 over the old 88 and 88 over those private points. The unchanged 352 forces the new quarter.
* If all private points of 22 lie in $R_1$, then $d_{66}$ differs from both $d_{88}$ and $d_{352}$. Put 22 over 66 and 66 over those private points. The second list of distinct digits now starts with the old $d_{66}$.
* If the private points of 66 occupy just one third in $R_1$, this third is $B$. Put 66 over 198 and 198 over those private points. The unchanged 396 forces the third.
* Suppose every private point of 88 lies in $R_1$. Then $d_{88}\ne d_{66}$, since otherwise 66 covers them. Thus these classes are disjoint. If the private points of 66 occupy just one quarter modulo 8, interchange the two labels over their private points. Again the unchanged 352 forces that quarter to be $Q$.

## Counting exposed residues

Let $M=15840=2^5\cdot3^2\cdot5\cdot11$. The admissible multiples of 11 dividing $M$ are

```math
J=\{22,66,88,198,330,352,396,660,880,990,1320,3168,5280\}.
```

Trial division verifies this list.

~~~python
from math import isqrt
M = 15840
print([m for m in range(22, M + 1, 22) if M % m == 0
       and all((m + 1) % p for p in range(2, isqrt(m + 1) + 1))])
~~~

Remove all classes of $J$ and let $E$ be the exposed residues modulo $M$. The set $E$ depends only on the classes outside $J$. A class of $J$ meeting any such residue covers that entire residue, by divisibility. Thus restoring coverage on $E$ suffices for a full cover.

Consider any restoration preserving the stated hypotheses. Discard redundant members of $J\setminus C$ one at a time until every remaining class in $J$ has a private point. Let $k$ count the missing members of $J$, including any originally absent. Each class in $C$ has private points in at least $k+1$ residues modulo $M$. Otherwise project the missing labels one per private residue of this class, making it redundant. Only optional labels are inserted, so the hypotheses persist. Private residues of different members of $J$ are distinct since each modulus divides $M$. Hence

```math
|E|\ge 8(k+1)+(5-k)=13+7k.
```

Suppose now that $|E|\le16$. Thus **every restoration preserving the hypotheses must use all thirteen labels**, each with a private point.

Assign every residue of $E$ to one label of $J$ covering it. This partitions $E$ into thirteen nonempty blocks. A private residue of a label must be assigned to that label. In particular each singleton block contains a private point and no other label of $J$ can cover it. There are at least ten singleton blocks. Whenever we reassign a label to a single residue, use the projection of that residue to the new modulus.

### The block of 22 cannot be a singleton

If it were, 22 could cover the entire block of any even class by divisibility, with the displaced label covering the old singleton of 22. This contradicts the word-independent oddness of 22. Thus every class of $J$ would be odd. Two of them would have the same digit at 11, and neither can be 22 by privacy. Put 22 over both blocks. Use one of the two released labels on the old singleton of 22, omitting the other. If 66 is released, omit it, contradicting its word-independent necessity. Otherwise retain 88 if released. This preserves the hypotheses while omitting one label, again impossible.

### At most ten singleton blocks

At most three blocks have size greater than one, including that of 22. At least one of 198, 330 and 396 therefore has a singleton in $R_1$. Interchanging this singleton label with any other singleton preserves the hypotheses, since even a displaced 66 or 88 can use the old residue in $R_1$. The chosen label must still be in $R_1$. Consequently all singleton residues lie in $R_1$, and their labels can be permuted freely over them.

Their digits at 11 are pairwise distinct. To see this, if 66 is a singleton, it can cover any two singleton residues sharing a digit. Otherwise 22 and 66 both have larger blocks, so at least one of the pairs $(88,352)$ and $(198,396)$ consists of two singletons. Permuting these two labels onto any two singleton residues forces all singleton residues to agree modulo 8 or modulo 9, respectively. Thus 88 or 198 respectively can cover any two singletons sharing a digit. In each case use the indicated label on the two residues and project the other singleton labels one per remaining residue, omitting a compulsory singleton among 198, 330 and 396. If 198 was used to merge the two, omit 396. This contradiction proves distinctness.

The digit of 22 is excluded since 22 would cover any singleton with that digit. Thus there are exactly ten singletons using all other digits. The three remaining blocks have size two. This holds for **every** assignment in every restoration preserving the hypotheses.

### Reassigning the block of 22

The label 66 must be a singleton. Otherwise it would cover a singleton with digit $d_{66}$ in $R_1$. An even doubleton divisible in modulus by 66 is impossible. Move 66 over that block and its label over the former singleton of 66, contradicting the word-independent oddness of 66.

Among the two doubletons besides 22, at least one has odd label residue. Indeed the only moduli in $J$ prime to 3 are 22, 88, 352 and 880, and only 880 can have even residue. Call an odd doubleton besides 22 the block of $m$. Its digit differs from $d_{22}$ by privacy. There is therefore a singleton with digit $d_m$. Permute the singleton labels if necessary so that its label $s$ differs from 66.

Now put 22 over the two residues of $m$ and the singleton of $s$. Project $m$ and $s$ onto the two former residues of 22, one each. These are odd, so even if one of the moved labels is 88 its parity is preserved. The class of 66 stays in $R_1$. This gives a valid restoration with eleven singleton blocks, contrary to the preceding bound. Therefore $|E|\ge17$.
