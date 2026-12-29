# An exchange in 0100100 at multiples of 210

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../other0100/README.md) or [geometry `553T`](../other553T/README.md) and no private point of 70 in the progression $R_0$ of 30 modulo 6. Write $R_1$ for the progression of 42. By [the location of 210](../near0100/README.md#consequences-at-210), 210 lies in $R_1$. The traces $A,B$ of 70 and 210 in $R_1$ are distinct classes modulo 210 with a common digit $G$ at 5.

Let $m>210$ be a multiple of 210 with $m+1$ prime. Choose either trace $D=A$ or $B$. Suppose **all but possibly one lift of $D$ modulo $m$ are covered by the classes other than 70, 210 and $m$**. Then the class at $m$ occurs in $R_1$, has a private point, has digit $G$ at 5 and has a digit at 7 different from those of both traces.

If necessary interchange the two traces, by projecting 210 to 70 and restricting 70 to $R_1$ as 210. This keeps the cover since region $R_0$ remains covered even without 70 and the third odd progression is in the class at 6. Thus assume $D=B$. Place $m$ over the exceptional lift and place 210 over the former $m$ by projection, omitting 210 if $m$ was absent. All old points of $m$ are still covered. The supposition covers the rest of $B$. In particular $R_0$ is still covered without 70. This operation preserves the word, the frame and the geometry.

By [necessity and placement of 210](../near0100/README.md#consequences-at-210), the old $m$ occurs in $R_1$. Applying agreement at 5 to the new cover gives $G$. Its new 210 cannot coincide with $A$ by disjointness. It cannot coincide with $B$ either, since then the new 210 would be redundant by the supposition and the new $m$. Thus all three digits at 7 differ. If the original $m$ had no private point, delete it. Since it lies in $R_1$, this preserves the hypothesis on 70, and the same argument now gives a contradiction to its absence.

In particular, **if 28 agrees with 70 or 210 modulo 7 then 420 satisfies all these conclusions**. Indeed [28 is odd](../trim108/README.md), $\gcd(28,210)=14$ and $\operatorname{lcm}(28,210)=420$, so it covers one of the two lifts of the corresponding trace. This strengthens the [earlier private point consequence](../trace100/README.md#consequences-at-420) under the stated assumptions.

The [finite check](exchange.py) verifies the relocation for 420 in [707,280 cases](exchange.txt), including an absent 420. It uses the minimal set that must be covered by unchanged classes and assumes no realizability of that set as the exact covered set. The argument for general $m$ is independent of this calculation.

~~~sh
python3 -B exchange.py | diff -u exchange.txt -
~~~
