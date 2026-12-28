# Exchanges of 30 and 60 with the classes over the shared digit

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and suppose 88 is absent or even. Use the original coordinates and write $R_0,R_1$ for the progressions of 30 and 42 modulo 6. The third odd progression is covered by 6. A half means a choice of residue modulo 4 on the odd parity. Write $G$ for the [common digit of 70 and 210 modulo 5](../more210/README.md), different from that of 30. The results here apply to all 35 geometries.

## The private points of 60

**If 420 lies outside $R_0$, the private points of 60 occupy at least two residues modulo 7.** More generally, suppose all private points of 60 occur at a single digit modulo 7. Put 60 over the old 420 and put 420 on the intersection of the old 60 with this digit. The latter is a class modulo 420 since $\operatorname{lcm}(60,7)=420$. The old 420 was disjoint from the old 60, since containment would contradict its [private point](README.md). Every nonprivate point of the old 60 thus remains covered by an unchanged label.

This gives a cover preserving the frame and 88. Its new 60 must belong to $R_0$ by the [placement result](../quarters1103/README.md#conditional-theorem). Hence the old 420 was in $R_0$. Moreover, the private points of the new 60 are exactly the private points of the old 420. Indeed, the new 60 and the old 60 are disjoint, so points of the new 60 outside the old 420 were already covered by unchanged labels. Thus if 420 has digit $G$ it has to be in the half opposite 28, by the [private point of 70](README.md) in the new cover.

## The private points of 30

The [earlier exchange](../digit210/exchange.md#an-exchange-with-30) gives at least two residues modulo 7 among the private points of 30. **If 60 has digit $G$, the private points of 30 also meet both halves.** Otherwise extend 60 to a class at 30 and put 60 on the sole occupied half of the old 30. This covers all points since the old classes are disjoint by necessity of 60 and $30\mid60$. The new 30 in $R_0$ would have digit $G$, contradicting the private point of 70 there.

Now suppose **420 lies in $R_1$ with digit $G$**. Then at least one of the following holds.

* The private points of 30 occupy at least three residues modulo 7.
* They occupy exactly two such residues. Each occurs in both halves. The private points of 70 in $R_0$ also meet both halves.

Remove 30, 70, 210 and 420. In $R_1$ the gaps are all over $G$. In $R_0$ the gaps are exactly the private points of 30 and 70, since these two classes are disjoint and the other two were in $R_1$.

Put 30 over $G$ in $R_1$. Each residue modulo 70 among the gaps in $R_0$ specifies a single class modulo 210 by the Chinese remainder theorem. One such residue can be covered by 70, a second by 210, and a third by 420 provided that the third is confined to one half. Indeed $\operatorname{lcm}(210,4)=420$. Consequently there must be at least three gap residues modulo 70 in $R_0$, and if there are exactly three then **each** must occur in both halves. Otherwise these replacements make a cover with 30 and 42 in the same progression modulo 6, [forcing 88 odd](../trim88/README.md#conditional-theorem). The replacement argument needs only the unchanged frame and the old status of 88.

The private points of 70 in $R_0$ give exactly one of the gap residues modulo 70. The others correspond bijectively to the digits modulo 7 among the private points of 30. This proves the alternatives. In the second alternative neither of the two digits agrees with 28 modulo 7, since 28 would then cover a whole half. Also 60 cannot have digit $G$, since it would cover a whole half of 70 in $R_0$.

## A count after deleting five classes

Still suppose 420 lies in $R_1$ with digit $G$. **Deleting 30, 60, 70, 210 and 420 exposes gaps in at least nine residues modulo 420. If 60 also has digit $G$, there are at least nine even modulo 210.**

In $R_0$ use the private points of 30 in at least three residues modulo 420, those of 60 at two or more digits modulo 7, and those of 70 in at least one residue. These contributions are distinct. Indeed every such residue class modulo 420 is contained in the corresponding label. In $R_1$ use the private points of 70, 210 and 420. The three digits modulo 7 are distinct because 70 and 210 differ there and 420 is contained in neither of them.

If 60 has digit $G$, only the first alternative for 30 is possible. Its three residues modulo 7 give three distinct residues modulo 210 in $R_0$. Neither 60 nor 70 has the digit of 30 modulo 5. The private points of 60 differ from 70 modulo 7 since otherwise they would lie in 70. This gives six distinct residues modulo 210 in $R_0$ and the three in $R_1$ as before.
