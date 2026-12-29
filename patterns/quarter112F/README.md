# Opposite quarters at 40 and 112

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates write $a_m$ for the residue at $m$. If 40 agrees with 28 modulo 4, then

$$
a_{112}\equiv a_{40}+4\pmod8.
$$

In particular 112 is in the half of 28. Together with [the conclusion for 40 in the other half](../allT/README.md), **112 always agrees with 28 modulo 4 and always differs from 28 modulo 7**.

## Proof

Use [the position of 112](../allT/README.md), [those of 198 and 270](../loc198F/README.md) and [that of 330](../loc330F/README.md). If 40 agrees with 28 modulo 4, the two keys are `0100Y` and `0110Y`. On the transformed large parity $x=2q$ take 28 on even $q$ and the quarter of 40 at $q=0\bmod4$. Thus 60 is on odd $q$ in region 0. Write $p$ for the half of 100, the third bit of the key.

Let $j$ be the quarter of 112, so that its transformed address modulo $\gcd(112,24)=8$ is $2j$. Its [private point](../allT/README.md) guarantees presence. Apply the [weighted comparison](../one198F/README.md) with its charge restricted to this address. Also take the charge of 330 at address 4 modulo 6 in region 1. Leave 352 and 448 unrestricted. Test $j=0,1,3$.

### High and pure bounds

In addition to the earlier physical lengths, on the octant of 112 count $1/7$ at 7 in each large region. On the third of 198 in region 1 count $1/11$ at 11. Both enter only the [high and pure bounds](../full331/README.md#an-additional-discount-off-the-common-digit). All remaining physical entries are constant on the two octants of each quarter. Every binary test is a union of quarters, and their band calculation sorts the entries within its support, so assigning the extra length of 112 to $q=j\bmod8$ gives the same sorted lists as assigning it to $q=j+4\bmod8$. This uses the same weighted address of 112 for both choices.

For region $z=0,1$, take the ninth of 270 in region 0 at $y=0$ and the third of 126 in region 1 at $y\equiv0\bmod3$. For the third of 198 try all $t=0,1,2$ and maximize each bound separately. The length sums at 5, 7 and 11 before overlap are

$$
\begin{aligned}
1000a &= 208+240[z=0]+200[q\equiv0\bmod4]
 +200[z=0,\ q\text{ odd}]+40[q\equiv p\bmod2]+200[z=y=0],\\
7b &= z+[q\text{ even}]+[q\equiv j\bmod8]+[z=1,\ y\equiv0\bmod3],\\
11c &= 1+z+[z=1,\ y\equiv t\bmod3].
\end{aligned}
$$

Count $2-z+[q\equiv0\bmod4]$ whole digits outside the common digit of 70 and 210, using 10, 30 and 40 where present. Use the [ordered-row bounds](../extend355/README.md#proof-of-the-comparison) if one of the two regions has only 80 rows. For each binary band this deletes one copy of the least value before bounding the retained ternary averages from above. Keep the usual mixed prices with the discount determined at 5 and the [support bound for unlisted labels](../tail355/README.md).

### Conclusion

All 54 margins are strictly positive. For $j=3$ we generate a candidate vector from that for $j=1$ by interchanging the odd quarters in quarter tests and in multiplier rows indexed by quarters. The verifier then independently checks every inequality and the signed bound for $j=3$. The proofs do not assume equality of these margins.

This leaves $j=2$ on all nine tuples. Hence 112 and 40 agree modulo 4 and differ modulo 8, giving the asserted congruence in original coordinates. Since 28 divides 112 and 112 has a private point, the agreement with 28 modulo 4 rules out agreement modulo 7.

## Verification

The [verifier](verify.py) uses 36 stored vectors in 54 comparisons. The [transcript](replay.txt) reports the tuple, key, quarter of 112, regional test count, grouped event count and normalized margin scaled by $10^{15}$ and rounded down. The 3,486 tests include 1,415 grouped events. The minimum margin is **6,843,720,895**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
