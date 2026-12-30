# The two rows at 180 and 270 if they both lie with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding a private point of 180](../low180T/README.md#conditional-theorem). Thus the geometry is `555T` in `111-023-0123`, with 150 in the region $R_0$ of 30 and both 210 and 270 in the region $R_1$ of 42.

**If 180 also lies in $R_1$, then both 180 and 270 have the digit of 30 modulo 5 and their residues are different modulo 9.**

## Proof

Assume 180 lies in region 1. By [the half restriction](../low180T/README.md) it is on the half $H_1$ of 60 and has a private point. The digit of 10 would exclude a private point by containment. The [five distinct digits](../other100T/README.md) therefore leave those of 30, 40, 60 and 100. By [the two restrictions at 270](../row270T/README.md), 270 uses the digit of 30 or of 100.

Use the same [positions and counts as for the opposite half](../low180T/README.md#proof) with the following changes. Prescribe transformed residue 10 modulo 12 at 180. Let $X$ be its support in the binary and ternary coordinates, given by $z=1$, $q$ odd and $3\mid j$ in the notation of that comparison. Thus its term in $1000a$ is $200[X]$. Let $Y$ be the corresponding support of 270, given by $z=1$ and $j=i$, with $i=0$ in `S` and $i=1$ in `D`. Again take all three thirds of 126. Use one of the following comparisons at a time.

| Test | Agreement modulo 5 | Fibres | Change |
|---|---|---|---|
| `F` | 180 with 100 | $X$ | Drop the lift of 100 |
| `Q` | 180 with 40 | $X$ in quarter 1 | Drop one copy of the row |
| `G` | 180 with 60 | $X$ | Use the empty event below |
| `T0`, `T3` | 270 with 100 | $Y$ in $H_1$ | Drop the lift of 100 |

In `Tr` also prescribe transformed residue $2r$ modulo 8 at 88 and add $[q\bmod4=r]$ to $11c$. Quarter 2 is equivalent to 0 by interchanging the two quarters of the other half. [Quarter 1 was already excluded for this digit of 270](../same100T/README.md).

In `F` and `Tr` the active row contains the entire lift of 100. In `Q` the two active rows agree. Use the [singleton saving for the complete physical list](../row270T/README.md#counting-the-duplicated-row-once). With $s=1/25$ for a lift and $s=1/5$ for a row, replace the nominal $a$ by $a-s$ for the physical bounds and add to the credit
```math
\gamma_5\big((a-\delta_5)_+-(a-s-\delta_5)_+\big).
```
The actual length may exceed the compulsory length. Convexity ensures the gain is at least this large. These changes on the complete list leave the nominal prices on prefixes unchanged.

In `G` the [common digit of 70 and 210 is the digit of 60](../other100T/README.md#consequence-for-the-common-digit). On $X$ the row of 180 makes the grouped event empty. Use [the empty event calculation](../meet270T/README.md#a-completely-forbidden-row) with $X$ in place of the ninth of 270. In tests grouping the pair keep the mark at 11, calculate the physical bounds without the two marks at 7 on $X$ and add $w_1(a)(B_2-B_0)$ there to the mixed credit calculated without those marks. In ungrouped tests make no change.

The ten margins exclude the four indicated agreements without assuming they are mutually exclusive. Hence 180 and 270 must both use the digit of 30. If they shared a third, 180 would cover the trace of 270 on $H_1$. This contradicts [the private point of 270 on that half](../private270T/README.md).

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 1,034 tests including 198 grouped tests. The smallest floor in units of $10^{-15}$ occurs in `T3D` and is 12055689270 in [fast](fast.txt) and 12055689271 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 314,720 projected residues, transport of the 81 triples of ternary positions, the overlap calculations, rank profiles and the grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
