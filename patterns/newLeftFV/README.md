# A third distinct lift of F with 270 by 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 112](../even112LFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 and 270 lie in the progression $R_0$ of 30, 210 lies in the progression $R_1$ of 42 and 70, 100, 150 and 210 all have a common digit $F$ modulo 5.

**The class at 250 has digit $F$ and its residue modulo 25 differs from those of both 100 and 150.** Together with [the first witness in quarter 1](../locate270T/quarter.md), this forces three distinct lifts of $F$ modulo 25.

## Two comparisons

By the comparisons at [270](../leftRowFV/README.md), [88](../evenLeftFV/README.md) and [112](../even112LFV/README.md), 250 is odd, 270 has the digit of 40, 88 is in quarter 3 and 112 occupies an even eighth. Move 112 to eighth zero by exchanging the two even quarters and their respective pairs of sibling eighths as needed. Transport the finer positions of all classes simultaneously. This preserves the prescribed quarters and halves.

Suppose 250 uses another digit or repeats a lift. Use [the cases S and W](../evenLeftFV/README.md#cases) with quarter 3 of 88 and eighth zero of 112 in both cases. In S delete the eight thousandths of 250 in the half of 100 in $R_0$. In W delete them in quarter 1 in both regions and also on the ninth of 270 in $R_0$, counting the overlap just once. Use all [five placements](../fiveFV/README.md). In both cases retain the [clipping procedure in quarter 1](../evenLeftFV/README.md#quarter-1). The comparison W needs no other change. In S we also mark 330 in region 1.

## The mark at 11

Use the [joint high and pure bounds](../six/events.md#high-and-pure-bounds) with a single event $E$ at 5 for 70 and 210, and an event $L$ for 330. No relation between the two digits is required. Put $v_p=\gamma_p/p$ and $\alpha_p=1-v_p$. Use the individual lengths $a/1000,b/7,c/11$ and write

```math
\begin{aligned}
U&=1-H_5(a/1000),\qquad B=H_7(b/7),\qquad C=H_{11}(c/11),\\[2pt]
D&=H_7((b+2)/7)-B,\qquad f=H_{11}((c+1)/11)-C.
\end{aligned}
```

Let $T$ be the width of the pair at 5 from [the lift and suppression rule](../even250FV/README.md#counting-residues-modulo-125) and put $J=TD$. At positive lift reduction use the shorter fixed width. Indeed on a complete list the two targets are in one event of at most this width, with no suppression required. At zero lift reduction the ordinary grouped suppression rule applies. In either case the complement of the enlarged event has mass at most $U-T$. The event at 11 is never suppressed. Its complement at 5 has mass at most $U-v_5$. These are precisely the two bounds needed in the joint calculation. Leave the mixed price of 330 unchanged and take no mixed intersection credit.

For pure terms put $X=U$, $Y=1-B$, $Z=1-C$. For the three zero ranks in the high calculation put $X=U-v_5$, $Y=\alpha_7-B$, $Z=\alpha_{11}-C$. In both cases the unnormalized bound before clipping is

```math
XYZ-JZ-(v_5Y-J)f.
```

For the high terms take the positive part and divide by the ordinary rank widths. At positive rank of 7 set $Y=1$ and $J=0$, with denominator one on that axis. At positive rank of 11 set $Z=1$ and $f=0$ with denominator one there. At positive rank of 5 use the original separate factors. The verifier obtains $J$ from the earlier pure coefficient $(U(1-B)-J)(1-C)$. Since $J\le v_5(\alpha_7-B)$ the adjustment is nonpositive, so taking the positive part after subtracting from the old clipped coefficient gives the same answer. The audit evaluates the formula directly using the two nested intervals of lengths $T$ and $v_5$.

## Verification

The [verifier](check.py) uses [two integer lists](weights.gz) with 372 tests. Both margins are positive. Their minima occur in `3W0` and are 2896005158 in [fast mode](fast.txt) and 2896005159 in [signed mode](signed.txt) in units of $10^{-15}$. The [physical audit](audit.py) checks [62,944 projections and 7,740 cells](audit.txt) with multiplicity. A [literal integration](review.py) checks [5,687 clipped and 87,373 ordinary prices](review.txt).

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
