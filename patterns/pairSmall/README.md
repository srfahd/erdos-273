# A placement alternative for 126, 280 and 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 lies in $R_1$.

**At least two of the following three statements hold.**

* The class at 126 occurs in $R_1$.
* The class at 280 occurs with odd residue.
* The class at 420 occurs with odd residue.

If one statement fails, each of the two remaining classes has a private point. In particular, if 126 is absent or outside $R_1$, then **both 280 and 420 are odd and have private points**. No relation between the digits of 70 and 210 is assumed.

## Proof

Use the [two individual targets](../tryR0/README.md#calculation) with the physical lengths there. The eight orientations $s,h,p$ of 40, 60 and 100 relative to 28 are as in [the comparison for 210](../even210/README.md#physical-lengths). Charge 70 in both large regions regardless of where it has private points. In region 1 mark 210 as a second individual target at 7. Use the [separate events](../twoWeak/README.md#two-ordinary-targets) with ordinary mixed prices, without extra mixed or overlap credit. Leave 198, 250, 270, 330, 396 and all other unrestricted labels free.

The only change to the comparison is the support of a pair of labels. We test every failure of two statements. A small destination means any odd projected residue in the transformed coordinates, equivalent to even parity originally. A missing class may be charged at a nominal small destination. For 126 outside $R_1$ allow every projected residue except 4 modulo 6. The respective projected moduli for 126, 280 and 420 are 18, 8 and 12.

| Suffix | 126 | 280 | 420 |
|---|---|---|---|
| B | free | small | small |
| R | outside $R_1$ | free | small |
| U | outside $R_1$ | small | free |

In each case add all weighted prices for one projected address before maximizing over the available addresses. The three pairs cover every failure of the stated alternative. The [verifier](check.py) gives positive margins in every case, contradicting the nonpositive bound required of a cover.

Deleting any redundant class among these three leaves the frame, word, geometry and locations of 150 and 210 unchanged. In a pair with one failed statement this proves that the other class must have a private point. More generally, for each pair at least one integer is covered only by members of that pair, since otherwise both could be deleted. This last assertion permits a point covered by both members together.

## Verification

The 24 comparisons use 1,854 regional tests. Both integer methods give their smallest normalized floors at orientation `111` in each column of cases. The scale is $10^{15}$.

| Suffix | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|
| B | 1638945280 | 1638945281 |
| R | 10992068067 | 10992068068 |
| U | 16879624452 | 16879624453 |

The weights came from a finite linear program seeded with earlier tests and refined with mixed orders from fractional placements. The hardest comparison, `111B`, used additional starting tests obtained by temporarily fixing 126 in $R_1$. Its final verification allows every location of 126. The [audit](audit.txt) checks the case split, projected supports, regional prices of pure labels and physical factors.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
