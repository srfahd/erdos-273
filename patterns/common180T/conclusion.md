# The location of 270 when 60 agrees with 28

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs and the external estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Let $a_m$ be the original residue at modulus $m$. If

```math
a_{40}\not\equiv a_{28},\qquad
a_{100}\not\equiv a_{28},\qquad
a_{60}\equiv a_{28}\pmod 4
```

where all three comparisons are modulo 4, then

```math
\boxed{a_{270}\equiv a_{42}\pmod 6.}
```

There is no extra hypothesis on 256, 486, 540 or 810. The [earlier private-point arguments](../thirds0103/status.md#restrictions-throughout-f1) force 270 to occur. In terms of normalized assignments, the conclusion excludes **`1010Y` in all nine tuples**. This argument does not exclude `1011`. By contraposition, under the first two comparisons, a placement of 270 in the progression of 30 forces 60 to differ from 28 modulo 4. In that case the earlier restriction on 198 leaves the key `1110Y`.

## Proof

Write $R_0,R_1$ for the progressions modulo 6 containing the classes of 30 and 42 respectively. The [orientation theorem](../allT/README.md#conditional-theorem) puts 270 in $R_0$ or $R_1$. Suppose it is in $R_0$. Then 198 lies in $R_1$, giving `1010Y`. The [first reduction](complete.md) excludes both D tuples and five T tuples, including `553T`. Thus only `333T` and `555T` remain.

1. **180 lies in $R_0$.** The [regional comparison](../where180T/README.md) excludes absence, small parity and the half of 28 in $R_1$. An odd-half placement in $R_1$ is impossible in [555T](../odd180T/README.md). In `333T` it would impose [specific digits and locations at 240 and 750](../odd180T/three.md). The [four cases at 280](../odd180T/end.md) then give a contradiction. This step makes no use of the later private point at 280.
2. **The digits in $R_0$ are constrained.** The [third of 180](../inside180T/README.md) misses the ninth of 270. The [outside comparison](../outside180T/README.md) puts both labels on the common digit $G$ of 70 and 210. The four digits of 10, 30, 40 and 70 are distinct. The residues of 100 and 150 occupy distinct children of the fifth digit $F$. Now [750 is in region 0](../force750T/README.md), [400 is on the large parity and 40, 60 and 240 agree modulo 5](../last240T/README.md). Also 240 lies in $R_0$ and [420 lies in region 1](../locate420T/README.md).
3. **280 has digit $G$.** The [private point of 280](../locate280T/README.md) leaves $F$ and $G$. The [two residues modulo 125](../p240T/README.md) of 250 and 750 both lie in $F$, away from the child of 150. The [seven-leaf calculation](../child280T/README.md) excludes $F$ at 280.
4. **`555T` is impossible.** The [joint omission of 70 and 280](../hG555T/README.md) excludes every octant of 400 in this tuple.
5. **`333T` is impossible.** First suppose 540 lies in $R_1$. The [27-band calculation](../bands810T/README.md) forces 540 into the half opposite 28 and 810 into $R_0$. The [two comparisons R and C](../last810T/README.md#the-progression-of-42) exclude this, while S excludes the small parity and absence of 540. Thus 540 lies in $R_0$. By [the comparison at 540](../g540T/README.md) it uses digit $G$ in the half opposite 28 and its ninth must miss both the third of 180 and the ninth of 270. Then [810 lies in region 0](../away810T/README.md). Finally [all positions and digits of 810 in that region](../in810T/README.md) give positive margins, the last contradiction.

This proves the stated location in the original coordinates. The [union calculation](../thirds0103/remaining.txt) counts each exclusion once. The result is conditional on the cited estimates, including the hypotheses for the unbounded set of primes. It does not exclude every cover in this family.

## Reproduction

The extension to the seven T tuples uses 751 additional weight files in 3,808 positive comparisons. Counting each application, they involve 339,090 regional tests including 124,930 double events. The [inventory](../thirds0103/status.txt) instead counts a stored test only once per file. The individual comparisons give their tables, exact checks and input requirements. For the integrated check use [the placement replay](../thirds0103/status.md#reproduction) with `--placements-only`. Each reported positive normalized margin is a lower bound at scale $10^{15}$. It contradicts the nonpositive bound required of a cover. The [signed test for the next key](../next1011/README.md) is separate from the proof.
