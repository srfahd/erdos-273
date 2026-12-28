# A private point of 70 in each large region in 333T

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue and the geometry is [`333T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**The class at 70 has a private point in each of $R_0$ and $R_1$.** In particular its digit modulo 5 differs from that of 30. Removing 70 and 210 together leaves gaps in exactly three residues modulo 210. If 420 is absent, those gaps occupy exactly six residues modulo 420.

The [previous comparison](../close210/README.md) already gives a private point of each of 70 and 210 in $R_1$. The [digit comparison](../digit210/README.md) gives a common digit $G$ modulo 5, distinct from that of 10, and distinct digits modulo 7. We prove the assertion about $R_0$ by contradiction.

## Omission in one region

Suppose there is no private point of 70 in $R_0$. Every test contained in that region then remains covered without 70. Keep the nominal large parity of 70. On region 0 tests compute the ordinary prices along the full order and omit the charge for 70 in the final sum. This is valid by [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). It leaves all prices in region 1 available. The omission uses no hypothesis on the digit of 30.

Keep the [locations and physical lengths](../digit210/README.md#locations) of case `F1`. Use the same first three binary digits $s,h,p$ and the same fourth digit for 270. Split **both** `1010` and `1110` according to the placement of 198, with `Y` for region 1 and `N` for every other destination, including absence. Leave 180 and 240 unrestricted throughout. The [verifier](check.py) enumerates 256 assignments before normalization of the quarter of 40 relative to 28 and requires precisely the 14 resulting files.

Use the same [physical sums](../digit210/README.md#the-physical-lengths) $a,b,c$ and the same notation $H_p,\alpha_p,\gamma_p$. Retain the excess correction in `1110` and the unchanged small-region prices. Use the full discount $H_5$ for the rank-zero mixed term and the least such discount for unlisted labels prime to 5 in both large regions. The calculations below concern only mixed prices in region 1 and the high and pure bounds there.

## Suppressing two targets with a common digit

On the entire region 1, the binary and ternary conditions of 70 and 210 hold. At digit $G$ both contribute an individual length $1/7$ to the pair loss. Elsewhere neither does. Treat them as one compulsory event carrying two targets. Use this refinement for the tests with $1000\delta_7\le714$ and ordinary mixed prices for any other tests.

In the [singleton construction](../rederive339/README.md#singleton-loss-and-spare-capacity), let $A$ be the sum of singleton lengths at 5 in the current sublist. This may be smaller than $a$ on prefixes. Write $C$ for the number of other targets of exact low type $5\cdot7$, and put

```math
\lambda=4/25,\qquad L=(\delta_5-A)_+/\lambda.
```

Spend the first $\gamma_5\lambda\min(1,L)$ of spare capacity on the digit $G$. Then spend any remainder in the usual way on the other targets, reducing their upper masses by at most $\gamma_5\lambda$ each. Multiple restrictions on one digit require only the strongest bound. When $L>0$ the available capacity before these reductions is at least $1+\gamma_5\lambda L$. The reductions therefore permit mass one. At every physical cell the rank-zero discount $H_5$ is valid as before, and it vanishes if there is spare capacity on the full physical list.

The obligatory event has the ordinary upper mass $\gamma_5/5$ less the assigned reduction. This is at least $\gamma_5/25$. Its two contributions are therefore both included at ranks at least two of 5. Let $f(x)$ interpolate the [pair loss](../rederive339/README.md#pair-loss) at rank one as a function of the number of targets, with the other inputs there fixed. The compulsory event can be inserted as a single input in the interval argument since bundling two labels preserves monotonicity and increasing differences. After replacing the events by initial intervals, the rank-one term divided by its width $\gamma_5\lambda$ is

```math
F(C,L)=(1-L)f(C+2)+Lf(C) \qquad (0\le L\le1),
```

```math
F(C,L)=f\big((C+1-L)_+\big) \qquad (L\ge1).
```

For the first line all other targets are present throughout rank one and the two compulsory contributions occur together on a fraction $1-L$. For the second line the compulsory event has disappeared from rank one and the other targets follow the ordinary interpolation.

### Increasing differences before compression

For fixed $A$, $F$ is increasing and convex in $C$. Its increments in other pair inputs increase with $C$ and with one another, by the pair bound and interpolation with fixed nonnegative weights. As $A$ increases, increments in $C$ or any other pair input are nondecreasing. In the first line the weight shifts from $f(C)$ to $f(C+2)$ and in the second the interpolated count increases. The two formulas coincide at $L=1$.

It remains to check convexity in singleton lengths of

```math
 \gamma_5 (A-\delta_5)_+ + \gamma_5\lambda F(C,L).
```

While $L>1$ this follows from monotonicity and convexity of $f$. On crossing $L=1$ as $A$ increases, the slope divided by $\gamma_5$ goes from at most $f(C)-f(C-1)$ for $C\ge1$, or zero for $C=0$, to $f(C+2)-f(C)$. This is an upward or zero jump. On reaching $L=0$ the slope becomes one in the same units. The preceding slope is at most $2\gamma_7/7\le1$ by the cap condition. Hence the sum has increasing differences in all the optional inputs.

The remaining ranks keep the usual nonnegative coefficients. At rank zero a fixed discount up to $\alpha_5$ is valid for this supermodularity argument. The [discount sorting rule](../loss0100/README.md#sorting-the-discount) applies unchanged. Telescope all optional mixed labels in their stored relative order. Charge the constant from the double event to 70 and zero to 210 on these refined tests, since both classes are present. The [rank calculation](double.py) uses integers, with signed strip events for the rank-zero discount.

## High and pure bounds

On digit $G$ in region 1 the additional compulsory length at 7 is $2/7$. Off $G$, after excluding the digit of 10, at most three digits can support the measure at 5. In [the split-measure argument](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds), use

```math
 B=\big(H_7(b+2/7)-H_7(b)\big)
      \big(1-H_5-3\gamma_5/5\big)_+ .
```

In region 0 take $B=0$. Thus this calculation uses no benefit from 70 in that region. Form the high and pure products before sorting with the same binary and ternary bands. The [width audit](audit.py) checks all nine possible positions of 270 when it occurs in region 1.

## Consequences for the gaps

The [exact replay](replay.txt) gives positive margins throughout, contradicting the assumed absence of a private point in $R_0$. If 30 had digit $G$, it would cover the entire intersection of 70 with $R_0$, now impossible.

In the original coordinates the two intersections of 70 with $R_0,R_1$ are each a single class modulo 210 by the Chinese remainder theorem. The remaining odd progression modulo 6 is covered by 6. The class of 210 in $R_1$ differs from both intersections since it differs from 70 modulo 7. Each of these three classes contains a private point of the corresponding label. Every gap exposed by removing both labels is in their union.

Suppose 420 is absent. Each of the three classes modulo 210 splits into two different classes modulo 420. The two halves differ modulo 4 since $210\equiv2\bmod4$, and halves from different classes stay distinct even modulo 210. If in any one of the three classes all the private points belonged to one half, insert the class at 420 on that half. This is permitted since 421 is prime and 420 was unused. The inserted class leaves the frame, 88 and all destinations defining `333T` unchanged. In particular 420 is a mixed label, separate from the row and column deletions. The new cover would lack the required private point of the corresponding label in its specified region, a contradiction. All six halves therefore contain private points. In particular the digits of 70 and 210 both differ from that of 28 modulo 7, and $G$ differs from the digit of 60 modulo 5. Otherwise 28 or 60 would cover a whole half of the appropriate class.

### Two consequences of the half argument

* **If 420 and 630 are absent, there are at least twelve gap residues modulo 1260.** In each of the six halves above, private points must occupy at least two different residues modulo 9. Otherwise insert 420 on the other half of the same class modulo 210 and insert 630 on its single occupied third in this half. This works since 631 is prime and $\operatorname{lcm}(210,9)=630$. The two insertions remove every private point in the required region for the label in question and do not affect the defining placements of `333T`. Since $\operatorname{lcm}(420,9)=1260$, the six counts add. In particular, if 180 is in $R_1$ with digit $G$ and differs from 126 modulo 9, **neither 70 nor 210 agrees with 126 modulo 7**. Such an agreement would let 126 and 180 cover different thirds of the half in $R_1$ agreeing with 180 modulo 4.
* **If 210 agrees with 28 modulo 7, then 420 is necessary in $R_1$ with digit $G$ and a third residue modulo 7 distinct from those of 70 and 210.** The half of 210 agreeing with 28 modulo 4 is covered by 28. Removing a redundant 420 would still leave this half covered, contrary to the conclusion for 420 absent. Thus 420 is present and necessary. Move 420 onto the other half of 210 and put 210 over the former 420. The resulting cover still has geometry `333T`. Its new 210 must belong to $R_1$, have digit $G$ and differ from 70 modulo 7. If it agreed with the original 210 modulo 7 as well, the former 420 would have been contained in that original 210 and redundant.

The [finite check](thirds.py) tests the two insertions in the first assertion for all subsets of each of the 210 classes on the period 1260. It also checks the intersections with 126 and 180. All [13,440 tests](thirds.txt) use just congruences, independently of the price calculations.

## Reproduction

The 14 certificates contain 1,269 tests and 428 use the double event. The [replay](replay.txt) has 658 distinct price requests, including 268 using the double event. Its minimum normalized margin is 4587044878 in units of $10^{-15}$ in `333T-1110Y`. The [audit](audit.txt) checks 645 sets of coefficients. Use the [two external paths](../choice389/README.md#replay) and run in this directory.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 4
python3 -B audit.py
python3 -B thirds.py
~~~

Append `--fast` to the first command to use the [optional accelerator](../loss0100/FAST.md) for ordinary mixed requests. The double-event calculation uses Python integers by default.

The [independent calculation](cross.py) checks [138,556 mixed prices](cross.txt). Insert 70 and 210 first in the ordinary kernel, moving the depth of 210 at 5 to two. Combine their charges. This already agrees with the double event except at rank one when $L<1$. There the ordinary interpolation uses $f(C+1)$ in place of $f(C+2)$ in the first term. Add the following correction to each prefix before taking differences, with an integer scale that avoids intermediate rounding.

```math
\gamma_5\lambda (1-L)_+ \big(f(C+2)-f(C+1)\big).
```

~~~sh
python3 -Bu cross.py 3
~~~

## Restoring the price of 70

The [diagnostic](restore.py) keeps the 14 sets of weights, orders and rounded prices. Restore the charge of 70 on region 0 tests. It has binary valuation one and meets every such test. As a sensitivity check, keep the full charge on whole-region tests but omit the charge on tests contained entirely in one specified half. The last two columns indicate which half still pays in addition to the whole region. These choices retain the full-region price. As a further check, in each of the 117 whole-region tests in region 0, recompute the price of 70 on just the inner 64 columns of each row. This removes binary rank one from its price. The rounded price stays exactly the same in every test. Thus that change alone gives no improvement with these orders.

Let $m$ be the recorded floor, $W$ the total weight and $C$ the restored weighted price in integer units of scale $S$. An upper bound on the new normalized margin in units of $10^{-15}$ is

```math
m+1-\left\lfloor \frac{10^{15} C}{S W}\right\rfloor.
```

All [42 upper bounds](restore.txt) are negative. The largest is $-18134946943$. The calculation does not address new weights or finer estimates within the whole-region tests. Use the same price helper if appending `--fast`.

~~~sh
python3 -Bu restore.py
~~~

## Optional paired accelerator

The [integer kernel](../digit210/special.cpp) also implements the shared-digit event. Compile it as in [the distinct-digit calculation](../digit210/README.md#exact-checks), including the ordinary price helper. Append `--paired` to select this implementation instead of Python for double events. For example, from this directory run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast --paired
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast --paired --555T
~~~

Both targets enter at ranks two and above. At rank one an integer balance measures unused capacity. Up to one unit of spare capacity, interpolate between the grid maxima with $n+2$ and $n$ targets. Beyond one unit use the ordinary interpolation with $n+1$ before subtracting the spare capacity, truncated at zero. Rank zero has no extra target. The two labels are skipped in the remaining order, so the [size bounds](../loss0100/FAST.md#size-bounds) still apply. The two implementations give the same archived margins.
