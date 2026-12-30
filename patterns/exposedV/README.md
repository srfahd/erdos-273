# Residues exposed on removing ten classes in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the regional theorem](../frontier64V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111` in `0100100`, 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The first witness set $A$ is proper.

Remove the ten classes of moduli
```math
42,\ 66,\ 126,\ 198,\ 210,\ 330,\ 336,\ 378,\ 396,\ 462.
```
Let $F$ consist of the residues modulo their least common multiple $L=166320$ attained by at least one uncovered integer in $R_1$.

**There are at least 17 residues in $F$. If 270 is in $R_1$, there are at least 19.** Removing 112 as well raises the respective lower bounds to 18 and 20. In the second case also removing 270 gives at least 21.

These bounds are necessary for the original cover. They do not assert that any of the lower bounds can be attained.

## Moving classes

All ten classes occur in $R_1$ by [the word reduction](../finish1100/README.md), [the placement of 126](../force126T/README.md), [the simultaneous placements](../proper111/README.md) and [the location of 336](../frontier64V/README.md). Every class has a private point. For 42 and 210 we prove more below. For 66 deletion of a redundant class would contradict the word reduction. For 336 use [its private point](../place336V/README.md). For the others this follows from the cited placements.

Write $H$ and $K$ for the halves of 28 and 60 respectively, distinguished modulo 4. Every assignment of the ten labels within $R_1$ covering $F$ gives another cover. Each residue assigned to one of the ten labels is covered in its entirety since each modulus divides $L$. Moving the labels in $R_1$ preserves the frame, word, geometry, orientation, and the prescribed regions of 150 and 210. In particular 42 and 66 stay in their required progression. Nothing changes in $R_0$, so $A$ remains proper. The derived conditions on the new cover must therefore hold even when the digits at odd primes are changed.

The [second witness set](../oneFull/README.md#conditional-theorem) is full. On a [witnessing fibre in each quarter](../liftR1/README.md#private-lifts-in-the-progression-of-42), both 42 and 210 are active, of types 7 and 35 respectively, and each has a private point there. These give at least four distinct residues of $F$ for each label, since 8 divides $L$. The two lists are disjoint, since no residue of a private point can lie in any other of the ten classes. This holds also after reassignment.

Keep 42 and 210 in their original positions and let $G$ be $F$ outside their union. Thus
```math
|F|\ge8+|G|.
```
The eight remaining classes have to cover $G$. Each has a private point there, giving $|G|\ge8$. Equivalently, if seven positions sufficed we could reassign the seven labels other than 336 and omit 336, contradicting [the regional theorem](../frontier64V/README.md).

## Excluding sixteen

Suppose $|F|=16$. The intersections of $F$ with 42 and 210 then consist of four residues each, one in each quarter, and $|G|=8$. We can put the eight other labels on the eight members of $G$ in any order. Consequently every member of $G$ lies in $H$, as we can assign it to 336. Their eight digits modulo 11 are distinct. Otherwise 66 covers two, and six further labels can cover the rest without 336.

Let $D$ be the four residues of $F$ in 42. No member of $D$ can have the same digit modulo 11 as any member of $G$. If it did, assign 66 to this latter member. Since the region already specifies the residue modulo 6, this covers the member of $D$ as well. The class of 42 then loses the only possible private residue in its quarter. This contradicts fullness of the second witness set.

Since [22 is odd](../loss0100/README.md#conditional-theorem), its digit modulo 11 is absent from all of $F$. Hence at most two digits remain for $D$. Assign 66 to one and 462 to the other, using the old digit of 42 modulo 7 at 462. This covers $D$ since $462=6\cdot7\cdot11$. One digit alone requires only 66 and we may place 462 arbitrarily in $R_1$.

Keep 210 as before. Two of the eight members of $G$ agree modulo 7. Put 42 over this pair and assign the six remaining labels to the remaining members of $G$. This covers $F$. The new 42 can have private points only in $G$, which lies entirely in $H$. This is a contradiction.

## When 270 lies with 42

Assume 270 lies in $R_1$. By [the restrictions on 198 and 396](../meet180V/README.md#conditional-theorem), in every reassignment 396 lies in $K$ and 198 has a private point in $K$. Their thirds in $R_1$ are distinct, meaning their residues modulo 9 differ. In contrast 336 lies in $H$.

Suppose $|G|\le10$. Partition $G$ among the eight original labels by choosing a covering label for each residue. Each block is nonempty because of the private points. At most two blocks contain more than one residue. The singleton blocks can be reassigned to their labels in any order.

If 66 has a singleton and either 198 or 396 has a larger block, give that large block to 66 and its old singleton to the label vacated. This is possible since 66 divides both moduli. Now at least two of 198, 396 and 336 have singletons. Indeed if 66 has a large block, there is at most one other large block. If it has a singleton, both 198 and 396 have singletons.

* If 336 and either 198 or 396 have singletons, choose the same singleton in two different assignments, giving it first to 336 and then to the other label. It would have to belong to both halves. For 198 this uses that its private point must project to its assigned singleton, since the other residues are covered by other labels.
* Otherwise both 198 and 396 have singletons. Among at least six singleton residues there are two in the same third. Assign them to 198 and 396. This contradicts their distinct thirds.

Thus $|G|\ge11$, proving $|F|\ge19$.

Finally [the exchange at 112](../lifts336V/README.md) gives a private point in $R_1$ for 112, as does [the placement of 270](../proper270T/README.md) for 270 when in that region. Both moduli divide $L$. Their private residues give distinct additional positions upon deletion.

## Verification

The [finite checks](audit.py) verify the residues, the digit counts for the exclusion of sixteen and all 45 allocations of up to two extra positions among the eight blocks. See [the transcript](audit.txt).

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
