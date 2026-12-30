# Three necessary placements when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../even280T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively.

**If 270 lies in $R_1$, then 250 occurs with odd residue and 198 and 330 occur in $R_1$. Each of 270, 198 and 330 has a private point.**

## Proof

Use [odd 280](../even280T/README.md) and [the half restriction on 420](../half420T/README.md). Write $r$ for the quarter of 88 and $vh$ for the region and half of 420. As before we may interchange quarters 0 and 2, transporting the finer addresses with them. Use all nine pairs with $r=0,1,3$ and $vh=00,10,11$. In transformed coordinates use $2r$ modulo 8 at 88, $4v$ modulo 6 and $2h$ modulo 4 at 420, even parity at 280 and 4 modulo 6 at 270.

For each pair make three **separate** comparisons. The final field in the label specifies the hypothesis being tested.

* `250` tests absence or even parity of 250, using odd transformed parity.
* `330` tests absence of 330 or transformed residue other than 4 modulo 6.
* `198` tests absence of 198 or transformed residue other than 4 modulo 6.

An absent class can be assigned a nominal even address. No comparison assumes either of the other two conclusions.

Use [the physical comparison at 280](../even280T/README.md#proof) with the same supports, including the omission of 150 on quarter 1 of region 0. Keep the mark for 420 where active. Leave 280 without a physical mark. Normalize 126 to third zero of region 1. Put 270 in ninth $k$ of that region and add $200[z=1][j=k]$ to $1000a$ on ternary ninth $j$ before the marked bounds and sorting. In the mixed prices only the region of 270 is prescribed.

The [one-ninth rule](../row270/README.md#one-ternary-row-in-nine) gives the same sorted bands at 5 for every $k$, since the other compulsory lengths at 5 are independent of $j$. For high and pure bounds retain the dependence between 270 and 126 on each fibre. No other physical contribution varies within a third. The program takes separate upper bounds over $k=0,1,2$ for the high and pure coefficients and a lower bound for the intersection saving. The audit repeats the calculation over all nine ninths. All 27 base floors are positive even without the saving.

For the private points, suppose one of the three classes at 270, 198 and 330 could be deleted while preserving coverage. Its deletion does not affect the first witness set since it is absent from region 0. The second set stays full. Indeed deleting 270 reduces the available row count and deleting either of the other two can only enlarge the set of grid points to cover. In each case [the second test](../liftR1/README.md#two-tests-on-the-same-grid) remains true on every old witness, using the original fine fibres. Thus [the necessity of 270](../even270T/README.md) rules out deletion of 270, and the comparisons just proved rule out deletion of 198 or 330.

Consequently 270 and 330 each differ from 10 modulo 5. Both 198 and 330 differ from each of 22 and 66 modulo 11. Equality in any of these statements would put one of the three classes inside another, using parity and the common progression of 42 and 66.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 3,116 regional tests, including 789 grouped tests. The smallest base floor in units of $10^{-15}$ is 1475538724 at `0-00-198` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 849,744 projected residues, physical and rank profiles, mixed support lengths, averaged requests and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
