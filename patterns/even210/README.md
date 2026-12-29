# An odd class modulo 210 in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100100`. In the original coordinates write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **The class at 210 occurs in $R_0$ or $R_1$ and has a private point.** Its residue differs from the residues of 10, 30, 42 and 70 modulo the respective moduli.

## Physical lengths

Suppose 210 is absent or even. Charge it on one small region, allowing either. Use the [transformed regions](../routes389/README.md#proof) and the [35 geometries](../loss0100/README.md#geometry). The small regions use their usual profiles, including [simultaneous rows and columns](../columns1100/README.md#simultaneous-rows-and-columns) where applicable. Use [the odd residues of 28 and 40](../trim108/README.md), [the odd residue of 88](../finish0103/README.md) and [the odd residue of 100](../even100C/README.md). The word places 70 on the large parity. Charge it in both large regions regardless of where its private points lie. Leave 126, 150, 198, 250, 270, 330, 396 and 420 unrestricted.

Use the [orientation bits](../traceOneFull/README.md#proof) $s,h,p$ and binary eighth $q$. Put 28 on even $q$, 40 on quarter $s$, 60 on half $h$ in region 0, and 100 on half $p$. In each large region $z=0,1$ use the following lower bounds on the individual lengths at 5, 7 and 11 before marking 70.

```math
\begin{aligned}
1000a &= 200+200[z=0]+40[q\bmod 2=p]+200[q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z, \qquad 11c=1+z .
\end{aligned}
```

The five contributions to $a$ are from 10, 30, 100, 40 and 60 respectively. The lengths $b,c$ are from 28 and 42, and from 22 and 66. All retained rows in a given large region have the same widths and the same individual lengths at every binary address. In particular deleting up to four rows leaves the binary comparisons unchanged except for the actual test masses, histograms and prices.

## A single marked event

Use [the enlarged event argument](../six/events.md) with $g=1$ in **each** region, with no other marked targets. The parameter $g$ counts the compulsory conditions at 7 on the single digit at 5 of 70. There is no 210 in a large region. No relation of the digit of 70 to other digits is needed.

In that notation put $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$ and

```math
d=H_7(b+1/7)-H_7(b),\qquad
w=v_5-\gamma_5\min\big(4/25,(\delta_5-a)_+\big).
```

In the full list at each physical point, suppress the target of 70 first among its type. If the total singleton length at 5 is $A\ge a$, the event containing its digit has mass at most $w(A)\ge w$. Enlarge it to mass $\min(m,w(A))$ where the selected mass at 5 satisfies $m\le U$. Outside the event the mass is at most $U-w$. The further condition at 7 on the event gives the pure bound

```math
((U-w)V+w(V-d))W.
```

At joint rank zero of 5 and 7 take width $V-v_7-d$ throughout and width $d$ additionally off the event. Apply the [signed bound for mass below $v_5$](../six/events.md#high-and-pure-bounds) to both terms before clipping the result. The coefficient at these two ranks becomes

```math
\max\big(0,(U-v_5)(V-v_7)-wd\big).
```

Keep the separate discounts when either rank is positive and the usual factor for 11 throughout. If a reference width vanishes, use just the separate discounts. Use the ordinary mixed prices with the discount $1-U$ and take no extra intersection or overlap credit. Thus grouping of labeled targets is unnecessary.

Use [compression through binary depth four](../octQ0/README.md#tests-at-depth-four) and [the binary increment comparison](../quarter70/README.md#weighted-comparisons). Because every retained row has identical physical data the same factors apply at all ternary ranks. In a single eighth the binary ranks below four are empty. In particular copying the final discount into the rank-three slot leaves the price unchanged. All charges are combined over tests before maximizing over the allowed locations.

## Verification

The [verifier](check.py) uses eight comparisons in each geometry. The [audit](audit.txt) enumerates 2,048 nominal choices defining the geometry, checks the eight orientations, reconstructs the prices of pure labels and projected supports, and recomputes the physical factors directly. Across 280 comparisons the two integer evaluations each use 15,518 tests. The smallest margins are 2,411,764,604 (fast) and 2,411,764,605 (signed), both in `35X` at `011`. Each comparison contradicts the nonpositive bound required of a cover. Geometry `553T` uses the weights of `555T` with its own fees and test masses.

The word survives deletion of a redundant 210. Thus 210 is necessary and has a private point. Its odd residue cannot be in the progression covered by 6. The four restrictions on residues follow by divisibility.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
