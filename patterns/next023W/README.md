# Parity of 280 and one forbidden half of 420 in 101-023-0123

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 250](../initial023W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The classes of 150 and 210 lie with 30 and 42 in $R_0$ and $R_1$ modulo 6 respectively. Assume the [witness sets](../liftR1/README.md#two-tests-on-the-same-grid) are $A=\lbrace0,2,3\rbrace$, $B=\lbrace0,1,2,3\rbrace$.

**The class of 280 occurs with odd residue. In the progression of 30 the class of 420 cannot be on the half of 40.** The possibilities for 420 are therefore the half of 28 in $R_0$ or either half in $R_1$.

## Proof

Use [odd 420](../try023/README.md#conditional-theorem) and [the placements of 270 and 250](../initial023W/README.md). In the [transformed coordinates](../routes389/README.md#proof) impose address 0 modulo 2 for 250 and addresses 0 or 4 modulo 6 for 270. Take the quarter of 88 to be 0, 1 or 3 as before. In each quarter run two separate comparisons.

* `E280` tests 280 absent or even by taking odd transformed parity there. Keep both regions and both halves for 420.
* `H420` tests 420 in $R_0$ on the half of 40, transformed residue 6 modulo 12. Leave 280 unrestricted.

Use [the physical counts and support of 150](../try023/README.md#proof) with the middle orientation bit zero. Add 8 to $1000a$ on every fibre in both regions, since the low factor of 250 is 125. Neither comparison needs a physical count for 270. In `H420` only, add one further mark at 7 on the odd binary eighths of region 0. Use the [joint bound](../halves02/README.md#one-pair-and-additional-marks), keeping the pair of 70 and 210 in region 1 when the price permits it. The additional mark at 7 in region 0 is not grouped. In both tests the same quarter of 88 enters the physical counts and mixed addresses. All six margins are positive, proving both exclusions.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) with 699 regional tests per mode, 193 grouped. The minimum floor in units of $10^{-15}$ occurs at `E2800` and is 71644403709 in [fast mode](fast.txt) and 71644403710 in [signed mode](signed.txt). The [audit](audit.py) checks [188,832 projected residues, 95 physical profiles, 190 rank profiles and 64,108 split prices](audit.txt) as well as direct integration at both observed grouping depths. Use [the same external files and evaluators](../initial023W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
