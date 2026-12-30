# A simultaneous restriction on 112 and 280 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the digit comparison](../finish100V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper. Suppose 270 lies in $R_0$.

**Both 112 and 280 occur, and both agree with 28 modulo 4.** In particular their quarters lie in $\lbrace0,2\rbrace$.

## Proof

Use the [seven domains](../batch111/README.md#seven-domains) of $A$ and the quarter of 88. Use cases D and F of [the comparison at 600](../low600V/README.md#proof) with the suffix `89` throughout. Drop its restriction at 600. Thus 270 lies on ninth zero in region 0 and either duplicates a row on quarter 1 (D) or has the digit of 100 and 150 (F). Impose no position of 198 or 600.

The [common digit at 5](../finish100V/README.md) is that of 60. Use exactly the [physical comparison](../low600V/README.md#physical-comparison) with the same retained lengths of 70 and 150, the same deletions on the ninth of 270 and no physical contributions at 112, 198, 280 or 600. Neither restriction below alters the profiles. In particular every ninth of 378 is included up to permutation within thirds of region 1.

For each of the fourteen domains and cases the [same list of tests and weights](weights.gz) yields two contradictions. The final field of the tag gives the label under test.

| Field | Restriction in transformed addresses | Other label |
|---|---|---|
|112|$r_{112}\not\equiv0\pmod4$|$r_{280}$ even|
|280|$r_{280}\equiv2\pmod4$|112 unrestricted|

This covers absence of 112 by a nominal exterior address with nonnegative price. By [oddness of 280](../place280V/README.md), 280 already occurs at an even transformed address.

For the search one may write $x_m$ for the fraction assigned to residue 0 modulo 4 at $m$. Every counterexample satisfies $x_{112}+x_{280}\le1$. This single linear constraint allows the search to propose one list for both failures. The [verifier](check.py) makes no use of these fractional variables. It maximizes each weighted price independently over the permitted residues under each of the two restrictions in the table. All 28 lower bounds are positive.

## Verification

The 14 lists contain 1,303 regional tests, 408 grouped, each checked twice. In units of $10^{-15}$ the minimum normalized floor is 548,674,192 at `012-3-F` for both failures in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 881,216 projected residues, physical profiles over all nine positions of 378, retained support lengths and grouped prefixes. It also checks that the two comparisons use identical lists.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
