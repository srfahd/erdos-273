# The common digit of 70 and 210 cannot be that of 40 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `101`](../halve70/README.md#eight-comparisons-per-geometry), with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42.

**If 70 and 210 agree modulo 5, they differ from 40 modulo 5.** We impose no additional witness hypothesis and use no placements obtained under the assumption of distinct digits for 70 and 210.

## Witnesses and cases

Suppose all three digits agree. The [simultaneous private points in region 1](../liftR1/README.md#private-lifts-in-the-progression-of-42) force 70 and 210 to have distinct columns at 7. Both classes are covered by 40 on quarter 1 of $R_1$, so that quarter is absent from the second witness set $B$. The [three-quarter theorem](../closeCross/README.md#conditional-theorem) gives $|A|=4$. By the [first witness test](../liftR1/README.md#private-columns-in-the-progression-of-30) in quarter 1 the four digits of 10, 30, 40 and 150 are distinct. In an even quarter we obtain the same assertion with 60 in place of 40.

Use [126 in region 1](../force126T/README.md#conditional-theorem) and place its third at zero. Permuting the two even quarters together with all their descendants lets us take the quarter $r$ of 88 to be 0, 1 or 3. This is the first character of each case. The second character specifies the following alternatives.

| Code | Position or condition |
|---|---|
| X | 270 absent, even or inactive on both large regions |
| B | 270 in $R_1$ on the third of 126 |
| C | 270 in $R_1$ on another third |
| L | 270 in $R_0$ with $r=1$ |
| E | 270 in $R_0$ with $r\ne1$ and 40 and 60 equal modulo 5 |
| D, S, F | 270 in $R_0$ with $r\ne1$, 40 and 60 distinct modulo 5, and 270 using the digit of 40, 60 or 150 respectively |

In the last line the five digits of 10, 30, 40, 60 and 150 exhaust the residues. A 270 using the digit of 10 or 30 in $R_0$ can be discarded because it is covered there by that class. In X an inactive odd class is covered by 6. An absent or discarded class can be assigned a nominal small address. Neither removal needs to preserve any additional digit restriction in X. Permute the thirds and their descendants, keeping the third of 126 fixed in $R_1$, to normalize the ninth of 270 to 1 in C and to 0 in all other cases where it is active. The mixed prices retain just the regions of 126 and 270.

## Physical calculation

Use [the grouped comparison](../grouped40V/README.md#physical-comparison) with 60 on the even half. Let $Y$ indicate the prescribed ninth of 270 in its region, zero everywhere in X. On eighth $t$ and ninth $j$ of region $z$ the nominal length $a$ at 5 in thousandths and the counts $b,c$ at 7 and 11 are

```math
\begin{aligned}
a &= 200+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
  &\quad +200[z=0][t\text{ even}]+200Y,\\[2pt]
b &= [t\text{ even}]+z(1+[3\mid j]),\qquad
c=1+z+[t\bmod4=r].
\end{aligned}
```

In D on quarter 1 of $Y$, 40 covers 270. In S on the even half of $Y$, 60 covers 270. In both cases remove 270 there, with saving $s=200$. In F on all of $Y$, 270 covers 150, giving $s=40$. Elsewhere use $s=0$. Keep every singleton in the mixed prefixes. For cap $d/1000$ at 5 take the [singleton saving](../leftCommon40V/README.md#lengths-in-the-progression-of-30) only once, with density

```math
\frac{(a-d)_+-(a-s-d)_+}{1000-d}.
```

Use post-deletion length $a'=a-s$. Omit 70 in quarter 1 and both 70 and 210 there in $R_1$, because 40 covers them. In E omit 70 also on the even half of $R_0$, because 60 covers it. Everywhere else use the [one-group bound](../halves02/README.md#one-pair-and-additional-marks) for 70 in $R_0$ and the pair in $R_1$, taking no further credit for overlap. In particular a coincidence with 270 can be ignored by the [enlarged event bound](../q0180/enlargement.md).

Evaluate the high and pure bounds first at $\min(a',800)$. Where $a'>800$, necessarily in $R_0$, multiply the pure coefficient by $(1000-a')/200$. Indeed the [selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) at 5 is bounded by $(1000-a')/(1000-d)$ instead of $v=200/(1000-d)$. With no group this changes just the factor at 5. With 70 present its enlarged event has capacity $v$ and occupies the entire selected mass in the extremal bound at either length. Thus the same factor applies even in an even quarter where 28 contributes to $b$. Retain the high bounds. We use both the ordinary and [weighted tests in region 3](../fifth180V/weighted3.md).

## Mixed prices

Use [the same compression](../grouped40V/README.md#mixed-prices) with the actual retained supports. No whole-region test in $R_0$ is needed. If a test retains no 70, put it last and charge zero, doing the same for the pair in $R_1$. Otherwise in $R_0$ use ordinary binary depth 1 for 70 on full support, or depth 3 if restricted to quarter 3, of width $1/8$. In E the only possible surviving quarter is 3. In $R_1$ the pair is either absent on the test or active throughout it. On full support apply [the grouped price](../group420/README.md#grouping-the-targets) with both targets first and $2\gamma_7/7\le1$. All 18 comparisons are positive after flooring the aggregate saving, giving the contradiction.

## Verification

The [verifier](check.py) uses [15 lists](weights.gz) for 2,602 regional tests including multiplicity. B and C reuse lists with recalculated physical counts. The least margin occurs at `1L`, with 7886677430 units of $10^{-15}$ in [fast mode](fast.txt) and 7886677431 in [signed mode](signed.txt). The [audit](audit.py) checks [566,496 direction projections and 58,248 cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [the mixed prices of the 1,224 large tests](review.txt). Use [the same external files and evaluators](../grouped40V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
