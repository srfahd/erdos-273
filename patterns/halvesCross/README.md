# Putting 280 on the half of 28 with one witness quarter in each half

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the six parity tests](../parityCross/README.md#conditional-theorem). Thus $A$ consists of one quarter from each half and $B$ contains all four quarters in orientation `101` or `111`.

**The class at 280 lies in the half of 28. If 420 lies in $R_0$, it too lies in the half of 28.**

## Proof

Use [the six resulting parities](../parityCross/README.md) and the same two representatives `01` and `03` for $A$. For each orientation and representative make the following three comparisons.

* In `q1` and `q3` put 280 in quarter $i=1,3$ respectively, requiring transformed residue $2i$ modulo 8. In both regions mark this additional cell at 7 for $q\bmod4=i$.
* In `r01` put 420 in the progression of 30 on the half opposite to 28, at transformed residue 6 modulo 12. Mark this additional cell at 7 on odd $q$ of region 0.

Use [the lengths and support calculations of the preceding tests](../parityCross/README.md#proof) with $s=1$ for `q1` in `111` and $s=0$ in every other case. Thus only those two `q1` comparisons use [250 odd and 330 and 378 in region 1](../placeCross/README.md). In these comparisons 330 is marked at 11 in region 1, with the column of 378 counted in the same ternary ninth as the other active marks before sorting. Take separate extrema over placements of 378 inside and outside the third of 126.

Use [the comparison with one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), marking 70 throughout and also 210 in region 1, with grouping there when $2\gamma_7/7\le1$. For the high and pure bounds and for the mixed saving, increase $n=1+z$ by one on the indicated support of the additional mark. The number of individual columns and marks together is at most six. For example in `q1` in region 1 the additional mark occurs only on the half without 28. On the other half there may be four individual columns but just two marks. No digit relation of either 280 or 420 to 70 is needed, including on fibres locally modified to omit 150. All twelve positive margins contradict the tested placements.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 1,665 tests, including 514 grouped tests. No mixed credit is needed. The smallest floors in units of $10^{-15}$ occur at `101-03-q1` and are 2189378599 in [fast](fast.txt) and 2189378600 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 377,664 projected residues, 170 physical profiles and 491 rank profiles. It checks all possible ninths of 378 where used.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
