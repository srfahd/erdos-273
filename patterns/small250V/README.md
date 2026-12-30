# Five compulsory placements if 250 is even or absent

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. Let $H$ be the half of 28. Suppose 250 has even residue or is absent.

**Then 270 occurs in one of the two progressions. The class at 112 lies on $H$, the class at 240 has odd residue, and both 330 and 378 lie in $R_1$. Each of these five classes has a private point.**

## Fifteen comparisons

The single-digit theorem forces 70 and 210 to use the digit of 60 modulo 5. Both 280 and 420 have odd residues. Use the [comparison with this common digit](../small280V/README.md#cases-and-individual-counts), with these two odd residues instead of the earlier trial addresses. Thus their transformed addresses are even. Neither contributes a mark here. Use the small address for 250, including in its absence. Keep the [clipping procedure](../small280V/README.md#clipping-on-quarter-1-of-region-0) on the quarter of 40 with residual width 120 thousandths.

Use quarters 0, 1 and 3 of 88 after interchanging 0 and 2 as necessary. For each, consider the five [cases X, B, C, D and F](../small280V/README.md#cases-and-individual-counts) for 270. End each tag in `S`. In X, 270 is absent, has even residue or has been discarded. Each of the three direct margins is positive. Consequently 270 occurs with odd residue and has a private point, since removing a redundant class would give the same contradiction. It cannot be covered by 6. In $R_0$ it also cannot use the digit of 10 or 30. This leaves B and C in $R_1$, and D and F in $R_0$.

For each of those twelve tags use [the simultaneous inequality](../fiveFV/README.md#one-inequality) to prove the following requirements in transformed coordinates.

| Label | Required residue |
|---:|---|
| 112 | 0 modulo 4 |
| 240 | 0 modulo 2 |
| 330 | 4 modulo 6 |
| 378 | 4 modulo 6 |

The gain of each requirement is the difference of the unrestricted maximum of the cumulative price and its maximum over the complementary residues. Add the least of the four gains to the base margin including the singleton credit. The resulting margins are all positive, so no requirement can fail. Every absence is included by using an address among the complementary residues, since all their prices are nonnegative. Removal of any redundant class would preserve the hypotheses. This proves the private-point assertions.

## Verification

The [verifier](check.py) uses [twelve integer lists](weights.gz) with the same list for B and C within each quarter, recomputing the physical coefficients. There are 1,808 tests with multiplicity. The smallest normalized floor is 2744323381 at `0XS` in [fast mode](fast.txt) and [signed mode](signed.txt), in units of $10^{-15}$. The X rows have no gain columns.

* The [physical audit](audit.py) checks [472,080 projected residues and 44,118 cells](audit.txt) with multiplicity.
* The [price check](review.py) performs [43,428 direct integrations](review.txt) on the clipped tests.
* The [separate replays](split.py) exclude [each individual violation](split.txt).

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review split
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
