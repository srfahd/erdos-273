# The digit of 270 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the common digit F](../even250FV/README.md#conditional-theorem). This is the case of word `0100100`, geometry `555T` and orientation `111` with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and both 70 and 210 using the digit $F$ of 100 and 150 modulo 5. Suppose 270 lies in $R_0$.

Then **270 agrees with 40 modulo 5, 250 is present and odd with a private point, and 88 lies outside the quarter of 40**. There is no condition on 112, 180, 240, 280, 336, 352, 396 or 420.

## Proof

By [the previous comparison](../even250FV/README.md), 270 has a private point and avoids the digit $F$. It cannot use the digit of 10 or 30 because either would cover all its points in $R_0$. Thus 270 uses the digit of 40 or 60. Normalize [the same positions](../even250FV/README.md#cases) of 88, 126 and 270. Write $q$ for the quarter of 88 after any exchange of even quarters, $K$ for the half of 100 and $Y$ for the ninth of 270 in $R_0$.

The first character in a tag gives $q$. The final character D allows either digit of 270. The final character 6 tests only the digit of 60. For the middle character, 3 allows an even or absent 250 and O allows any odd 250. Split O when needed into N, S and W using [the three alternatives for an odd 250](../even250FV/README.md#cases) given there for quarter 3, also using these alternatives for quarter 1.

| Tags | Cases tested | Consequence of positive margins |
|---|---|---|
| `03D`, `13D`, `33D` | All quarters, 250 even or absent | 250 is present and odd. |
| `1ND`, `1SD`, `1WD` | Quarter 1, all odd 250 | 88 cannot occupy quarter 1. |
| `0O6` | Even quarters, odd 250, digit of 60 for 270 | 270 uses the digit of 40 in these quarters. |
| `3N6`, `3S6`, `3W6` | Quarter 3, odd 250, digit of 60 for 270 | 270 uses the digit of 40 in this quarter too. |

Use [the physical lengths and singleton saving](../even250FV/README.md#physical-lengths-and-savings) with two changes.

* Replace the deletion of the lifts of 100 and 150 by deletion of 270 in quarter 1 on $Y$. Both 40 and 60 are active there. In comparisons ending in 6 also delete 270 in quarter 3 on $Y$, where 60 is active. The deletion amount is 200 thousandths once per indicated cell. Retain the additional deletion of eight in S on $K$ in $R_0$ or in W on quarter 1 of both regions. In O, make no deletion of 250.
* Keep the mark of 70 throughout $R_0$, including on $Y$. The pair of 70 and 210 remains present throughout $R_1$. Neither ternary interval is shortened.

For clarity, with $D_{250}$ the indicator of the prescribed deletion of 250, $D_{270}$ that of the prescribed deletion of 270 and $P=8$ for an odd 250 and zero otherwise, the lengths in thousandths are

```math
\begin{aligned}
s &=200D_{270}+8D_{250},\\[2pt]
a &=200+240(1-z)+[t\text{ odd}](40+200(1-z))\\[2pt]
&\qquad+200[t\bmod4=1]+P+200[z=0][j=0]-s.
\end{aligned}
```

Here $z$ is the region, $t$ the binary eighth and $j$ the ternary ninth. On $Y$ in quarter 3 a remaining length of 880 or 888 now occurs also for D. Apply the same selected-mass bound as in quarter 1. In particular even with eleven excluded residues in N the event width is at least $112\gamma_5/1000$, sufficient when $a=888$. At $a=880$ at most ten residues are excluded. All other lengths are at most 688. If D retains a repeated row in quarter 3, or O retains a repeated lift, use the smaller selected mass permitted by the nominal singleton loss. The actual union can only be smaller than the sum of those lengths.

For the [reduction at 5](../even250FV/README.md#counting-residues-modulo-125) use $L=P$ except for S on $K$ in $R_0$, where $L=0$. The deletion of 270 never lowers the baseline. Since the marks occupy the whole ternary interval, take just the two [comparison exponents at 5](../even250FV/README.md#mixed-prices) with weights $1-r/20$ and $r/20$ in both regions. All other comparisons and rounding conventions are unchanged. The ten positive margins give the placement assertions. Deleting a redundant 250 would preserve the hypotheses, proving privacy too.

## Verification

The [verifier](check.py) uses [integer lists](weights.gz) with 1,495 tests. The smallest normalized floors occur in `0O6` and are 18193991971 in [fast mode](fast.txt) and 18193991972 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [314,720 projections and 35,712 cells](audit.txt) with multiplicity.

The [residue enumeration](bitsets.py) checks [184,608 physical profiles and 77,760 translated profiles](bitsets.txt), including all locations of the third of 126 and the ninth of 270. A [literal integration](review.py) checks [350,009 individual prices](review.txt) over 483 distinct requests. It gives 346,402 exact matches and 3,607 cases of rounding up by one.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B bitsets.py | diff -u bitsets.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
