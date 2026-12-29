# Consequences of five quarter witnesses

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the five-quarter theorem](../fiveQuarters/README.md). In particular the geometry is `555T` in word `0100100`, 150 lies in the progression $R_0$ of 30 and 210 lies in the progression $R_1$ of 42. Use the original coordinates and write $a_m$ for the residue at $m$. No agreement or disagreement of 70 and 210 modulo 5 is assumed.

Use the [two grid tests](../liftR1/README.md#two-tests-on-the-same-grid) in the respective progressions. A quarter is a residue modulo 8 on the odd parity. Write $A$ for the quarters admitting a first-test fibre in $R_0$, and $B$ for those admitting a second-test fibre in $R_1$. These count the existence of fibres, with no density assumption. The five-quarter theorem gives

```math
\lvert A\rvert\ge2,\qquad \lvert B\rvert\ge2,\qquad
\lvert A\rvert+\lvert B\rvert\ge5 .
```

In particular **some quarter has both kinds of witness**, on separate fibres in the two different progressions. Each test can miss at most two quarters, and together they miss at most three, counting a quarter missed by both twice.

Number the quarters by $q=0,1,2,3$ with 28 on even $q$, 40 on $q=s$, and 60 and 100 using parities $h,p$ respectively. Write $H_i$ for the two quarters $q\equiv i\pmod2$.

## When 210 agrees with 28 modulo 7

**If $a_{210}=a_{28}$ modulo 7, or if $a_{42}=a_{28}$ modulo 7, then $B=H_1$ and at least three quarters belong to $A$.** Consequently

* $a_{150}\ne a_{60}$ modulo 5, $a_{100}\ne a_{30}$ modulo 5 and $a_{100}\ne a_{150}$ modulo 25.
* If $h=p$, then $a_{100}\ne a_{60}$ modulo 5.
* In $R_0$, 100 has a private point on a fibre with simultaneous private points of 10, 30 and 150.
* In each of the two quarters opposite 28, 70, 210 and 42 have private points on a common fibre in $R_1$. This includes every active label of type 5, 7 or 35 on that fibre. In particular if $s=1$, the digits of 70 and 210 at 5 both differ from that of 40. Any 280 on this half has a private point in $R_1$. Any 420 in $R_1$ on this half has a private point in **each** of its quarters.

Indeed in an even quarter 28 would cover the whole local cell of 210 or the whole column of 42 respectively. Either precludes the [simultaneous private points of the second test](../liftR1/README.md#private-lifts-in-the-progression-of-42). The count forces both odd quarters into $B$ and hence at least three quarters into $A$. The latter meets both halves, giving a first-test fibre where 100 is active. There every active type 5 and type 25 label has a private point by the [first test](../liftR1/README.md#private-columns-in-the-progression-of-30). The inequalities follow also from the next table.

## When 150 is restricted to two quarters

Any one of the following equalities **forces $A$ to consist of exactly the two quarters outside the indicated half** and gives $\lvert B\rvert\ge3$.

| Equality | Half excluded from $A$ |
|---|---|
| $a_{150}=a_{60}$ modulo 5 | $H_h$ |
| $a_{100}=a_{30}$ modulo 5 | $H_p$ |
| $a_{100}=a_{150}$ modulo 25 | $H_p$ |
| $a_{100}=a_{60}$ modulo 5 with $h=p$ | $H_p$ |

On this half one of the active type 25 labels in $R_0$ is covered by another active label, so no first-test fibre exists. The count proves the assertion. Thus two equalities excluding different halves are incompatible. If the quarter of 40 survives, its digit at 5 must differ from those of 10, 30, 150 and, whenever active in that quarter in $R_0$, 60 and 100. In particular the first equality with $s\ne h$ gives that distinction from 10, 30 and 150 in all orientations, and from 100 if $s=p$.

## Three quarters for 210

The following statements apply whenever $\lvert B\rvert\ge3$, in particular under any equality in the table.

1. The digit of 28 at 7 differs from those of 42, 70 and 210. The set $B$ meets the half of 28, where the corresponding witnesses require these distinctions.
2. **Every 420 in $R_1$ has a private point on a fibre with private points of 70, 210 and 42.** In particular its digit at 5 differs from that of 10, its digit at 7 differs from that of 42, and it differs from both 70 and 210 modulo 70. If 420 is on the half of 28 it also differs from 28 modulo 7. These claims follow because its two quarters cannot both be missed.
3. **If 40 agrees modulo 5 with 70, with 210, or with a 420 active in $R_1$ on its quarter, all three other quarters belong to $B$.** Indeed that quarter would leave the corresponding cell with no private point. Hence any odd 280 in another quarter has a private point in $R_1$ and differs from both 70 and 210 modulo 70.
4. **If 280 is odd and agrees modulo 70 with 70 or 210, or with a 420 in $R_1$ on the same half, only the quarter of 280 can be missed by $B$.** The indicated covering of 280 precludes that quarter. Likewise its quarter is excluded if 280 agrees with 10 modulo 5 or with 42 modulo 7. In each such case the other three quarters all belong to $B$. Thus if 280 lies outside the quarter of 40, both 70 and 210 must differ from 40 modulo 5. A 420 in $R_1$ on the opposite half to 280 has private points in both quarters of its half.

Throughout, 280 and 420 are used only where present and active. A common fibre for a given quarter does not identify a single ternary address across several quarters.

## Finite control

The [check](audit.py) enumerates the pairs of quarter sets, the eight orientations and the supports of the possible additional classes at 280 and 420. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
