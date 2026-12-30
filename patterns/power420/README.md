# Locating 420 when both sets of witnesses are 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for four odd classes](../powerPair/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 lies in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and both sets of witnessing quarters are `012`.

**The class at 420 lies in $R_1$.** No digit condition on 70, 210, 280 or 420 is assumed.

## Proof

By [the odd placement](../powerPair/README.md), 420 lies in one of $R_0,R_1$. Suppose it is in $R_0$. Use [the previous restrictions](../powerMore/README.md#conditional-theorem) and their prerequisites. In transformed coordinates put 126, 198, 330, 336, 378, 396 and 462 in region 1, keep 112, 250 and 280 on the large parity, put 240 in one of the two large regions, and 270 and 420 in region 0. Keep 280 free on the large parity throughout. Normalize 126 to third zero of region 1 and 270 to ninth zero of region 0. Use the [two shortened supports](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for 150 and 210. In quarter 3 of their respective regions use the local replacements, keeping the other supports.

The last six digits of a tag are $d,s,x,y,w,j_0$, the half of 420, the quarter of 88, the eighths of 112 and 336, and the half and third of 396. The sentinel 9 leaves that coordinate free. Impose all displayed binary coordinates on the projected addresses. Use the third of 396 only for physical lengths. The following tree exhausts the possibilities.

* For $d=1$ no other coordinates are required. For $d=0$ take $s=0,1,3$ since the exchange of quarters 0 and 2 preserves the quarter of 40, all the fixed halves and both sets of witnesses.
* Only $s=3$ needs a further split. Take $x=0,1,3$ by the same exchange and the independent swaps of the two eighths in each quarter.
* Only $x=0$ in `101` needs the eighth of 336. Use $y=0,1,2,3,4$, since siblings remain interchangeable outside quarter 0.
* For $y=2,4$ specify the half of 396. For $w=1$ distinguish agreement with the third of 126 from disagreement. Exchanging the other two thirds in region 1 gives representatives $j_0=0,1$.

## Physical bounds

Use region $z$, binary eighth $q$, ternary ninth $j$ and middle orientation bit $h$. Count the individual conditions with multiplicity as in [the placement of 270](../powerMore/README.md#proof). The physical lengths before the marked events are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\ne3]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=x]+z(1+[3\mid j]+[q=y]),\\[1pt]
11c&=1+z+[q\bmod4=s]+z[q\bmod2=w][j\bmod3=j_0].
\end{aligned}
```

Apply the [three-event comparison](../six/events.md) with $g=1$ on both regions. The sole first target at 7 is 70. The additional target at 7 is 420 in region 0 on its half and 210 in region 1 on its retained support. The target at 11 is 330 in region 1. Thus

```math
p=[z=0][q\bmod2=d]+[z=1][q\bmod4\ne3],\qquad r=z .
```

These marks require only the presence of the indicated conditions. If a digit moves in a local replacement, the ordinary estimates apply to its new position. No two targets are grouped. In particular $7b\le5$ and $11c+r\le5$, and the high and pure bounds truncate the two increments at 7 as in the comparison. Use the physical mixed intersection credit with ordinary prices when $7b+p\le5$ and omit it elsewhere. Add [singleton excess](../powerMore/README.md#proof) in `111` as before. Both credits are applied to the full physical list before sorting and averaging.

Apply the [one-ninth rule](../power270/README.md#proof) and the [binary average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) to the original mixed upper price. For high charges take the maximum for the inner ternary ranks and the mean of the six smallest entries for the outer rank. For pure charges take the maximum or the full mean according to depth. The twenty comparisons all give positive margins, excluding $R_0$.

## Verification

The [verifier](check.py) uses 1,945 regional tests in twenty comparisons, including five binary averages. The [audit](audit.txt) enumerates 6,144 placements, checks 629,440 projected residues and recomputes 668 physical profiles by interval integration and complementary events. The minimum normalized floors are 383196359 in [fast](fast.txt) and 383196360 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-012-012-030999`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
