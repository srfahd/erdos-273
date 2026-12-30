# The two digits of 180 and 150 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding a private point of 180](../low180T/README.md#conditional-theorem). Thus the geometry is `555T` in `111-023-0123`, with 150 in the region $R_0$ of 30 and both 210 and 270 in the region $R_1$ of 42.

**If 180 lies in $R_0$, the digits of 180 and 150 modulo 5 are those of 40 and 100, in some order.**

## Proof

By [the half restriction on 180](../high180T/README.md), it lies on the half of 28. Its [private point](../low180T/README.md) rules out agreement at 5 with 10 or 30. It also [differs from 60](../third70T/README.md). The [first witness in quarter 3](../close111/README.md) excludes those same three digits for 150. The [five distinct digits](../other100T/README.md) leave only those of 40 and 100. It remains to rule out equality of the digits of 180 and 150.

Suppose they agree. Normalize the third of 180 to third zero of region 0. Take the [physical counts and positions of the comparison at 112](../right112T/README.md#proof) with the following changes. Prescribe only parity at 112 and use transformed residue zero modulo 12 at 180. On binary eighth $q$, ternary ninth $j$ and region $z$ put

$$
Y=[z=0][q\text{ even}][3\mid j].
$$

Where $Y=1$, the row of 180 covers the lift at 150. In the complete physical list add the contribution $1/5$ of 180 and remove the covered lift. This changes the compulsory singleton length from $448/1000$ in the earlier comparison to $608/1000$ here. The corresponding nominal length including both labels would be $648/1000$. This change occurs entirely outside quarter 1 of region 0, where we still use the failing choices of the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150.

Use [the covered lift calculation](../same100T/README.md#proof). For $`h_5(x)=\gamma_5(x-\delta_5)_+`$ add on the indicated fibres the credit

$$
h_5(648/1000)-h_5(608/1000).
$$

Indeed $h_5(A)-h_5(A-1/25)$ is nondecreasing in $A$, and the nominal singleton length including any additional labels is at least $648/1000$ there. Recalculate all physical bounds and discount bands with the shorter length, keeping the nominal mixed prices on prefixes. Keep the same marks, the same grouped comparison and [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378. The credit takes the negative base margin to a strictly positive final margin, excluding the proposed agreement.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 141 regional tests including 41 grouped tests. The final floor in units of $10^{-15}$ is 18157273879 in [fast](fast.txt) and 18157273880 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 31,472 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
