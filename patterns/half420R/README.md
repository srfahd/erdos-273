# Simultaneous private points on the half of 420

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose the classes at 150 and 210 lie in $R_0$ and the class at 126 lies in $R_1$. Use the positive comparisons of [the parity argument for 420](../odd420R/README.md).

Let $A,D,F$ be the classes at 70, 210 and 420 respectively. Let $G$ be the [common digit of 70 and 210 modulo 5](../unionGrid/README.md). The class $F$ occurs, is odd and has a private point. It therefore lies in $R_0$ or $R_1$. Write $H$ for its residue class modulo 4. For any positive integers $a,b$ with $a\ge2$ put $M=2^a3^b$.

| Location of $F$ | Necessary private points |
|---|---|
| $R_0$ | $D$ has a private point in $H$. |
| $R_0$, with $F$ on digit $G$ at 5 | $A,D,F$ have private points in a **single residue modulo $M$**. |
| $R_1$ | $A,F$ have private points in a **single residue modulo $M$**. |

The simultaneous points are distinct integers. They have the same binary and ternary coordinates to the specified depths, and the residue in either simultaneous conclusion lies in $H$. One can take $a,b$ at least as large as the corresponding exponents of every modulus in the finite cover.

For example, if $F$ lies in $R_0$ on the half of 28, then **210 differs from 28 modulo 7**. Otherwise the entire trace of $D$ in $H$ would lie in 28, excluding the private point in the first row.

## Why the low digits may vary

The classes $A,D,F$ are pairwise disjoint. The first two are disjoint by [necessity of 210](../near0100/README.md#consequences-at-210). The last is disjoint from both because an intersection would put it inside a class of a divisor, making it redundant. Redundancy is excluded by the parity comparison after deletion of 420, which preserves all the assumptions on the other classes.

We use the comparison against a missing 420 in a slightly wider setting. For each fixed binary and ternary point, retain the usual **base supports** of $A$ and $D$ in the two large regions. This means one target from $A$ everywhere in $R_0$ and $R_1$, and one from $D$ everywhere in $R_0$ only. Each is a single low condition specifying one digit at 5 and one at 7. Allow those digits to vary with the two fixed coordinates. Require that the two targets on $R_0$ share their digit at 5 and specify different digits at 7. In $R_1$ there is no such requirement. There is no separate target from 420. These are local forbidden sets used to test the original cover. They need not arise from new residue classes.

The necessary comparisons are unchanged for the following reasons.

1. The [low construction](../rederive339/README.md#3-derivation-of-the-low-prices) conditions on the full binary and ternary coordinates **before** choosing the measure at 5, 7 and 11. One can refine those first coordinates to include $M$ without changing any test. At a fixed point, the two targets on $R_0$ are on one common digit and are of the same low type $5\cdot7$. This is precisely the hypothesis for [grouping](../group420/README.md#grouping-the-targets) when $2v_7\le1$. With ordinary prices they admit the same two suppressions. The lone target on $R_1$ admits the same single suppression. The [physical high and pure bounds and mixed credit](../six/events.md) use the local target counts and common digit condition, with all other lengths unchanged. No choice compares the value of the digit at two different points.
2. In [compression and telescoping](../rederive339/README.md#compression-and-one-hand-calculation), a mixed label enters by its support in the first two coordinates and its type in the last three low coordinates. The supports of the two targets are exactly those of 70 and 210. Their types do not change. At grouped prices they are compulsory throughout the test in $R_0$. At ordinary prices the pointwise upper functional on each sublist is the same function of its list of types as before. In particular its increments and its ordered compression are unchanged. The high labels and their common budgets belong to the original cover, and the local alterations do not touch any of those labels. The row and column deletions also remain unchanged.
3. In the [weighted comparison](../quarter70/README.md#weighted-comparisons) the required single addresses for 70 and 210 modulo $\gcd(144,m)$ are still their original addresses modulo 2 and 6 respectively. No choice of a new address per test is made. The low list has no 420 target in the large regions. The absent label may keep a nominal small-side address throughout. Its nonnegative price there may be included by the sublist bound. In the small regions the original 420 had no effect since it was odd.

Consequently, if these local targets together with all unchanged classes cover the large regions, the same positive comparisons contradict coverage. The remaining odd progression lies inside the class at 6.

## Coincidence in one residue

First suppose $F\subset R_0$ and that its digit at 5 is $G$. On each residue modulo $M$ inside $R_0\cap H$ all three targets $A,D,F$ are active in the first two coordinates. If no such residue contains private points of all three, choose on each residue one of the three with no private point there. Drop that target on that residue. Every point it loses is covered by unchanged classes by pairwise disjointness. Assign the remaining two local targets to the slots of 70 and 210, in either order. They have the same digit at 5 and different digits at 7. Outside $R_0\cap H$ keep 70 and 210 unchanged, since 420 has no points there. The wider comparison applies and gives a contradiction.

Next suppose $F\subset R_1$. On each residue inside $R_1\cap H$ there are just two targets $A,F$. If they never both have private points in a single residue, drop a target with none there and assign the remaining target to the slot of 70. There is no common digit requirement in this region. Keep $A,D$ as before elsewhere. The same contradiction proves the assertion.

## A private point of 210 without an assumption on the digit of 420

Let $F\subset R_0$ and suppose $D$ has no private point in $H$. Put 210 on the projection of $F$ modulo 210. Put 420 on the half $D\setminus H$, a single class modulo 420 since $\operatorname{lcm}(210,4)=420$. Every point of $D\cap H$ already had coverage from an unchanged class by disjointness. All old points of $F$ stay covered by the new 210. This gives a genuine cover, preserving the frame, word, geometry and the required locations of 126, 150 and 210.

Apply the [digit theorem](../unionGrid/README.md) to that cover. The original $F$ must use $G$ at 5 because its projection does. The simultaneous conclusion already proved in $R_0$, applied to the **original** cover, now gives a private point of $D$ in $H$. This is a contradiction.

## Finite control

The [control](audit.py) checks the exchange on the common period 420, then the local choices on each active residue. It uses every subset of targets having private points on that residue. The argument for all depths $a,b$ is the pointwise proof above.

The [transcript](audit.txt) covers 27,720 exchanges and 164,640 valid choices of a local omission. Finer residues inside one active class modulo 12 preserve all 35 pairs of digits at 5 and 7 by the Chinese remainder theorem. The numerical comparisons are those of the parity and digit arguments linked above.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
