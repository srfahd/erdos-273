# Locating 336 and 462 when both sets of witnesses are 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for four odd classes](../powerPair/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and both sets of witnessing quarters are `012`.

**The classes at 336 and 462 lie in $R_1$.**

## Proof

Use [the placement of 270](../power270/README.md#conditional-theorem) and [the four further odd classes](../powerOdd/README.md#conditional-theorem). In particular 336 and 462 each lie in $R_0$ or $R_1$. Suppose that one of these two classes lies in $R_0$. Test each possibility separately. Use the same projected address restrictions as in [the proof at 270](../power270/README.md#proof) with two changes. Require residue 0 modulo 6 in transformed coordinates for both 270 and the selected label. The other label retains the choice of regions. As before keep all quarters and halves of 280 and 420 unrestricted.

Normalize 270 to ninth zero of region 0, independently of the third of 126 in region 1. Use the [same physical bounds](../powerThree/README.md#proof) with $r=4$, adding $1/5$ to $a$ on ninth zero of region 0. The contribution counts with multiplicity even on fibres where the row can be reassigned. Apply the [same one-ninth compression](../power270/README.md#proof), now with the exceptional ninth in region 0.

Use only the [singleton excess](../rows180/README.md#the-physical-lengths) of the physical lengths above one. The two affected cells are in `111` only, at binary eighths 1 and 5 in ninth zero of region 0. In both of these cells the lift of 150 is retained. The lengths from 10, 30, 40, 60 and 270 total one, and 100, 150 and 250 account for the excess $88/1000$. The cells have measure $1/432$ each. Charge this excess once per covering test containing the corresponding cell, divided by one minus the cap at 5. No other credit enters. The four margins are positive, excluding the proposed positions.

## Verification

The [verifier](check.py) uses 417 regional tests in four comparisons, including 11 strip averages. The [audit](audit.txt) checks 125,888 projected addresses, the mask lengths, the excess correction and 160 physical profiles. The minimum normalized floor is 31878908138 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic at `101-012-012-462`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
