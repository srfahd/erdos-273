# Locating 280 and 420 in orientation 111 with two and four witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Assume the sets of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) are $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$. In this orientation 40 meets quarter 1 and both 60 and 100 use the half opposite to that of 28.

**The classes at 112, 240, 280, 336 and 420 occur and are odd. The class at 280 lies in the half of 28. If 420 lies in $R_0$ it also lies in this half.** Each of 240, 336 and 420 lies in $R_0$ or $R_1$.

## Proof

Use [126 in region 1](../force126T/README.md). Since $A$ is smaller than four, [70 and 210 agree modulo 5](../allLeft/README.md). In region 0 use the failing choices of the first grid test to omit 150 on quarters 1 and 3. This leaves 150 on the half of 28, a binary interval of depth two. Keep all of region 1 unchanged, with the original common digit throughout. These are the [grouped comparisons with full second support](../fourTwo/README.md#retaining-the-common-digit-in-the-full-region).

First suppose one listed class is absent or even. Give a missing class a nominal even address. A class contained in the progression of 6 can first be deleted, preserving both witness sets. In [transformed coordinates](../routes389/README.md#proof) impose odd parity at the tested modulus.

For region $z=0,1$, binary eighth $q$ and ternary ninth $j$, using third zero for 126 in region 1, the compulsory lengths before marking are

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\text{ odd}]+40[z=0][q\text{ even}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

The last two terms at 5 are 60 and the shortened 150. Mark 70 at 7, and also 210 in region 1. Group the pair in region 1 when $2\gamma_7/7\le1$, using ordinary prices otherwise. There is no mark at 11. Use the [enlarged event bounds](../six/events.md) and [binary and ternary compression](../octQ0/README.md#tests-at-depth-four). The five `even` comparisons are positive.

Retain the five resulting parity restrictions for the next three tests. In `q1` and `q3` put 280 at quarter $i=1,3$ respectively, requiring residue $2i$ modulo 8 in transformed coordinates. Mark 280 as an additional target at 7 when $q\bmod4=i$ in both regions. In `r01` put 420 in region 0 on the opposite half to 28, at transformed residue 6 modulo 12. Mark 420 in region 0 for odd $q$. Only one extra target is used in each comparison. As in [the corresponding estimates for 101](../halves02/README.md), no digit relation between the extra mark and the common pair is needed. The number of individual columns and marks together is at most six. All three margins are positive, proving the half restrictions.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 1,156 regional tests, including 354 grouped tests. No mixed credit is needed. The smallest final floors in units of $10^{-15}$ occur at `q3` and are 987566701 in [fast](fast.txt) and 987566702 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 251,776 projected residues, 61 physical profiles and 288 rank profiles.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
