# The class at 270 follows 30 when 150 has witnesses only on the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the six placements](../place02/README.md#conditional-theorem). In particular the geometry is `555T`, the orientation is `101`, 150 is in $R_0$ and 210 in $R_1$. The sets of witnessing quarters are $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**The class at 270 lies in the progression $R_0$ of 30 modulo 6.**

## Proof

By [the first four comparisons](../place02/README.md#proof), 250 is odd, 270 lies in one of $R_0,R_1$ and 330 lies in $R_1$. Only these three conclusions are needed. Suppose 270 lies in $R_1$. Require its transformed address to be 4 modulo 6.

As before normalize the third of 126 in region 1 to zero. If 270 lies in that third, put it in ninth $i=0$. Otherwise put it in ninth $i=1$. The other two thirds and the ninths within each third can be permuted. No other physical placement distinguishes these ternary addresses. The mixed prices retain just the regions at 3 for these labels.

Use the second-step [lengths, marks and compression](../place02/README.md#proof), adding $1/5$ to $a$ precisely when $z=1$ and $j=i$. This is a type 5 row from 270. It lies in region 1 where 70 and 210 share a digit at 5 and both occur throughout. Keep their grouped comparison under the same cap condition. The [one-ninth rule](../row270/README.md#one-ternary-row-in-nine) puts the exceptional discount at 5 in the outer ternary strip, averaged with the five ordinary ninths in that strip. In the high and pure bounds count both the third of 126 and the ninth of 270 on the same physical grid before sorting. The two positive margins contradict coverage for both possible placements, proving the theorem.

## Verification

The [verifier](check.py) uses the integer weights for [coincident thirds](ninth-0.gz) and [distinct thirds](ninth-1.gz). Of 291 regional tests, 82 use grouped prices. Both mixed credit floors are zero. The minimum floor, in units of $10^{-15}$, is 59292513682 in [fast](fast.txt) and 59292513683 in [signed](signed.txt) arithmetic for `ninth-0`.

The [audit](audit.txt) checks all nine possible positions of 270, 62,944 projected residues, 91 rank profiles and 77 physical profiles. Direct prefix integration checks 1,551 grouped prices, one request at each observed binary depth. Use [the same inputs and evaluators](../place02/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
