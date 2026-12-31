# Locating 240, 396 and 400 on the small-240 branch

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 240 has even residue or is absent.

**The class at 240 occurs in transformed region 5, the class at 396 lies in $R_1$ and the class at 400 has odd residue. Each has a private point.**

## Proof

Use [the sixteen prefixes and four compulsory locations](../small240X/README.md). Extend stage B of that comparison to every prefix. Keep all physical counts, clipped prices, singleton credits, the mark of 330 and the rectangle of 462. In every price maximum restrict 336 to transformed residue 4 modulo 12. This is the location on the half of 28 in $R_1$. Keep 198, 336 and 378 unmarked. No further restriction on the price maxima is used before computing the following differences.

Use the [simultaneous inequality](../fiveFV/README.md#one-inequality) with three requirements on transformed addresses. For 240 the initial maximum is already over odd transformed residues.

| Suffix | Label | Required residue |
|---|---:|---|
| H | 240 | 5 modulo 6 |
| J | 396 | 4 modulo 6 |
| K | 400 | 0 modulo 2 |

For each label subtract the maximum over violations from the initial maximum. Absence also satisfies the upper bound over violations since their prices are nonnegative. Use the minimum of the three differences in a comparison with suffix T and the minimum of H and K for suffix P. In each comparison any violation in the indicated subset improves the base bound by at least that minimum. All resulting margins are positive.

The fourteen lists are indexed by the following rule. Use the B list also for C and the D list also for F, recalculating prices and physical counts.

| Prefix | Suffixes |
|---|---|
| `0BL0`, `0BL2`, `1BL0`, `1DL0` | T |
| `0DL2`, `3BL0` | P, J |
| `0DL0`, `3DL0` | H, J, K |

Every prefix thus satisfies all three requirements. Removing a redundant class at any tested label would preserve the hypotheses, including the disjunction for 240. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) in 28 comparisons with 3,528 regional tests per mode. It rounds the base, credit and each difference separately down to units of $10^{-15}$ after normalization by total regional weight. The smallest final floor is 367578125 at `0DL2P` in [fast mode](fast.txt) and [signed mode](signed.txt).

The [audit](audit.py) checks [881,216 projected addresses and 69,840 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [33,088 prices on 64 distinct clipped tests](review.txt).

Reproduce [the four earlier locations](../small240X/README.md#verification) first. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
