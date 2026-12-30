# Locating the lift at 600 in a two-quarter case

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, word and placements](../oneFull/README.md#conditional-theorem) for geometry `555T`, orientation `101`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the sets of witnessing quarters $A,B$ are respectively `02` and `0123`.

**The class at 600 is odd and lies in one of $R_0,R_1$.** No direction of 280 or 420 is assumed.

## Proof

The [six-quarter reserve argument](../sixReserves/README.md#conditional-theorem) already forces occurrence. We also exclude absence directly. Since $A$ misses a quarter, [70 and 210 agree modulo 5](../allLeft/README.md). Suppose 600 is absent or even. Give it a nominal even address if absent. In [transformed coordinates](../routes389/README.md#proof) this requires odd parity for 600. Leave 280 and 420 unrestricted. Split by the quarter $r$ of 88, taking $r=0,1,3$ since interchanging quarters 0 and 2 preserves $A,B$, the quarter of 40 and all compulsory halves. The class at 88 is thus at $2r$ modulo 8 in these coordinates.

Use the [grouped comparison with the full second support](../fourTwo/README.md#retaining-the-common-digit-in-the-full-region). Retain 150 only on quarters 0 and 2, using the local choices on quarters 1 and 3 of region 0. Keep the whole of region 1 unchanged. Here 70 and 210 are both compulsory, so group them whenever $2\gamma_7/7\le1$. Use ordinary prices otherwise. Keep the third of [126](../force126T/README.md) at zero in region 1. For region $z$, binary eighth $q$ and ternary ninth $j$ the physical lengths before the marks are

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+240[z=0][q\text{ even}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

The last term at 5 counts 60 and the shortened 150. The last term at 11 counts 88 with multiplicity. On each fibre mark 70 at 7 and also 210 in region 1. There is no mark at 11. Use [the same event estimates](../six/events.md) and [the same compression](../octQ0/README.md#tests-at-depth-four) as in the grouped comparison. All three margins are positive without any mixed credit. A class at 600 contained in the progression of 6 can be deleted without changing either witness set. This leaves precisely the two claimed locations.

## Verification

The [verifier](check.py) uses 384 regional tests including 143 grouped tests. The minimum normalized floor is 6393906126 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic, at $r=0$. The [audit](audit.txt) checks 94,416 projected residues, the two retained supports, 108 physical profiles and 140 rank profiles independently.

Use the [external inputs and both evaluators](../oneFull/README.md#running-the-22-tables-together) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
