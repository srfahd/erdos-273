# Enlarging the union in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions of 30 and 42 modulo 6 respectively. Assume 70 has no private point in $R_0$.

**The digits of 70 and 210 agree modulo 5 and differ modulo 7.** This removes the additional location assumptions in [the earlier comparison](../align70L/README.md#conditional-theorem). The conclusion is conditional on the specified geometry and lack of a private point of 70 in $R_0$.

## Cases

By [the private point theorem](../near0100/README.md), 210 is in $R_1$, disjoint from 70. Also [126 is in $R_1$](../trace126/README.md), [100 is odd](../even100C/README.md), and [150 is in $R_0$](../traceOneFull/README.md). Omit 70 in $R_0$, where every one of its points already has other coverage. Suppose the digits of 70 and 210 at 5 are distinct.

Use the [transformed regions](../routes389/README.md#proof). Write $q$ for the binary eighth and $j$ for the ternary ninth. Use [orientation `shp`](../traceOneFull/README.md#proof). Put 28 on even $q$, 40 on quarter $s=0,1$, 60 on half $h$ in region 0, and 100 on half $p$ in both regions. Normalize 126 to third zero of region 1. For the seven orientations from `000` to `110` leave 250 and 270 unrestricted. For `111` use the following three cases. In case R put 270 on ninth zero of region 0.

| Case | 250 | 270 |
|---|---|---|
| C | Small parity | Anywhere |
| R | Large parity | Region 0 |
| X | Large parity | Outside region 0 |

Absence may be assigned nominally to a small region. The [small-region diagrams](../columns1100/README.md#simultaneous-rows-and-columns) in `555T` have 27 rows of width 35 and 27 rows of width 3 in region 3, and 41 rows of width 47 in region 5. There are 81 full rows in each large region.

In region $z=0,1$ use compulsory individual lengths $a,b,c$ at 5, 7, 11 respectively.

```math
\begin{aligned}
1000a &= 200+8[\mathrm{R\ or\ X}]+240[z=0]+40[q\equiv p\bmod2]\\[1pt]
      &\quad +200[q\bmod4=s]+200[z=0][q\equiv h\bmod2]+200[\mathrm{R}][z=0][j=0],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

In region 0 use the ordinary discount at 5 and no correction from 70. In R only, include the [overlap correction](../more198Z/README.md#the-overlap-correction) with fine length 88 in the quarter of 40. It uses precisely the classes 10, 30, 40, 60 and 270 together with 100, 150 and 250. No further credit for excess, rank one or mixed intersections is taken.

## Enlarged union in region 1

Use the notation of the [enlarged event proof](../six/events.md). Write $U=1-H_5(a)$, $v=\gamma_5/5$, $T=\min(U,2v)$ and $d=H_7(b+1/7)-H_7(b)$. The two distinct digits of 70 and 210 at 5 form an event $G$ on which there is precisely one additional individual condition at 7 from these two labels. Its residue may vary with the value at 5. For the [union price](../unionR1L/README.md#union-in-region-1) choose the measure on 5 in the usual way, suppressing only other eligible targets. The total mass $m$ is at most $U$ and the mass on $G$ at most $T$.

Enlarge $G$ to an event $E$ of mass $\min(m,T)$, splitting atoms with an auxiliary uniform coordinate if needed. Impose one extra condition at 7 throughout $E$, retaining the actual condition on $G$ and choosing any digit on $E\setminus G$. The initial interval bound for the full list still uses the same mass bound $T$ for this single event. All actual cylinders retain their upper bounds. The prices and the telescoping comparison on optional sublists are therefore unchanged.

Outside $E$ the mass at 5 is at most $U-T$. Thus at zero rank of 7 take width $Y-d$ everywhere, with $Y=\alpha_7-H_7(b)$, and additional width $d$ off $E$. Use the [signed bound for mass below $v$](../six/events.md#high-and-pure-bounds) before clipping. At joint rank zero of 5 and 7 the resulting coefficient is

```math
\max(0,(U-v)(Y-d)+(U-v-T)d)=\max(0,(U-v)Y-Td).
```

At positive ranks of either prime retain the usual separate bounds. For pure charges the corresponding mass bound is $U(1-H_7(b))-Td$. In both cases include the ordinary factor for 11. Apply [compression for tests through binary depth four](../octQ0/README.md#tests-at-depth-four) and [the binary increment comparison](../quarter70/README.md#weighted-comparisons) using the same functional and schedule for all locations.

## Exact checks

The [verifier](check.py) uses the [ordinary price replay](../more198Z/check.py) with the [union prices](../unionR1L/check.py) and [eighth tests](../octQ0/check.py). Only case R activates the overlap correction. The actual orientations and compulsory lengths come from `orientation` and `position`. The [audit](audit.txt) independently checks 314,720 projections and the physical bounds on 36,252 cells with multiplicity. There are 1,171 tests in ten comparisons, 1,022 shape inequalities, 2,080 increment inequalities and 1,039 slope records. In units of $10^{-15}$ the minimum normalized floors are 564868188 in the [fast replay](fast.txt) and 564868192 in the [signed replay](signed.txt), both for X. Both minima are positive, contradicting the nonpositive comparison required for a cover. This proves equality modulo 5. The classes are odd and disjoint, so their residues differ modulo 7.

The [exchange at multiples of 210](exchange.md) gives an additional restriction when 28 agrees modulo 7 with 70 or 210.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
