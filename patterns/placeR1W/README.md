# Three placements when 270 lies with 42 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 198](../place198W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T`, orientation `101`, 150 with 30 in $R_0$, 210 with 42 in $R_1$, and the two witness sets are `023` and `0123` respectively. Suppose also that 270 lies in $R_1$.

**Both 112 and 240 occur with odd residues, and 378 lies in $R_1$ with a private point.**

## Proof

Use [the placement of 198](../place198W/README.md) and its cited hypotheses. Keep odd 250 and 280, both regions for 420, and 126, 198, 270 and 330 in region 1. Run three exclusions.

1. Test 112 absent or even, leaving 240 and 378 free.
2. Test 240 absent or even, leaving 112 and 378 free.
3. Use odd 112 and 240 and test 378 absent or outside $R_1$.

In each case an absent label may have a nominal address on the small parity. The tag starts with the label being tested, followed by the normalized quarter 0, 1 or 3 of 88. In each quarter use B and C for 270 on ninth 0 and ninth 1 of region 1 respectively. This distinguishes the third of 126 from the other two thirds. There is no prescribed third for 198. Thus the same two choices suffice for each quarter.

Apply the [physical calculation with the mark of 330](../place198W/README.md#proof) in B and C for all three quarters. The region of 198 is used only in mixed prices. No physical mark is needed for 112, 240 or 378. The same list can be used for B and C by recomputing the physical coefficients and prices. All eighteen margins are positive. As in [the proof at 330](../other023W/README.md#proof), deleting a redundant 378 in $R_1$ preserves the first witness set and hence forces the second to be full, giving a contradiction.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,716 regional tests per mode, 444 grouped. The least margin at scale $10^{-15}$ occurs at `3783B` and is 80494177222 in [fast mode](fast.txt) and 80494177223 in [signed mode](signed.txt). The [audit](audit.py) checks [566,496 projected residues, 121 physical profiles, 570 rank profiles and 53,251 split prices](audit.txt) together with direct integration at both observed grouping depths. Use [the same external files and evaluators](../initial023W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
