# Necessary positions in orientation 101 for distinct digits of 70 and 210

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume a finite cover by single residue classes $a_m\bmod m$ with distinct moduli $m=p-1$, where $p\ge5$ is prime. Use [the twelve-pair frame of case 389](../trim88/README.md#conditional-theorem) and [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Take word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `101`](../halve70/README.md#eight-comparisons-per-geometry), so 60 agrees with 28 modulo 4 while 40 and 100 differ from 28 modulo 4. Write $R_0$ and $R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$, 210 lies in $R_1$ and the residues of 70 and 210 differ modulo 5. There are no additional assumptions on the sets of witnessing quarters.

**The five rows of the following table use five distinct residues modulo 5.**

| Digit | Moduli sharing it |
|---|---|
| $a_{10}$ | 10 |
| $a_{30}$ | 30 |
| $D$ | 40, 60, 240 |
| $G$ | 100, 150 |
| $J$ | 70, 270, 280 |

Moreover 100 and 150 differ modulo 25. Both 240 and 270 lie in $R_0$. The classes of 88 and 240 agree modulo 8, agreeing with 40 modulo 4 but differing from it modulo 8. The class of 280 agrees with 28 modulo 4 and has a private point in $R_0$. Its residue modulo 7 differs from those of both 28 and 70.

These are restrictions on a hypothetical covering. This branch is not excluded by the table. The other placement and digit hypotheses of the problem require separate arguments.

## Proof

Use [the transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity, the half $H$ of 28 given by the even $t$ and the half $K$ by the odd $t$. A quarter is a residue of $t$ modulo 4. Put 40 on quarter 1.

1. [Locate 270](../rightDistinctW/README.md) in $R_0$. Apply [the two exclusions involving 60](../digit60W/README.md) and [the common digit argument](../avoid270W/README.md#the-common-digit-of-40-and-60). These use [the first witnesses](../allLeft/README.md) and [private columns](../liftR1/README.md#private-columns-in-the-progression-of-30). Thus 40 and 60 have digit $D$, and [the separation of 150 and 270](../lift270W/README.md) gives the other two digits $G,J$ outside the digits of 10, 30 and 40. Each of 70 and 100 must use $G$ or $J$.
2. Apply [the preliminary placement of 240](../place240W/README.md) and [the final four comparisons](../finish240W/README.md) to put it in $R_0$. The [two alternatives for 70](../restrict70W/README.md) exclude 88 on quarter 1. The [comparison on the half of 28](../match88W/README.md) excludes both even quarters, so 88 lies on quarter 3.
3. Suppose 70 uses $G$. Then [240 occupies quarter 3 with the digit of 40](../quarter240W/README.md) and [the five increments](../fiveGainW/README.md) exclude 100 on $J$. Both 100 and 150 use $G$, with different lifts by the first witness on quarter 1. Use [the simultaneous support result](../support101W/README.md) for the presence and private points of 352 and 400. The [first 29 comparisons](../lift400W/README.md) and [the last ten](../end400W/README.md) together contradict this possibility. The [orbit enumeration](../end400W/orbits.txt) accounts for 8,192 entries including the two alternatives for the digit of 400 when needed.
4. Thus 70 uses $J$. The [simultaneous restrictions at 3 and 5](../cross70W/README.md) put 100 on $G$, again with a lift different from that of 150. The [quarter comparison](../narrow240W/README.md) puts 240 on quarter 3 with digit $D$ or $J$. The [positions of 198 and 396](../finishJ30W/README.md) exclude $J$.
5. The [half comparison](../half280W/README.md) puts 280 on $H$. Its [private point in the progression of 30](../private280W/README.md) forces $G$ or $J$. The [variable column at 7](../union280W/README.md) excludes $G$. Finally $28\mid280$ and $70\mid280$. Agreement with either class modulo 7 would make the class of 280 a subset of that class by the congruences already proved. This contradicts the private point.

## Verification

The [replay](replay.py) covers the 18 comparison blocks in this proof, with [206 comparisons and 29,504 regional tests per arithmetic mode](check.txt) counted with multiplicity. The first command checks the recorded positive margins and the counts. The second runs the calculations and audits and compares 77 transcripts byte for byte. Use [the external inputs and compiled evaluators](../batchDistinctV/README.md#verification) and keep assertions enabled.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~

The [support table](../support101W/README.md#verification), earlier placement and witness lemmas, and the external estimates have separate dependencies. The [GPU screen](../batch101W/README.md) is not used as a premise.
