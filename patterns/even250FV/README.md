# The digit of 270 when 70 and 210 both use F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the twelve-pair frame and external estimates](../common111V/README.md#conditional-theorem) for a covering by distinct shifted primes. In word `0100100` take geometry `555T`, orientation `111`, 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Write $a_m$ for the residue of the class at modulus $m$. Let $F$ be the common digit modulo 5 of 100 and 150. Assume that $a_{70}$ and $a_{210}$ also have digit $F$.

**Then 270 occurs with a private point in $R_0$ or $R_1$, and $a_{270}$ has a digit different from $F$ modulo 5.** No restriction on the witness sets or on the position of 112, 198, 240, 250, 280, 330, 336, 352, 378, 396, 420, 462 or 600 is required.

## Cases

The [location theorem](../exteriorFV/README.md) gives the presence, privacy and two possible regions of 270. Suppose 270 has digit $F$. The [comparison in the progression of 42](../ninthFV/README.md) then puts 270 in $R_0$. By [the comparison in the quarter of 40](../left250FV/README.md), 88 is in quarter 0, 2 or 3. Exchange even quarters together with all finer positions to normalize quarter 2 to quarter 0. Denote the resulting quarter of 88 by $q$. Put [126](../force126T/README.md) on third zero of $R_1$ and 270 on ninth zero of $R_0$, called $Y$. The two ternary normalizations are independent.

The [quarter-1 witness](../locate270T/quarter.md) gives four distinct digits of 10, 30, 40 and 60, and two distinct lifts of $F$ modulo 25 at 100 and 150. Use the [two distinct columns at 7](../leftCommon40V/README.md#conditional-theorem) of 70 and 210.

For an even or absent class at 250 use a small transformed address. For an odd class its support before the conditions at 5 is all of both large regions. Call its lift *new* if it has digit $F$ and differs modulo 25 from both 100 and 150. The following table specifies where to delete the contribution of 250 to the physical length at 5. Write $K$ for the half of 100, consisting of quarters 1 and 3.

| Tag | $q$ | Class at 250 | Delete on |
|---|---:|---|---|
| `039`, `339` | 0, 3 respectively | even or absent | no contribution |
| `0N9`, `3N9` | 0, 3 respectively | odd, new lift | $Y$ |
| `0C9` | 0 | odd, all other cases | quarter 1 of $R_0$ |
| `3S9` | 3 | odd, digit of 10, 30 or 60, or lift of 100 or 150 | $K$ in $R_0$ |
| `3W9` | 3 | odd, digit of 40 | quarter 1 of both regions |

For a new lift the deletion is valid because 270 covers that digit throughout $Y$. In `3S9` every listed class is active throughout $K$ in $R_0$. In `3W9` the class at 40 is active throughout quarter 1 in both regions. In `0C9` all six listed classes are active in quarter 1 of $R_0$. Wherever the lifts of 100 and 150 are themselves deleted on $Y$, 270 still covers them. These alternatives exhaust all five digits and all lifts.

## Physical lengths and savings

Use the [lengths and ninth comparison](../left250FV/README.md#split-at-250), with $P=8$ for odd 250 and 0 otherwise. In the following formulas $z=0,1$ denotes a large region, $t$ a binary eighth, $j$ a ternary ninth, $K=[t\text{ odd}]$, $Y=[z=0][j=0]$ and $D$ the indicator of the prescribed deletion of 250. Write $a$ for the remaining length at 5 and $s$ for the deleted length, both in thousandths. At 7 and 11 write $b,c$ for counts of individual requirements.

```math
\begin{aligned}
s &=40(1+K)Y+8D,\\[2pt]
a &=200+240(1-z)+K(40+200(1-z))+200[t\bmod4=1]+P+200Y-s,\\[2pt]
b &=[t\text{ even}]+z(1+[3\mid j]),\qquad c=1+z+[t\bmod4=q].
\end{aligned}
```

For cap $\delta_5=d/1000$ take the [singleton saving](../leftCommon40V/README.md#lengths-in-the-progression-of-30) of density

```math
\frac{(a+s-d)_+-(\min(a,1000)-d)_+}{1000-d}
```

on each sixteenth in a ninth, of measure $1/864$. Retain the nominal singletons for mixed prices. Indeed if the full nominal length in thousandths is $A\ge a+s$, the same deletions bound the required length by $A-s$. Keep the suppression budget based on $A$, which is feasible with the extra capacity. For $a<1000$ compare the untruncated singleton losses. The saving is at least $`((A-d)_+-(A-s-d)_+)/(1000-d)`$, a nondecreasing function of $A$ by convexity. Its value at $A=a+s$ gives the displayed difference. This also covers a cap lying strictly between $a$ and $a+s$. At $a\ge1000$ the nominal loss alone exceeds or equals one, giving the truncated formula directly.

On $Y$ omit the mark of 70. There the five digits in quarter 1 are covered by 10, 30, 40, 60 and 270, giving zero high and pure terms. Elsewhere on $Y$ use separate high factors and the upper bound $\min(1,(1000-a)/(1000-d))$ on the selected mass for the pure coefficient. Outside $Y$ mark 70 in region 0 and the pair 70 and 210 in region 1.

## Counting residues modulo 125

Write $N=1$ in the two new-lift cases and 0 elsewhere. Let $L=0$ on $K$ in $R_0$ for `0C9` and `3S9`, and $L=P$ everywhere else. Every large-region test lies in a single half. Take

```math
r=\big(5(1-z+K)+N\big)
\,[d\le 200+240(1-z)+K(40+200(1-z))+L].
```

The threshold is a lower bound for $a$ throughout the test. In particular the loss of eight in quarter 1 of `3W9` is absorbed by the contribution of 40. When $r>0$ the full singleton lists require no suppression. Wherever the marks occur, the class of 150 in region 0 and the class of 100 on $K$ exclude $1-z+K$ distinct lifts of $F$ modulo 25. Each lift removes five of the 25 residues in this digit modulo 125. In the new-lift cases 250 excludes a further residue modulo 125 outside those lifts. Thus the group at 5 has upper mass

```math
w=(25-r)\gamma_5/125,\qquad \gamma_p=1/(1-\delta_p).
```

This bound follows by summing the density caps of the surviving residues. As in [the enlarged event construction](../q0180/enlargement.md#the-physical-construction), use an event of mass $\min(m,w)$ for selected mass $m$. For the high and pure coefficients use the [group correction](../exteriorFV/README.md#comparison) with jump $H_7((b+1+z)/7)-H_7(b/7)$. At $a=880$ or $888$, the bound $m\le\gamma_5(1000-a)/1000\le w$ fills the enlarged event. Use $1-H_5(a/1000)$ as its width in the correction and multiply the resulting pure coefficient by $(1000-a)/200$. If $r=0$ use the original suppression and event width. The verifier checks $b+1+z\le6$ and $2\gamma_7/7\le1$ in region 1.

## Mixed prices

The [fractional charge for excluded lifts](../ninthFV/README.md#lift-restrictions-on-a-whole-test) works with the same endpoints. For $r>0$ the shortened event fills the part of the rank-one interval at 5 of relative length

```math
\frac{w-\gamma_5/25}{\gamma_5/5-\gamma_5/25}=1-r/20.
```

All other positive-depth inputs on this interval are constant. On the full list the mixed integral therefore equals a mixture with weight $1-r/20$ on exponent one and $r/20$ on exponent two at 5 for the marked labels. For $r=0$ keep the first endpoint alone. In region 1 use both labels first, grouped at the first endpoint and ordinary at the second, retaining both together on all ranks at least two at 5. The ordinary and grouped increasing differences on sublists permit compression and telescoping separately for the two endpoints.

In region 0 use the [shortened ternary interval](../left250FV/README.md#mixed-prices) of 70. It has length $8/27$, so its comparison exponents at 3 are one and two with weights $5/6$ and $1/6$ respectively. Multiply these weights by the two weights at 5. The rank-zero discount at 5 is independent of 70. Keep identical orders throughout, round every component price upwards, then round the weighted mean upwards. Retain the [weighted test in region 3](../fifth180V/weighted3.md). No other saving is taken.

## Verification

The [verifier](check.py) uses seven [integer lists](weights.gz) with 1,170 tests. The smallest normalized floors occur in `0C9`. They are 2430362117 in [fast mode](fast.txt) and 2430362118 in [signed mode](signed.txt), in units of $10^{-15}$. All seven comparisons are positive, contradicting the necessary inequalities for a cover and proving the theorem.

The [physical audit](audit.py) checks [10,287 placements, 220,304 projections and 28,224 cells](audit.txt) with multiplicity. An [independent enumeration](bitsets.py) checks the deletion and lift counts by constructing [109,728 unions of sets modulo 125](bitsets.txt). The [literal integration](review.py) checks [300,894 mixed prices](review.txt) over 499 distinct requests. It gives 296,028 exact matches and 4,866 cases of rounding up by one.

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
