# Private points when 70 and 210 share a digit

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. The third odd progression is covered by 6. Assume

```math
a_{70}\equiv a_{210}\equiv G\pmod5.
```

This is [necessary in geometry `333T`](README.md). The arguments below work in any geometry under the displayed condition. The [private points in region 1](../close210/README.md) imply that 70 and 210 have distinct residues modulo 7 and that $G$ is different from the digit of 10.

## An exchange with 30

**The private points of 30 occupy at least two residues modulo 7.** Remove 30, 70 and 210. The uncovered points in $R_0$ must occupy at least three residues modulo 70. Otherwise put 30 on the digit $G$ in $R_1$, covering all gaps there. Use 70 on one of the gap residues in $R_0$ and 210 on the intersection of the other with $R_0$, omitting unused classes. Such an intersection is a single class modulo 210. This gives a cover with 30 and 42 in the same progression, [forcing 88 odd](../trim88/README.md#conditional-theorem). The replacement preserves the fixed frame and the old placement or absence of 88.

Of the three or more gap residues in $R_0$, at most one is that of 70. The others consist of points private to 30 among the gaps. They have the same residues modulo 2 and 5, so they differ modulo 7.

**If 420 is absent, any three gap residues accounting for all those gaps must each occur in both possible halves modulo 4.** Otherwise use 70 and 210 for the two other residues, and 420 for the remaining one in its sole half. Indeed 421 is prime and prescribing the half in a class modulo 210 gives a class modulo 420. The same replacement of 30 again gives a contradiction.

## When 30 also has digit G

**In this case the private points of 10 occupy at least three residues modulo 7 in $R_0$ and at least two in $R_1$.** Move 10 to the odd class with digit $G$. This covers all old classes at 30, 70 and 210. None of those met the old class of 10. Consequently the only remaining gaps are private points of the old 10.

If at most two residues modulo 7 occur in $R_0$, put 30 on the former 10 in $R_1$ and use 70 and 210 for the two residues in $R_0$ as above. If at most one occurs in $R_1$, instead put 30 on the former 10 in $R_0$ and use 70 for that one residue in $R_1$. This last cover omits 210, [which is impossible](../close210/README.md). The new class at 10 is odd as required.

## A restriction using 420

**If 420 is absent or outside $R_1$, then the private points of 210 occupy both halves modulo 4.** Otherwise replace 420 by the single lift of 210 containing all its private points. Put 210 over the former 420, or omit 210 if 420 was absent. The old 420 was disjoint from 210, so all nonprivate points of the old 210 remain covered. This contradicts the necessity of 210 in $R_1$.

Under the same assumption on 420, $a_{210}$ differs from $a_{28}$ modulo 7, since agreement would put one of the two halves inside 28. If 70 has no private point in $R_0$, then $a_{70}$ also differs from $a_{28}$ modulo 7. Indeed interchange the two classes within $R_1$ by extending the old 210 to a class modulo 70 and restricting the old 70 to $R_1$ as a class modulo 210. No point of $R_0$ is lost, and the same argument applies to the new 210. In particular this applies when 30 has digit $G$.

The [finite check](exchange.py) verifies the replacements on residue sets modulo 420. It does not assume that arbitrary sets of gaps can occur in an actual cover.

~~~sh
python3 -B exchange.py
~~~
