# The location of 420 when 70 and 210 use the digit of 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and external estimates](../finish1100/README.md#conditional-theorem). Take word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../even210/README.md#physical-lengths). Write $R_0,R_1$ for the original progressions modulo 6 of 30 and 42, respectively. Assume 150 is in $R_0$, 210 in $R_1$, and both 70 and 210 agree with 60 modulo 5.

**Then 420 lies in $R_0$ or $R_1$ and has a private point.** This does not prescribe the region of 270 or impose any initial condition on 112, 240, 250, 280, 336, 352 or 600.

## Reduction

By [the exchange at 420](../both70/README.md#consequence-at-420), 420 is indispensable. On $R_0$ the class of 60 covers one half of the class of 70. Its other half there is a single progression modulo 420. A spare 420 could cover it, leaving no private point of 70 in $R_0$.

An odd 420 outside both large regions would be covered by 6. Suppose instead it is even. In [transformed coordinates](../routes389/README.md#proof) this puts it on the odd parity. Restrict its cumulative price accordingly. Use [the prescribed third of 126 in region 1](../force126T/README.md#conditional-theorem) and [the distinct columns of 70 and 210](../liftR1/README.md#conditional-theorem).

Use [the positions X, B and C for 270](../grouped40V/README.md#cases) when it is off $R_0$. An absent or inactive 270 is included in X. In $R_0$ the [quarter-1 witness](../locate270T/quarter.md) gives five distinct digits modulo 5 named by 10, 30, 40, 60 and $F$, where 100 and 150 take distinct lifts of $F$ modulo 25. A 270 in $R_0$ on 10 or 30 can be omitted entirely and treated in X. In the other three cases normalize its ninth to zero within $R_0$. The cases D, 6 and F refer to digits 40, 60 and $F$ respectively.

The first character in a case is the quarter of 88. Exchange quarters 0 and 2 as needed, transporting every finer position. This leaves 0, 1 or 3. Only in `3D` split further into small (`S`) or large (`L`) 250. These mean transformed odd or even parity respectively, with absence included in S. In particular a prescribed large 250 contributes $1/125$ to the singleton length at 5 on both large regions.

## Physical comparison

Use [the lengths off region 0 for X, B and C](../grouped40V/README.md#physical-comparison) and the same lengths without 270 in $R_1$ for D, 6 and F. Use the same singleton counts at 7 and 11 throughout. In $R_0$, writing $Y$ for the prescribed ninth of 270 if present there, the lengths at 5 in thousandths are as follows. Parentheses give the size $s$ of a deletion already applied to the stated length.

| Position | Even quarters | Quarter 1 | Quarter 3 |
|---|---:|---:|---:|
| Off $Y$ | 440 | 880 | 680 |
| On $Y$, D | 640 | 880 (200) | 880 |
| On $Y$, 6 | 640 | 880 (200) | 680 (200) |
| On $Y$, F | 600 (40) | 1080 | 800 (80) |

For `3DL` add 8 to the lengths in **both** large regions. The deletions in D and F are [the earlier ones](../leftCommon40V/README.md#lengths-in-the-progression-of-30). In 6, 60 covers 270 in both odd quarters of $Y$. Apply the same singleton credit for length $a$ and cap $d$, in thousandths,

```math
\frac{(a+s-d)_+-(\min(a,1000)-d)_+}{1000-d}.
```

At 1080 the five rows exhaust the digits. Use zero high and pure factors there. Add no mixed intersection credit.

Retain 70 in all even quarters of $R_0$. In the odd quarters of $R_0$ the class at 60 covers 70, so omit the mark. Use [the physical comparison](../grouped40V/README.md#physical-comparison) with a single mark where retained and with individual factors where omitted. In particular at lengths 880 and 888 there is no mark. The high factors use the length capped at 800 and the pure factor at 5 is $(1000-a)/(1000-d)$. Thus the latter factor at 888 is $112/120$ times its value at 880.

In $R_1$ use the full pair of 70 and 210 throughout. The verifier checks $2\gamma_7/7\le1$ for all tests there. Apply the [grouped price](../group420/README.md#grouping-the-targets) with both labels first. Every test used on $R_0$ lies in one half. Retain the ordinary mixed prices on the half of 28. On the half of 60 put 70 last at zero price, leaving all other increments unchanged. Keep all singleton labels in the mixed prefixes. Apply [the weighted comparison](../fifth180V/weighted3.md) in region 3 alongside the ordinary one.

The nineteen margins are positive, excluding an even 420 and proving the theorem.

## Verification

The [verifier](check.py) reuses seven [earlier lists](../pilot60V/weights.gz) and [eleven new ones](weights.gz). Both parities for 250 in `3D` use the same list with recalculated factors and prices. The 3,105 regional tests give a minimum normalized floor at `0D` of 213743069 in [fast mode](fast.txt) and 213743070 in [signed mode](signed.txt), in units of $10^{-15}$. The [audit](audit.py) checks [597,968 projected residues and 62,136 physical cells](audit.txt), with multiplicity. A [literal integration](review.py) checks [the mixed prices in both large regions](review.txt).

With [the inputs and evaluators used previously](../grouped40V/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
