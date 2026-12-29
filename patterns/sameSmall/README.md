# Forcing 250 and 270 when 126 misses the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$, 126 is absent or outside $R_1$, and the residues of 70 and 210 agree modulo 5.

**The class at 250 has odd residue and the class at 270 lies in $R_0$. Both have private points.** In particular their digits at 5 differ from that of 10, and the digit of 270 also differs from that of 30.

## Cases

By [the placement alternative](../pairSmall/README.md#conditional-theorem), 280 and 420 are odd and have private points. In particular 420 cannot be in the progression covered by 6. In the [transformed coordinates](../routes389/README.md#proof) impose even parity on 280 and residues 0 or 4 modulo 6 on 420. Require 150 at 0, 210 at 4 and 126 away from 4 modulo 6. Keep these supports in every comparison.

An absent label may be charged on the small parity, which is even in the original coordinates and odd in the transformed ones. A 270 in the progression covered by 6 can first be deleted. Three cases then cover every failure of the conclusion about locations.

| Suffix | 250 | 270 |
|---|---|---|
| X | small | free |
| S | odd originally | small |
| Z | odd originally | in $R_1$ |

In Z relabel ternary branches within $R_1$ so that 270 uses ninth $j=0$. No other detailed ternary address in this progression is required in the physical lengths. The mixed calculation still maximizes over all residues of 270 at 4 modulo 6. Combine all contributions at each projected address before maximizing.

## Comparison

With the [orientation bits](../even210/README.md#physical-lengths) $s,h,p$ of 40, 60 and 100 relative to 28, region $z=0,1$, binary eighth $q$ and ternary ninth $j$, the individual lengths at 5, 7 and 11 before marking targets satisfy the following lower bounds.

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\bmod2=p]+200[q\bmod4=s]+200[z=0][q\bmod2=h]\\[1pt]
      &\quad+8[\text{S or Z}]+200[\text{Z}][z=1][j=0],\\[1pt]
7b &=[q\text{ even}]+z, \qquad 11c=1+z .
\end{aligned}
```

The terms in $a$ come from 10, the pair 30 and 150, then 100, 40, 60, 250 and 270 in order. The terms in $b,c$ are from 28 and 42, and from 22 and 66. Charge 70 throughout both large regions and 210 throughout region 1. Their common digit at 5 carries two distinct targets at 7 there by [necessity of 210](../even210/README.md#conditional-theorem).

Use [the enlarged event argument](../six/events.md#high-and-pure-bounds) with $g=1+z$ targets on this digit and no other marked targets. In its notation set

```math
U=1-H_5(a),\quad V=1-H_7(b),\quad W=1-H_{11}(c),\quad
J=w_1(a)\big(H_7(b+g/7)-H_7(b)\big).
```

Use $(UV-J)W$ for pure charges. For high charges at joint rank zero of 5 and 7 use $\max(0,(U-v_5)(V-v_7)-J)$ before the factor at 11. Use separate discounts at positive ranks of either prime or if a reference width vanishes. Use [grouped mixed prices](../group420/README.md#grouping-the-targets) in region 1 when $2v_7\le1$, and ordinary prices otherwise. No extra mixed intersection or overlap credit is taken.

Use [compression through depth four](../octQ0/README.md#tests-at-depth-four) and [the binary increment comparison](../quarter70/README.md#weighted-comparisons). Retain the ternary rank averages in Z, since one ninth has an extra contribution in region 1. No rows are removed from the large regions. The positive margins contradict the nonpositive comparison required for a cover. Deleting a redundant 250 or 270 preserves the hypotheses, so each has a private point. The assertions about digits follow by divisibility.

## Verification

The [verifier](check.py) uses 2,026 regional tests in 24 comparisons, including 678 tests with grouped prices. The [audit](audit.txt) checks the projected supports, regional prices of pure labels and the physical factors for all 619 profiles. The smallest normalized floors in units of $10^{-15}$ are as follows.

| Suffix | Orientation | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---|---:|---:|
| X | 111 | 8424844936 | 8424844937 |
| S | 111 | 77468405761 | 77468405761 |
| Z | 010 | 464241047 | 464241048 |

The finite linear programs started with tests from the placement comparisons and added mixed orders obtained from fractional placements. Verification uses only the integer weights.

Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [grouped accelerator](../pairedFast/README.md). Omit `--paired` to evaluate grouped prices in Python. In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
