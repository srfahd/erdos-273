# Exchanging 180, 270 and 540

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. A lift of a class at 180 or 270 is a subclass modulo 540. The half of 28 consists of the integers agreeing with 28 modulo 4.

**If 180 lies in $R_1$, then either its private points meet at least two lifts or 270 has private points in both halves.**

More generally, suppose that **each** of 180 and 270 has all its private points in a single lift. Let $a,b$ be the residues of those lifts respectively and $c$ the residue at 540. Then $c$ belongs to $R_0$ in the half of 28 and has the digit of 40 or 100 modulo 5. There are two possibilities.

* If the classes of 180 and 270 are disjoint, **all three** of $a,b,c$ satisfy the same restrictions as $c$. In particular the private lift of 270 lies in the half of 28. The three residues are distinct modulo 90. Assigning them to 180, 270 and 540 in any order, reducing each residue modulo its assigned modulus, gives another cover.
* If the classes intersect, the private lift of 270 lies in the opposite half. Some point in the intersection is covered by exactly these two classes.

## Proof

Write $A,B,C$ for the original classes at 180, 270 and 540 and $L_s$ for the class of $s$ modulo 540. All three have private points by [the regional theorem](../loc1110Y/README.md) and [the parity comparisons](../parityY/README.md). Hence $C$ is disjoint from both $A$ and $B$, since 540 is a multiple of both moduli. Reassigning these three residues preserves the frame, the pair at 36 and 72, the condition on 88 and the placements at 28, 40 and 100. Consequently every cover obtained this way satisfies the following restrictions.

* [The class at 270 is in region 0](../loc1110Y/README.md) and its [digit is that of 40 or 100](../G270Y/README.md).
* [The class at 180 has odd residue](../parityY/README.md) and avoids the progression of 6 by its private point. It is [in the half of 28 in region 0](../G180Y/README.md) or [in the opposite half in region 1](README.md).

First exchange $C$ with either class whose private points lie in a single lift. Put 540 on that lift and the other modulus on the projection of $c$. All points formerly covered by $C$ are still covered. Outside the chosen lift every point of the old class remains covered because any second class there was different from $C$. Under the two single-lift hypotheses each exchange is possible separately. Thus $c$ satisfies the restrictions at both 180 and 270, proving the claim about $c$.

Now delete $A,B,C$ simultaneously. Every uncovered point belongs to

$$
L_a\cup L_b\cup L_c\cup(A\cap B).
$$

Indeed, a point outside $C$ formerly covered by exactly one of $A$ and $B$ can be uncovered only if private to that class. If no point of $A\cap B$ is uncovered, all six assignments cover because each assigned class contains its corresponding lift. Each residue can then play both roles 180 and 270 and satisfies both restrictions. No two can agree modulo 90. Otherwise, as they belong to the same half, they would agree modulo $\operatorname{lcm}(90,4)=180$. Assigning them to 180 and 540 would leave 540 without a private point.

This proves the disjoint case and implies the first assertion since $B$ lies in $R_0$ and its two lifts are its two halves. If $A$ and $B$ meet, $A$ lies in $R_0$ and thus in the half of 28. The intersection is exactly one lift of $B$ since $\operatorname{lcm}(180,270)=540$. Its other lift must contain the private points of $B$, so $b$ belongs to the opposite half. This excludes the six assignments just obtained if the intersection stayed covered. Hence some point of the intersection is uncovered by deleting $A,B,C$. As $C$ was disjoint from it, only $A$ and $B$ covered that point.
