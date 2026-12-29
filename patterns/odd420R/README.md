# An odd class at 420 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. **If 210 lies in $R_0$, the class at 420 is odd and has a private point.** It lies in $R_0$ or $R_1$ and is disjoint from both 70 and 210. This holds in all [35 geometries](../loss0100/README.md#geometry).

## Proof

Use [the placement of 126 and 150](../jointR0/README.md) in $R_1,R_0$ respectively, and [the common digit of 70 and 210](../unionGrid/README.md) at 5. Suppose 420 is absent or even. Allow its projected residue to be any odd residue in the transformed coordinates. If absent choose an arbitrary small-region address. Leave 180, 198, 250, 270, 280, 330, 336 and 396 unrestricted.

Use [the physical lengths](../unionR0/README.md#proof) with the orientation $s,h,p$ of 40, 60 and 100 relative to 28, the binary eighth $q$, ternary ninth $j$ and large region $z$.

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\bmod2=p]+200[q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

At every binary and ternary position in a large region the number of compulsory targets on the common digit is $g=2-z$. Both 70 and 210 are charged throughout region 0. Only 70 is present in region 1. Apply [the enlarged event calculation](../six/events.md) with no further marked targets. Its region parameter only sets the target count in this calculation, so use $1-z$ there. In particular with $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$ take

```math
J=w_1(a)\big(H_7(b+g/7)-H_7(b)\big).
```

The pure coefficient is $(UV-J)W$. At joint rank zero of 5 and 7 use $\max(0,(U-v_5)(V-v_7)-J)$ before the factor at 11. Keep separate discounts at the other ranks and if a reference width vanishes. The inequality $7b+g\le4$ holds everywhere.

For mixed prices use [grouping](../group420/README.md#grouping-the-targets) in region 0 exactly when $2v_7\le1$. Use ordinary prices otherwise. For the [intersection credit](../six/events.md#mixed-intersection-term) the extra contribution inside the factor at 11 is $J$ except for ordinary prices with $g=2$. In that case add

```math
(w_2(a)-w_1(a))\big(H_7(b+1/7)-H_7(b)\big)
```

to $J$ for this credit alone. No overlap correction enters.

Apply [binary compression](../octQ0/README.md#tests-at-depth-four) and [the ternary bounds after deletion](../lostRest/README.md#local-inequalities). Place 126 on the first third of region 1 in the physical bounds, keeping its whole allowed support for mixed prices. Use the actual number of removed rows, combining prices before choosing a location for each label. For the mixed credit use the smallest possible sum over retained rows.

Every comparison gives a positive margin, contradicting the necessary nonpositive inequality. Deleting a redundant 420 preserves all hypotheses, so a private point is necessary. It cannot be in the progression covered by 6. Intersecting 70 or 210 would imply containment by divisibility.

## Verification

The [verifier](check.py) checks 280 comparisons in two arithmetic modes. Of the 14,692 tests per mode, 2,694 use grouping. The minimum normalized floor in both modes is 2,379,776,457 units of $10^{-15}$ in `1S-111`. The [audit](audit.txt) tests the projection rules and reconstructs physical lengths, prices of pure labels and sorted bounds for each rank from the literal row lists. Each compressed file holds eight sets of weights.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled. Optionally append `--paired` to the verifier command after building [the grouped price accelerator](../pairedFast/README.md).

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
