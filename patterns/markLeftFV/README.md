# The common digit of 70 and 210 is forced to be that of 60

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Consider a finite covering by single residue classes $a_m\bmod m$ with distinct moduli $m=p-1$, where $p\ge5$ is prime. Assume the [twelve-pair frame in case 389](../trim88/README.md#conditional-theorem) and [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and [orientation `111`](../halve70/README.md#eight-comparisons-per-geometry), so 40, 60 and 100 use the half opposite to 28. Write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 in $R_1$.

Then

```math
a_{70}\equiv a_{210}\equiv a_{60}\pmod5,\qquad
a_{70}\not\equiv a_{210}\pmod7,\qquad
a_{70}\not\equiv a_{28}\pmod7.
```

Both 280 and 420 occur with odd residues and have private points. Every private point of 70 in $R_0$ is in the half of 28, and there is at least one such point. There is no assumption on the quarter sets of witnesses or on any of the positions used below. This leaves the digit of 60 open.

## Reduction to fourteen comparisons

By [the two-digit theorem](../leftCommon40V/README.md) only the digits modulo 5 of 60 and 100 are possible for the common digit of 70 and 210. The two classes differ modulo 7. Suppose their digit is that of 100, denoted by $F$. The [location theorem](../exteriorFV/README.md) forces 270 into $R_0$ or $R_1$. The [twelve comparisons for the second progression](../markRightFV/README.md) exclude $R_1$.

In $R_0$ use [the comparison at 82 moduli](../moreLeftFV/README.md), including the exact [table of permitted addresses](../moreLeftFV/support.txt). The class at 88 occupies quarter 3, 112 occupies eighth 0 and 352 occupies a sixteenth in quarter 3. Use ninth 0 in $R_0$ for 270 and third 0 in $R_1$ for 126. Write $H$ for the half of 28. In $R_1$ both 336 and 420 occupy $H$. The class at 280 is on $H$. By [the location of 240](../digitLeftFV/README.md), 240 occupies eighth 2, 4 or 6 of $R_0$.

Let $e,i,q$ be the eighth of 240, the eighth of 336 and the quarter of 280 respectively. Interchange sibling eighths 2 and 6 to send $e=6$ to 2, or, if $e=4$, to send $i=6$ to 2. Independently permute the descendants of quarter 3 to put 352 on sixteenth 3. Transport all finer positions each time. This fixes eighth 0 and all quarters. Each divisor in the table divides 24, so all restrictions are preserved. The resulting tags `eiq` are given by

```math
(e,i)\in\big(\{2\}\times\{0,2,4,6\}\big)\cup
\big(\{4\}\times\{0,2,4\}\big),\qquad q\in\{0,2\}.
```

Use these positions also in the price maxima. In transformed coordinates use $2e,2i,6$ modulo 16 for 240, 336 and 352 respectively, and $2q$ modulo 8 for 280. No ninth of 378 is prescribed.

## The intersection of 240 and 270

Keep [the comparison in the first progression](../moreLeftFV/README.md#proof) with the same mixed prices, including clipping in quarter 1 of $R_0$ and the deletion of 270 there on its ninth. In both regions increase the individual count $c$ at 11 by one on sixteenth 3, for 352. Increase the count $b$ at 7 by one on eighth $i$ of $R_1$, for 336. Increase the individual length $a$ at 5 in thousandths by 200 on eighth $e$ of $R_0$, for 240. This last change uses only the nominal length. The four additional digit comparisons at 240 can be omitted from this deduction.

For high and pure terms use [the simultaneous marks at 7 and 11](../markRightFV/README.md#additional-marks-at-7-and-11) and [the rectangle at 462](../markRightFV/README.md#the-rectangle-of-462) with these counts. In $R_1$ the same formulas apply directly. In $R_0$ use the previous comparison wherever 280 is inactive. Where it is active mark it after 70. This again uses the same formulas, except for the following special intersection, treated whether or not 280 is active.

On eighth $e$ and ninth 0 in $R_0$ the individual lengths at 5 from 10, 30, 150, 250, 270 and 240 sum to 848 thousandths. At this cell $b=c=1$. The selected mass is at most

```math
M=\frac{152}{1000-d},\qquad d=1000\delta_5.
```

Indeed the full nominal length is at least 848 thousandths, and the [singleton construction](../rederive339/README.md#singleton-loss-and-spare-capacity) can discard any extra capacity. When the [lift reduction](../even250FV/README.md#counting-residues-modulo-125) applies, 150 and 250 exclude six of the 25 residues in $F$ modulo 125. The event width of 70 is then exactly $19\gamma_5/125=M$. Otherwise $d\le800<848$ gives width $v_5=200/(1000-d)$ without suppression. Any active mark of 280 has width $v_5$. Thus both [enlarged events](../six/events.md#suppression-order-and-events) can occupy the entire selected space, even if their actual digits differ. The auxiliary restrictions are imposed only in the full physical list. Their nominal comparison lengths suffice for the mixed prices.

With $p$ indicating activity of 280, use the pure bound

```math
M(1-B_{1+p})(1-C_0),\qquad
B_j=H_7((b+j)/7),\qquad C_0=H_{11}(c/11).
```

Here $b+1+p\le3$ so the full increment is within the cap. For high terms use just the separate factors with $H_5=1-v_5$. In particular the ordinary zero rank at 5 vanishes when $v_5<1$.

All fourteen margins are positive, contradicting $F$. This proves agreement with 60. By [the two private points of 70](../both70/README.md) its private points in $R_0$ must avoid the half covered by 60. Thus at least one lies on $H$, forcing a different column from 28 modulo 7. The claims on 420 and 280 follow from [the parity of 420](../even420V/README.md) and [the parity of 280](../small280V/README.md). No positions obtained under the supposition $F$ carry over to the remaining digit by this argument.

## Verification

First regenerate [the support table](../moreLeftFV/README.md#verification). The [verifier](check.py) uses [fourteen integer lists](weights.gz) with 2,558 tests. The smallest normalized floor occurs in `240` and is 2169195372 in [fast mode](fast.txt) and 2169195374 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [440,608 projections and 42,318 cells](audit.txt) with multiplicity. A [residue check](bitsets.py) checks [96 binary placements and 280 occurrences of the intersection](bitsets.txt), including the 19 surviving residues modulo 125 when 240 has the digit of 60. The [price check](review.py) performs a [separate integration](review.txt).

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
for script in audit bitsets
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

The [summary](check.txt) starts from [102 earlier comparisons](../common111V/README.md#following-the-common-digit). It adds 153 comparisons with 25,248 regional tests, for a combined 255 comparisons and 39,524 tests per arithmetic mode. This is a count for the listed blocks only. They include the four optional digit comparisons at 240 and both parity results. Earlier structural premises have their own verifiers in the linked directories. The replay does not establish the external estimates.

The [driver](replay.py) checks the stored tables by default. With `--full` it recomputes both support tables first, then checks the other transcripts in separate processes. The option `--skip-prices` omits the additional direct integrations while retaining the two integer evaluations and the cell audits. The option `--new-only` omits the previous 62 replays.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --full "$NOTE25" "$UPDATE" --parallel 4
~~~
