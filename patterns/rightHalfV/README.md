# Five joint restrictions when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../batch111/README.md#conditional-theorem) in `0100100`, `555T`, orientation `111`. Suppose 270 is in the region $R_1$ of 42.

* **Both 112 and 280 agree with 28 modulo 4. If 420 lies in the region of 30, it agrees with 28 modulo 4 as well.**
* **396 and 462 occur in the region of 42 and have private points there.** Their digits at 11 differ from those of 22 and 66. The digit of 462 at 7 differs from that of 42. If 396 and 198 agree modulo 9 they differ modulo 11.

## Proof

Use [the placement of 198](../place198V/README.md) in region 1, [odd 112](../place112V/README.md) and [the common digit of 60](../finish100V/README.md). Take the seven choices of $A$ and the quarter of 88 from [the proof at 600](../right600V/README.md#proof). That proof puts 600 in one of the two regions.

The labels in a tag are $A$, the quarter of 88, and `6089` followed by the modulus under test. Use exactly the physical comparison `6089` in the cited proof for **every** domain. Thus we take joint extrema over the positions of 270 and 378 with 126 on third zero. We count neither 112 nor 198 physically. The comparison needs no marks at 280 or 420 and no physical contributions at 396, 462 or 600.

In the mixed prices start with the restrictions of `6089` with these changes. Require even transformed parity at 112, transformed residue 4 modulo 6 at 198, and either 0 or 4 modulo 6 at 600. In particular 280 has even transformed parity and 420 can take either half of either region.

### First list in each domain

Use one list of multipliers against **each** of the following restrictions in turn, with other positions as just described.

| Modulus | Transformed restriction |
|---|---|
|112|2 modulo 4|
|280|2 modulo 4|
|420|6 modulo 12|

The first two give the half opposite to 28. The last gives that half in region 0. For the search, one can require that the sum of fractions assigned to the three indicated sets be at least one. This includes any assignment violating at least one of the three conclusions. For the proof, maximize each full weighted cost separately under each restriction. The 21 strict margins prove the first assertion.

### Second list in each domain

Now use residue 0 modulo 4 at 112 and 280 and one of 0, 4 and 10 modulo 12 at 420. For each of 396 and 462 in turn, impose any residue except 4 modulo 6 at that modulus alone, including absence by a nominal exterior address. A search constraint on the sum of their fractions in region 1, at most one, gives a candidate list. Again the [verifier](check.py) checks the two maxima separately. All 14 margins are positive. Thus both classes occur in region 1.

Removing a redundant 396 or 462 would preserve the first witness set in region 0 and the position of 270, contradicting the same exclusions. This proves privacy. Both moduli are multiples of 22 and 66, and 462 is a multiple of 42. Agreement in the claimed digits would therefore give containment. Likewise $198$ divides $396$ and the parity already agrees, which proves the last assertion.

## Verification

The 14 [lists](weights.gz) give 35 comparisons with 3,105 regional tests counting repetitions, 869 grouped. The minimum floor in units of $10^{-15}$ occurs at `013-1-6089112` and equals 154,501,730 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) constructs all five restricted domains independently and applies [the same support and physical checks](../right600V/audit.py). See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
