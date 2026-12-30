# Locating 270 when both sets of witnesses are 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for four odd classes](../powerPair/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and both sets of witnessing quarters are `012`.

**The class at 270 lies in $R_0$.**

## Proof

By [the four odd classes](../powerPair/README.md), 270 lies in $R_0$ or $R_1$. Suppose it lies in $R_1$. Use [four further odd classes](../powerOdd/README.md) with the same compulsory locations as in that proof. Additionally put 112 on the large parity, 240, 336 and 462 in one of the two large regions each and 270 in region 1. Keep all quarters and halves of 280 and 420 unrestricted.

Normalize 126 to third zero of region 1. If 270 is in that third normalize its ninth to $i=0$ and otherwise to $i=1$. These exhaust the possibilities by permutation of the other thirds and of the ninths within each third. No further ternary placement is needed. The price maximization retains the region of 270 and forgets its ninth.

Use the [same physical bounds](../powerThree/README.md#proof) with $r=4$, adding $1/5$ to $a$ on ninth $i$ of region 1. The row of 270 counts with multiplicity even on fibres where it may be moved by the second test. Compress the resulting discount at 5 with the [one-ninth rule](../row270/README.md#one-ternary-row-in-nine). For the mixed prices, the interval with the extra row of 270 increases the sorted discounts in one ninth only. Hence this exceptional value enters one of the six outer ninths and the inner three ninths retain the ordinary value. All mandatory marks are unchanged. Apply the [strip average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for each whole-region test as before. No overlap correction or extra mixed credit enters.

The margins in both cases in each orientation are positive, contradicting coverage. This proves the claimed placement.

## Verification

The [verifier](check.py) uses 429 regional tests in four comparisons, including two strip averages. The [audit](audit.txt) checks 125,888 projected addresses, the mask lengths and 170 physical profiles. The minimum normalized floors are 7758095033 in [fast](fast.txt) and 7758095034 in [signed](signed.txt) arithmetic in units of $10^{-15}$ at `111-012-012-0`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
