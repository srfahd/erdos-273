# Four marked cells at seven on the same fibre

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for two sets `012`](../powerPair/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Write $H_0$ for quarters 0 and 2, the half of 28, and $H_1$ for quarters 1 and 3.

**If 280 is in $H_0$, then 420 cannot be in $R_1$ on $H_0$.**

## Proof

Suppose otherwise. Simultaneously interchanging quarters 0 and 2 preserves both sets `012`, so put 280 in quarter 0. Test all four quarters $r$ of 88. Use [the odd placements of 250, 270, 280 and 420](../powerPair/README.md), [378 in region 1](../third378/README.md), [198, 330 and 396 in region 1](../powerThree/README.md) and [270 in region 0](../power270/README.md). In the [transformed coordinates](../routes389/README.md#proof) this puts 280 at 0 modulo 8, 420 at 4 modulo 12 and 88 at $2r$ modulo 8.

Keep the [shortened supports of 150 and 210](../powerPair/README.md#proof). Normalize 270 to ninth zero of region 0, and 126 to third zero of region 1. In region 1 put 378 at ninth $k$. We need only $k=0,1$ according as its ninth is inside or outside the third of 126. No other physical address beyond the region is used at 3 in region 1. The ordinary mixed prices maximize over the allowed projected addresses, retaining only the region at 3 for these labels.

For binary eighth $q$, ternary ninth $j$, middle orientation bit $h$ and region $z=0,1$ use the following compulsory lengths before marking.

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\ne3]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=r].
\end{aligned}
```

Mark the active targets of 70, 210, 280 and 420 at 7 in that order, stopping when six columns including the individual lengths have been counted. At 11 mark 330 in region 1. Thus the number of marks at 7 is

```math
n=\min(6-7b,1+z[q\bmod4\ne3]+[q\bmod4=0]+z[q\text{ even}]).
```

These are counts with multiplicity. On a modified fibre a target can be moved by the local replacement of the grid. We use its low type and retain the same number of targets. The argument does not require the marks to agree at 5 or to have private points. In particular 378 and 126 are counted together when active on the same fibre as the marks.

## Joint bound

Use the notation and ordinary prices of [the enlarged events proof](../six/events.md#suppression-order-and-events). Suppress the $n$ marked cells at 7 first among targets of this type. Use a separate enlarged event $E_i$ for each, even if some original digits coincide. Suppressing repeated digits imposes the strongest mass constraint there. As in that proof we may use independent auxiliary uniform coordinates to enlarge the events simultaneously, with complementary masses at most $U-w_i$. The event $L$ for 330 has complementary mass at most $U-v$ when marked. Write

```math
C_i=h_{11}(c+i/11),\quad D=B_1-B_0,\quad F=C_z-C_0,\quad
J=D\sum_{i=1}^{n} w_i,\qquad K=vF .
```

For the pure bound put $X=U$, $Y=1-B_0$, $Z=1-C_0$. For high charges at ranks zero subtract $v_5,v_7,v_{11}$ respectively from these values. By convexity and the cap $7b+n\le6$, the discount at 7 is at least $B_0+D\sum_i[E_i]$. Similarly the discount at 11 is at least $C_0+F[L]$. In particular $Y\ge nD$ and $Z\ge F$. Expand the nonnegative product

```math
\left(Y-nD+D\sum_i[E_i^c]\right)\left(Z-F+F[L^c]\right).
```

In the term involving $F[L^c]$ bound the first factor by $Y$. Apply the [rectangle insertion and short mass argument](../six/events.md#high-and-pure-bounds) to the remaining pieces. When a mass bound $M$ is below $v$, the rank-zero correction at 5 is signed and the full positive-rank contribution is retained. Combine the pieces before clipping. The resulting coefficient is bounded using

```math
\begin{aligned}
&(Y-nD)(Z-F)X+\sum_{i=1}^n D(Z-F)(X-w_i)+YF(X-v)\\[1pt]
&\qquad=XYZ-JZ-KY+JF.
\end{aligned}
```

For high charges take the positive part and normalize by the ordinary rank widths. At positive rank at 7 or 11 use the full corresponding relative width and set its increment to zero. At positive rank at 5 keep the two single factors without the joint corrections. If any ordinary rank-zero width vanishes, use only single discounts.

For the mixed prices [the ordinary comparison intervals](../six/events.md#mixed-intersection-term) have nondecreasing lengths $w_i(a_{\rm full})\ge w_i(a)=w_i$, with $a_{\rm full}$ the actual individual length at 5. Shorten them to $w_i$ only in the lower bound on the saving. Nesting the $n$ intervals puts all targets on the first interval and one fewer after each successive endpoint. Thus the same proof gives a saving at least

```math
C_0\left(UB_0+\sum_{i=1}^{n}w_i(B_{n-i+1}-B_{n-i})\right)
+B_0K+\gamma_5(a-1)_+ .
```

Use untruncated individual sums for this mixed saving. Average the savings before sorting, charging only the full physical list. Use the existing [strip average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for the shortened labels and the [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) on the other coefficients. For a fixed test take the largest high and pure upper coefficients over $k$ separately and the smallest mixed saving. The single discount bands at 5 do not depend on $k$. These relaxations include every actual placement. All eight final margins are positive, contradicting coverage.

## Verification

The [verifier](check.py) uses 933 regional tests. The smallest final floors in units of $10^{-15}$ are 132821167 in [fast](fast.txt) and 132821168 in [signed](signed.txt) arithmetic for `101-3`. In this case the base bound is negative and the joint credit is essential. The [address and rank audit](audit.txt) checks 251,776 residue projections. The [physical audit](physical.txt) checks the marked positions and evaluates the complementary expansion and mixed interval integral independently. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
~~~
