# Locating the half of 112 with a single comparison

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used at 378 and 396](../moreLeftT/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**If 270 lies in $R_0$, the residue of 112 agrees with that of 28 modulo 4 and differs from it modulo 7. The class at 112 has a private point.**

## Proof

Use [odd 112](../left112T/README.md) and [the placements of 240, 378 and 396](../moreLeftT/README.md). Suppose 112 lies on the half opposite 28, so in transformed coordinates its residue is 2 modulo 4. In the mixed prices use only parity for 88, 240, 250, 280 and 420 and region 1 at 126, 198, 330, 378 and 396.

Keep [the physical comparison at 112](../left112T/README.md#proof), omitting the compulsory singleton contribution of 88 and the mark for 420. Thus mark only 70 at 7 in region 0, and 70 and 210 at 7 and 330 at 11 in region 1. Add 378 at 7 on its ninth in region 1. Ignore the physical restrictions of 198 and 396. Take the [usual extrema](../left198T/README.md#proof) over the possible ninths of 378. As 270 lies in region 0, in region 1 no other physical count varies inside a third. The strictly positive margin forces 112 onto the half of 28.

For privacy suppose 112 could be removed. Its deletion cannot change the first test on quarter 1 since that quarter lies on the other half. Every previous witness is preserved since the number of available columns cannot increase. Thus the original witnesses still give sets `023` and `0123`, contradicting [the necessity of 112](../left112T/README.md). If 112 also agreed with 28 at 7 the class at 28 would already cover that at 112, contrary to privacy.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 97 regional tests including 22 grouped tests. The certified margin in units of $10^{-15}$ is 4672778851 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 31,472 projected residues, physical and rank profiles, mixed support lengths and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
