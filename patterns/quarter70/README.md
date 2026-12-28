# A necessary odd class at 70 and two gaps modulo 210

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [preceding reduction](../routes389/README.md) and [combined high estimates](../high389/README.md), including the external estimates of Sergio Pérez specified there. Consider a finite cover of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Write $a_m$ for the residue at $m$. In case 389 take

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2 .
```

Assume one of the following twelve pairs.

| Residue at 36 | Residues at 72 |
|---:|---|
| 10 | 6, 22, 30, 70 |
| 22 | 6, 30, 46, 70 |
| 34 | 6, 22, 30, 46 |

Then **70 must occur with an odd residue and a private point**. In particular its class is disjoint from the class at 10. After removing **both** 70 and 210, the uncovered odd integers occupy **two or three distinct residues modulo 210**. Here an absent class is empty. A private point belongs to its class alone in the original cover.

## The last case for an even or missing 70

Suppose 70 is absent or has an even residue. The [whole and half comparisons](../routes389/README.md#consequences-at-70) leave just `0100130`. Translate by one and relabel as in that proof. For $z=3(x\bmod2)+(x\bmod3)$ the grid has counts $(24,24,0,4,0,6)$ modulo 144. The restrictions on the transformed residues are

| Destination | Moduli |
|---|---|
| Even parity | 10, 22, 28, 40, 88 |
| Region 0 | 30, 60 |
| Region 1 | 42, 66 |
| Odd parity, including a nominal assignment | 70 |

On the entire transformed even parity, interchange the second binary digit if needed to place 28 at 0 modulo 4. Interchange the third binary digit if needed to place 40 at $2s$ modulo 8, $s=0,1$. These permutations preserve the two full regions and the congruence partitions for every even modulus. Let 60 be at $2h$ modulo 4. For each $(s,h)$ use the following cases for 88. The first letter of a filename identifies the search run. Its next two digits are $s,h$.

| $s$ | $h$ | Final symbols and transformed residues of 88 modulo 8 |
|---:|---:|---|
| 0 | 0 or 1 | `0` for 0 or 4, `1` for 2 or 6 |
| 1 | 0 or 1 | `0` for 0 or 4, `s` for 2, `e` for 6 |

The [audit](audit.py) starts with the original residues. Either orientation gives two choices at 28 modulo 4, four at 40 modulo 8, two at 60 modulo 12 and four at 88 modulo 8. Each of the 128 assignments reaches exactly one of the ten cases. No restriction is imposed at 96, 100, 108, 112, 162, 192, 256, 486 or 768.

## Weighted comparisons

Use the [quarter comparisons](../quarter389/README.md#tests-and-low-prices) with three changes. Use this 144-grid, split **both** halves in each large region and use the combined high comparison. The following details specify how to apply the argument.

* A `p` record has fields $(z,l,u)$, three caps in thousandths and an order of the 517 mixed labels. Use singleton 5 and target 7. The test requires $\lfloor x/2\rfloor\equiv u\pmod{2^{l-1}}$. Use $l=1,2,3$ on regions 0 and 1 and $l=1$ on 3 and 5. The 33 pure labels include 108. For each of the 550 listed labels add the prices of **all** compatible tests before maximizing over the allowed residues modulo $\gcd(m,24)$. In particular 70 pays on both small regions. For each unlisted group use the same uniform completion to a full binary address as in the quarter comparison.
* For the [increments on the binary tree](../quarter389/README.md#high-charges-on-a-binary-tree), use groups 0 and 1 at depth 2 and groups 0, 1, 2 and 3 at depths 3 and 4. A quarter uses its parent group at depth 2 and its own group thereafter. A half uses both descendant groups at higher depths. The small regions use whole charges only.
* Use the single increasing supermodular functional $F$ of [the combined estimates](../high389/README.md#whole-and-half-charges) in place of the ordinary sum of convex stage losses. At fixed ranks let $P$ be the set of preceding active labels in a fixed group order and $L$ the current disjoint block. Use the increment
  $F(P\cup L)-F(P)$.
  It is nonnegative. It increases weakly as either set grows while the two remain disjoint. Thus retaining only compatible blocks and then enlarging their preceding sets bounds the restricted cost from above. At fixed depth the same order and coupling show monotonicity in the other ranks. Summing all blocks of a depth gives the difference between successive binary ranks. Take the conditional mean in the final binary tail as before. At ternary rank zero the groups are common across the large regions. This proves precisely the increment rules used by the `D` and signed `eq` records. The `H` records and final pooling use the same $F$ and the same error allocation throughout.
* Eliminate the increments by the maximum coefficient rule of the quarter comparison. Use the [combined table](../high389/prices.py) and pay the remaining common error once at the largest final cell coefficient. No discounts for fixed assignments are taken.

The [audit output](audit.txt) gives 1,189 tests, 1,162 `H` records, 2,420 `D` records and 1,104 `eq` records. The [first replay](replay.txt) and [independent calculation](confirm.txt) give a least normalized margin of at least $737934996/10^{15}$, where the margin is weighted demand less all upper costs divided by total test weight. Each of the ten comparisons contradicts coverage. This eliminates `0100130`, leaving 62 of the 1,536 normalized words at this step.

Thus 70 is present and odd. If it had no private point, removing it would give a cover with 70 absent. Since 10 divides 70, any intersection with 10 would leave the class at 70 without a private point.

## A replacement argument at 210

Remove 70 and 210 together. Since 6 is at 1 modulo 6, only two of the three odd lifts of the class at 70 modulo 210 can contain uncovered integers. The old class at 210 adds at most one more odd residue.

If there were at most one uncovered odd residue, place a new class at 210 there if needed. If the old 210 was even, cover it by its containing class at 70, which is even. Otherwise omit 70. This is a cover of the same type since 211 is prime and the frame has not changed. It contradicts the preceding conclusion.

**Consequences for intersections.** If the class at 70 meets 30 or 42, then 210 must occur with an odd residue and a private point. The two uncovered odd residues just proved necessary are then distinct even modulo 70. Indeed the intersection consumes a full lift modulo 210 since both least common multiples are 210. This lift is outside the class at 6 by the [region restriction on 30 and 42](../routes389/README.md). Hence just one possible lift remains from 70. The other residue must come from 210 and lie outside 70. Each contains a private point of the respective class. If both intersections occur, the two consumed lifts must coincide, so $a_{30}\equiv a_{42}\pmod6$.

**One more forced modulus.** Still assuming that 70 meets 30 or 42, there are two sufficient conditions for 420 to occur with an odd residue and a private point.

* The class at 70 also meets 28. Agreement modulo 14 implies that 28 covers one of the two halves of the remaining lift modulo 420 because $\gcd(210,28)=14$.
* The class at 70 also meets 60, and 60 is in the region of the remaining lift. This means that it differs modulo 6 from the class consuming the first lift. The remaining lift and 60 now agree modulo 6 and modulo 10, hence modulo $\gcd(210,60)=30$. Again one half is covered. In particular, if 70 meets both 30 and 60, the condition on regions is automatic. Agreement of 30 and 60 modulo 6 would imply agreement modulo 30 and contradict the private point at 60.

In either case $\operatorname{lcm}(210,28)=\operatorname{lcm}(210,60)=420$. If both conditions hold, the two halves covered must be the same since 70 has a private point. In particular $a_{28}\equiv a_{60}\pmod4$.

Remove 70 and 420. One new class at 420 can cover the remaining half since 421 is prime. An old even 420 could be covered by an even 70, and an absent 420 needs no replacement. Both cases are impossible. If 420 were redundant, first remove it alone. All intersections used in the argument persist, contradicting the impossibility of an absent 420.

## Replay

Set `NOTE25` and `UPDATE` following [the setup](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B audit.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 5
~~~

The accelerator in the first replay is optional. The last argument of the second calculation is the worker count. With [the search dependencies](../priorities/README.md#replay), the numerical proposals can be regenerated in a new directory.

~~~sh
out=$(mktemp -d)
python3 -Bu search.py "$NOTE25" "$UPDATE" "$out/run"
~~~

The preliminary trials use orders and caps from `routes389`, `trim162` and `quarter389`. A preliminary search restricts 100 to generate further orders. The final comparisons reprice them with 100 free. Compare decompressed JSON on the same solver version. The proofs use the stored integer weights, independent of how the search solver chose its basis.
