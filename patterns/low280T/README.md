# Locating the half of 280 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate the half of 112](../low112T/README.md#conditional-theorem). In particular we are in `555T` with orientation `111`, 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and witness sets `023` and `0123` respectively.

**If 270 lies in $R_0$, the residue of 280 agrees with that of 28 modulo 4 and differs from those of 28 and 42 modulo 7. If 280 shares the digit of 70 and 210 at 5, its residue modulo 7 differs from both of theirs.**

## Proof

Use [odd 280](../even280T/README.md). Suppose 280 lies in quarter $s=1$ or 3. By [the placement of 112](../low112T/README.md) we may put 112 on eighth 0 by interchanging quarters 0 and 2 and the children of quarter 0, preserving both witness sets. Now take **all four** quarters $r$ of 88. The tag is $rs$. In transformed coordinates use residue 0 modulo 16 at 112 and residues $2r$ and $2s$ modulo 8 at 88 and 280 respectively.

Keep [the comparison of the half of 112](../low112T/README.md#proof), including the use of only parity at 420. Add one to $11c$ on quarter $r$ in both regions. Count 112 at 7 on eighth 0 of both regions, omitting this contribution where four other compulsory singletons at 7 are already counted, as [before](../moreLeftT/README.md#physical-changes). In region 1 mark 280 on quarter $s$ at 7, after 70 and 210. Thus $7b\le3$ where the extra mark is used. Use only its mixed price in region 0. The [smaller pure coefficient and zero measure](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) apply unchanged. All eight margins are positive.

Now take a [second-test witness](../liftR1/README.md#two-tests-on-the-same-grid) in the quarter of 280. It exists since the second witness set is full. As in [the other region choice for 270](../half280T/README.md#simultaneous-ninths), the single cell of 280 there must have a private point. It cannot be in either of the active columns of 28 and 42. If 280 shares the row of 70 and 210, then its column must differ from both of theirs.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 819 regional tests including 190 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `21` and is 1606876220 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 251,776 projected residues, physical and rank profiles, mixed support lengths and grouped prices.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
