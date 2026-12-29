# Diagnostic for two distinct-digit placements

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

This is a numerical diagnostic for the [distinct-digit branch](../unionThree/README.md#conditional-theorem) of `0100100` in `555T`. The signs below refer to **particular integer weights**. A negative comparison is inconclusive. It gives neither a cover nor a proof that a better choice of weights is impossible. The selected placements are consistent binary and ternary projections of individual classes. We have no simultaneous realization of the required coverage or privacy properties. The pilots are outside the chain of theorems.

Use the [two orientations and ternary row conventions](../union198/README.md#proof). Write $t$ for the binary sixteenth, $q=t\bmod8$ for the eighth and $j$ for the ternary ninth. A quarter specifies $q\bmod4$, a half specifies $q\bmod2$, and a third specifies $j\bmod3$. Locations in the following table are hypotheses of each diagnostic.

| Label | `101L` | `111B` |
|---|---|---|
| 60 | Region 0, half 0 | Region 0, half 1 |
| 180 | Region 0, half 1, third 1 | Region 0, half 0, third 1 |
| 240 | Region 0, eighth 1 | Region 0, eighth 2 |
| 270 | Region 0, ninth 0 | Region 1, ninth 0 |

In both placements 28 is on half 0, 40 on quarter 1, 88 on quarter 3, 100 on half 1 and 112 on eighth 0. Put 150 in region 0, 250 on the large parity, 280 on quarter 2 and 352 on sixteenth 3. Use the distinct digits at 5 of 70 and 210. In region 1 put 126 on third 0, 198 on third 1, 396 on half 1 of third 2, 336 on eighth 4 and 420 on half 1. Also place 210, 330 and 378 there. Keep all ninths of 378. For each of its possible thirds use one representative, adding ninth 3 in `111B` to distinguish coincidence with the ninth of 270. All other labels retain the restrictions of the earlier comparison.

The `q240e0`, `q240e3` and `q240e4` variants change the eighth of 240 in `101L` to 0, 3 and 4, respectively. All other addresses remain fixed. The [audit](audit.txt) tests the projection of each specified address from the product of residues modulo 32 and 27 to the corresponding price table modulo 144. This includes the sixteenth of 352, which projects to an eighth. It checks all nine possible ninths of 378 against the representatives.

## Local calculation

Use the [physical counts before marking the targets](../union198/README.md#proof) with the addresses above. Include all the indicated contributions of 180 at 5, of 112, 336 and 378 at 7, and of 88, 198, 352 and 396 at 11. The `q240` series also includes 240 at 5 on its specified eighth. In the first two series 240 is priced at its address and omitted from that lower bound. Keep the union of 70 and 210 in region 1 and mark 70 alone in region 0. In region 1 also mark 330 at 11. In `marks` and the `q240` series use an additional target at 7 wherever 280 or 420 is active. Their binary supports are disjoint. Let $p$ indicate this additional target, and let $z=0,1$ be the large region.

In the notation of the [enlarged event estimates](../six/events.md), put $B_i=h_7(b+i/7)$, $C_i=h_{11}(c+i/11)$, $D=B_1-B_0$, $F=C_z-C_0$, $v=v_5$, $U=1-H_5(a)$. The conserved lengths for the first event and the extra target are

```math
(T,S)=
\begin{cases}
(w_1,pw_2)&z=0,\\[1pt]
(\min(U,2v),pw_1)&z=1.
\end{cases}
```

The union is exempt from suppression, so in region 1 the extra target is the first ordinary target suppressed. Use the [two strip averages](../union250/README.md#the-union-across-ninths) there. In region 0 keep separate discounts at binary rank 3 and ranks at least 4 because 240 can distinguish sibling eighths.

For joint rank zero put $X=U-v$, $Y=1-v_7-B_0$, $Z=1-v_{11}-C_0$. The unnormalized width used is

```math
\max\{0,XYZ-D(T+S)Z-vFY+DF(\min(T,v)+S)\}.
```

Indeed the two enlarged events for 7 contribute increments $D$ apiece when marked, by convexity and $7b+1+p\le6$. For either length $w=T,S$ the intersection of its complement with the complement of the 330 event has mass at most $U-\max(w,v)$. Expand the product of the available widths, use this bound and the [signed estimate for short parts](../six/events.md#high-and-pure-bounds), and use $S\le v$. For positive ranks omit corrections involving any such rank and use the ordinary positive widths. If any reference rank-zero width vanishes, use only the separate factors for the high charge. The pure formula uses $X=U,Y=1-B_0,Z=1-C_0$.

For the mixed reduction, on the comparison interval $[0,U]$ use lengths $T,S$ for the two extra contributions at 7 and length $v$ for the contribution at 11 in region 1. For $s\in[0,U]$ put $n(s)=[s<T]+[s<S]$. Use

```math
\gamma_5(a-1)_+ + \int_0^U \big(C_0 B_{n(s)}+ B_0(C_{z[s<v]}-C_0)\big)\,ds .
```

This is the [product correction](../product420/union.md#credit) with an optional extra target, using the ordinary comparison intervals in region 0. No second allowance for overlap is added. The audit evaluates the integral directly and expands the local widths using complement intersections. Use the maximum high and pure bounds and the minimum mixed reduction over all ninths of 378, separately for each test.

## Reading the signs

Each row uses newly selected weights. The first series examines the union and the product with the event at 11. The second adds the events for 280 and 420. The last includes the singleton of 240 on its full eighth. In `101L` this last change gives a positive comparison at eighth 1. Moving only 240 to eighth 0, 3 or 4 leaves a negative diagnostic in each of the additional runs. In `111B` the selected comparison becomes positive already with the two extra targets. The two orientations and these specific positions are a small sample of the unresolved branch.

## Reproduction

The [verifier](check.py) reconstructs the diagnostic values with integer and rational arithmetic from the stored weights. The [fast](fast.txt) and [signed](signed.txt) results are normalized floors in units of $10^{-15}$. The audit verifies the local formulas and positions independently. Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
