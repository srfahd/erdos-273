# The two halves for 420 in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, that of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**If 420 lies in $R_0$, it shares the half of 28 and agrees with 270 modulo 5.**

## Proof

Use [the placement of 70 and 100](../end400W/README.md), [the quarter of 88](../match88W/README.md), and [the quarter of 240](../narrow240W/README.md). Denote by $G,J$ the distinct digits at 5 of 150 and 270. The class of 70 uses $J$. Make [the same normalization](../half280W/README.md#proof) with $x=2t$ on the large parity, 112 on eighth 0 and 240 on eighth 3. In $R_0$ put 270 on ninth 0. Keep 352 and 600 free. No address restriction on 280 beyond its large parity is needed.

First suppose 420 lies in $R_0$ on $K$, the half of 100. In tag `31` keep the two previous marks of 70 and 240, omitting 70 in ninth 0 where 270 covers it. Require $x\equiv6\bmod12$ for 420, with no change in its price. This comparison has positive margin.

Consequently 420 in $R_0$ must lie on $H$, the half of 28. By [its private point](../unionOdd/README.md), its digit differs from those of 10, 30 and 60, which cover their entire digits there. Thus it uses $G$ or $J$. Suppose it uses $G$. In tag `30` require $x\equiv0\bmod12$ for 420 and apply [the column substitution](../union280W/README.md#replacing-two-events-on-a-quarter) on all of $R_0\cap H$. At digit $G$ the new condition at 7 uses the residue of 420, and at all other digits that of 70. This preserves the union with 10, 30 and 60.

On $R_0\cap H$ add one individual at 7 and omit the mark of 70. In the mixed calculation give 420 the profile $(2,1,0,1,0)$ in prime order $2,3,5,7,11$. The remaining support of 70 on $R_0$ lies on $K$ outside ninth 0. Thus a test of the whole parity uses binary exponent 2 for 70. In tests contained in $K$ use the full test width. In those contained in $H$ move 70 to the end and set its price to zero. On every nonempty support the same ternary interpolation as before applies, using weights $5/6,1/6$ at exponents one and two. No changes are made in $R_1$. This second comparison also has positive margin.

## Verification

The [verifier](check.py) uses [two lists](weights.gz) with 158 regional tests per mode. The least margin in units of $10^{-15}$ occurs at `30`, with 129726367019 in [fast mode](fast.txt) and 129726367023 in [signed mode](signed.txt). The [audit](audit.py) checks [205,800 entries of the column substitution, 62,944 direction projections and 3,168 cells](audit.txt). The [direct integration](review.py) checks [9,306 mixed prices](review.txt). Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
