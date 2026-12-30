# Three columns on the same row when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 112 and 280](../leftHalfV/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 and 270 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper.

**If 420 lies in $R_1$ and agrees with 28 modulo 4, its digit at 5 differs from that of 60.**

## Proof

Suppose 420 has the digit of 60. By [the common digit result](../finish100V/README.md), 70 and 210 also have this digit.

Use [the seven domains](../batch111/README.md#seven-domains) of $A$ and the quarter $r$ of 88. Start with [the comparison at 600](../low600V/README.md#proof) with the following changes in transformed addresses.

* Require 4 modulo 12 at 420 and 0 or 4 modulo 6 at [600](../low600V/README.md).
* Require 0 modulo 4 at [112 and 280](../leftHalfV/README.md).
* Use [198 in region 1](../place198V/README.md) when $r=3$.

Use the same D and F cases for 270. For $r\ne3$ take suffix `89`. For $r=3$ take `80` when 198 and 126 occupy the same third of region 1. Otherwise put 126 on third 0 and 198 on third 1. In this case take `01` or `21` according to the eighth of 112, prescribing residue 0 or 4 modulo 16 respectively. These representatives suffice by [the same binary symmetries](../proper270T/README.md#seven-domains), with only `01` needed for `012`. This gives twenty cases.

### The event on the half of 28

Use [the physical comparison](../low600V/README.md#physical-comparison) with the same nominal lengths, overlap reductions, shortened support of 70 in region 0, and separate extrema over the positions of 378. Only region 1 changes. Every test used there is contained in a single half. On the half of 28 count the additional mark of 420 with 70 and 210. If the compulsory count at 7 is $b$ in units of one column, retain $n=\min(3,6-b)$ marks on this half and two on the other half. Keep 70 and 210 first.

For a cap $e/1000$ at 7 take a group of three on the half of 28 when $7(1000-e)\ge3000$. In all other cases use the usual group of two when $7(1000-e)\ge2000$, and otherwise leave the marks ungrouped. Apply [the grouped bounds](../events280T/README.md) on the physical fibres and [the common-digit prices](../columns280T/README.md) in the mixed comparison. In the case $b=4$ and a group of three, the physical high, pure and intersection terms use only the two retained marks. All three are still grouped in the mixed prefixes. The three labels are active throughout the half, have the same low type and have the common digit assumed at the start.

All twenty margins are positive. This excludes the common digit in the stated position. The comparison leaves open the case of a different digit there.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,041 regional tests, 429 grouped, including 167 groups of three. The minimum normalized floor in units of $10^{-15}$ occurs at `013-2-D89` and equals 456,430,853 in [fast](fast.txt) and 456,430,854 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 629,440 projected residues, physical profiles over all nine positions of 378, retained supports and averaged prices. It checks all distinct pair splits and a direct triple prefix comparison at each binary depth used for triples.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
