# The private lifts of 180 and 270

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../finish1100/README.md#conditional-theorem), the word `0100100`, geometry `555T` and orientation `111`. Write $R_0,R_1$ for the progressions modulo 6 of 30 and 42 respectively. Assume 150 lies in $R_0$, 210 lies in $R_1$ and the [first witness set](../liftR1/README.md#two-tests-on-the-same-grid) $A$ is proper.

Within $R_0$ let $H$ denote the half of 28 and $K$ the half of 60, distinguished modulo 4. We know [the placement of 180](../cross180V/README.md#conditional-theorem) forces it into $H$, and [the placement of 270](../proper270T/README.md#conditional-theorem) puts it in $R_0$ or $R_1$. A lift means one residue modulo 540. The class of 180 has three lifts, that of 270 has two.

**Suppose 270 is in $R_0$.** Let $D$ consist of the lifts in $H$ containing at least one integer uncovered on deleting **both** 180 and 270. Put $s=1$ if 540 is absent, $s=0$ otherwise. We have
```math
|D|\ge 2+s
```
whenever the missing quarter is in $K$ (the domain `012`) **or** 270 has no private point in $K$. Here are two consequences under either condition.

* If the residues of 180 and 270 differ modulo 90, then the number of lifts with private points of 180 plus the indicator that 270 has a private point in $H$ is at least $2+s$.
* If the residues agree modulo 90 and 540 is absent, the intersection contains a point covered by exactly these two labels, and **each** of the two remaining lifts of 180 has a private point of 180.

**Suppose 270 is in $R_1$** and its private points lie in a single half modulo 4. In `012` the private points of 180 occupy at least $2+s$ lifts. In particular with 540 absent the only way 180 can have fewer than three private lifts is for 270 to have private points in both halves.

For either placement of 270 there is a corresponding inequality in `013` below. In `012`, if 180 has only one private lift, **540 occurs in $H$**. Its reduction modulo 180 either equals the class of 180 or 540 has a private point.

## The missing quarter

The [seven domains](../proper111/README.md#proof-and-dependencies) leave one missing quarter, 3 in `012` and 2 in `013`. Recall that $H$ comprises quarters 0 and 2. A ninth within $R_0$ means one of the nine residue classes modulo 27 there.

Choose common binary and ternary fibres fine enough for the exchanges. Recall the [first test](../liftR1/README.md#two-tests-on-the-same-grid). A fibre fails to witness if one can choose at most $r$ rows, $t$ columns and $l-1$ lifts modulo 25 leaving at most $k$ cells on the projected grid. Increasing $r$ preserves this failure. All three labels 180, 270 and 540 have type 5 in that test. Changing just these labels affects only the count $r$ of active rows. In particular the set $V$ tested on a fibre is unchanged. This test makes sense on the intermediate list even when the integers are temporarily uncovered.

Delete 180 and 270, and define $D$ as above for either placement of 270. In a ninth $y$ of $R_0$, let $d_y$ count the members of $D$ there. In `012` put $e_y=0$. In `013` let $e_y$ be the least number of extra rows needed in the count $r$ to keep **every** fibre of quarter 2 in that ninth from witnessing. This number is at most the number of deleted labels active on that part, since restoring their row count suffices. The obstruction in both domains is
```math
\sum_y \max(d_y,e_y)\ge 2+s .
```
It applies when 270 lies in $R_0$, and also when 270 lies in $R_1$ with its private points in a single half.

## The exchange

Suppose the sum is at most $1+s$. Use the following new placement of 180.

* If 270 was in $R_0$, take the half $K$ and retain the old 270 modulo 90. This covers all of its old trace in $K$.
* If 270 was in $R_1$, take the half containing its private points and again retain the old 270 modulo 90. This covers every point exposed there, since the old 180 lay in $R_0$.

Indeed fixing the half and the class modulo 90 determines one class modulo 180 here. It remains to cover only the exposed points in $H$. There is one available label at 270, and also 540 when $s=1$. In each ninth use $d_y$ labels to cover the exposed lifts, one per lift. Reduce the lift to the assigned modulus. On $H$ this covers exactly the lift since $\operatorname{lcm}(4,270)=540$. Use up to $\max(d_y,e_y)$ labels in total on the ninth, choosing any other lifts there if necessary. Unused labels can be placed arbitrarily in $H$ by reducing an address there. For 270 this placement includes the corresponding trace in $K$ as well.

Every integer is covered. In `013` the missing quarter still has no witness by construction. In `012` the old 180 was absent from quarter 3. If 270 had a row there, the new 180 supplies one on at least its former support. Thus this quarter still has no witness either. The frame, geometry, orientation, 150 and 210 are unchanged, so the [placement of 180](../cross180V/README.md#conditional-theorem) applies to the new cover and requires it to lie in $H$. This contradicts either new placement.

If 270 is in $R_0$ without a private point in $K$, the two deletions expose no point in $K$. With $|D|\le 1+s$, use 270 and, if available, 540 to cover $D$ directly. Omit 180 entirely, contradicting [its unconditional necessity within this frame](../all180V/README.md#conditional-theorem). This argument needs no control on the new witness set.

Finally $\gcd(180,270)=90$. Disagreement makes the two old classes disjoint. Agreement makes their intersection one lift and the whole trace of 270 in $H$. The two consequences follow by counting the members of $D$.

## A single private lift

In either domain let $P$ be the set of lifts containing private points of 180. It is nonempty. For this paragraph delete **only** 180 when defining the missing-quarter deficits, denoted now by $`e'_y`$. Suppose $P$ consists of one lift and every ninth with $`e'_y>0`$ contains that lift. This second hypothesis holds automatically in `012`.

Then 540 occurs by [the three-lift exchange](../all180V/README.md#three-lifts). Place 540 on the unique private lift and 180 over the former 540, by reduction modulo 180. The latter class covers everything the old 540 covered, including intersections. It also supplies a type 5 row wherever 540 formerly did. The new 540 supplies the missing row on the only ninth that can need it. Thus the missing quarter still has no witness, and the placement theorem forces the old 540 to lie in $H$.

There must be a point of the old 540 uncovered on deleting both 180 and 540. Otherwise one could omit 180 and use 540 on its unique private lift alone. If the old 540 is disjoint from 180 this gives a private point of 540. If contained, it gives a point covered by exactly these two labels.

## Verification

The [finite check](audit.py) works in the original coordinates modulo 540. It tests both assignments of $R_0$ and both halves, the transports of old lifts, and all abstract combinations of exposed lifts and missing row counts requiring at most two available labels. It also checks the transfer from 540 to 180 for every old address. The proof of the witness implication above uses the definition of the first test independently of this enumeration. See [the transcript](audit.txt).

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
