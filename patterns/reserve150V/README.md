# Seventeen available moduli and private residues of 150

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

The [single comparison using missing charges](../nineV/README.md) now forces **at least nine** under the same hypotheses. The direct arguments here for six, seven and eight are earlier steps. In particular the equality cases at six and eight cannot occur.

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem). Work in word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Write $H$ for the half of 28, the two odd residues modulo 8 agreeing with 28 modulo 4. A private point belongs to just one class of the cover. Count private residues modulo $L=25200$ by taking the images of such points.

Let $S$ consist of these seventeen moduli. The second column counts **absent** moduli in a group.

| Moduli | Absent | Coordinates fixed on the trace |
|---|---:|---|
| 400, 1200 | $b$ | Binary |
| 180, 1800 | $t$ | Ternary |
| 280, 420, 700, 1050, 4200 | $w$ | Digit at 7 |
| 112, 336, 2800 | $a$ | Binary and 7 |
| 630, 2520, 6300, 12600 | $c$ | Ternary and 7 |
| 1008 | $n$ | Binary, ternary and 7 |

**[At least seven of the seventeen moduli occur](proof.md#excluding-six-present-labels).** We first derive a preliminary bound of six by considering 150, then exclude equality by covering the two quarters where 70 still needs a private point. The extra private counts under the excluded hypothesis are intermediate results.

These conclusions apply after deleting classes from $S$ as long as all integers remain covered. In particular take any subcover minimal with respect to these deletions, keeping everything outside $S$ fixed. Each remaining member of $S$ then has a private point. The private residues of these members in the subcover are exposed in the original system upon removing all of $S$. To expose those of 150 too, remove $S$ and 150 together. We do not infer that a private point after the preliminary deletions was private before them.

## Covering one trace

In every such cover [150 has a private point in each odd quarter](../fullA111V/README.md). Every member of $S$ is one less than a prime and divides $L$. None changes the frame, word, six small-region choices, orientation, or the prescribed classes at 150 and 210. Thus one may add absent members with arbitrary residues or first delete members and then reassign them, provided the resulting system still covers all integers.

Fix one quarter in $H$. Its intersection with 150 is a single class $x$ modulo 600. Write its lifts modulo $L$ as $x+600j$ for $j$ modulo 42. The three coordinates in the table are $j$ modulo 2, 3 and 7. The first two distinguish the two eighths and the three thirds, and the last distinguishes the digits modulo 7. The class of 28 already covers one entire digit, leaving a $2\times3\times6$ array of possible private residues.

For any $m$ in the table, one class through $x+600j$ covers exactly those positions on the trace that agree with $j$ modulo $m/\gcd(m,600)$. The six values in order are $2,3,7,14,21,42$. The Chinese remainder theorem therefore allows every assignment of the listed coordinates. If absent labels could cover the private residues of 150 in this quarter, inserting those classes would leave no private point there.

We must have $b\le1$. Otherwise the first group covers both eighths. Put $u=2-b$ and $v=3-t$, so $u,v\ge1$. The first two groups leave $u\times v$ positions for each digit. Necessarily
```math
w+\left\lfloor\frac{a}{u}\right\rfloor+
\left\lfloor\frac{c}{v}\right\rfloor+
[n=1,\ a\bmod u=u-1,\ c\bmod v=v-1]\le5.
```
Indeed the third group covers $w$ digits. Each batch of $u$ labels in the fourth group or $v$ in the fifth covers another digit. When the indicator is one, the unused strips on a further digit leave just one position, covered by 1008. Reaching six would cover the whole array.

Enumerating the 2,160 choices of the six counts gives at most eleven absences. The only two possibilities with eleven are
```math
P=(0,0,3,3,4,1),\qquad Q=(0,1,2,3,4,1).
```

## Six present classes

In both cases one can cover the complement of any chosen position in the array.

* In $P$ cover five other digits using three whole digits, two binary strips on a fourth digit and three ternary strips on a fifth. On the chosen digit take the other eighth, one third avoiding the position, and 1008 on the last unwanted position.
* In $Q$ first remove a third avoiding the position. Cover five other digits by two whole digits, two binary strips on a third digit and two pairs of ternary strips on the next two digits. The remaining binary strip and 1008 leave just the chosen position.

Thus every position must contain a private point of 150. There are 36 positions in each of two quarters.

Also 112 and 336 are absent. If 420 were absent, put it over 210 on one half of $R_1$. Put 112 and 336 over the digit of 210 modulo 7 on the two eighths of one quarter of the other half. On these three quarters the actual remaining choices suffice after omitting 210, contradicting [the requirement of at least two second-test quarters](../closeCross/README.md). Hence 420 occurs.

### Private residues of the six labels

Remove one present label $d$ from $S$, making twelve moduli available. The next table gives the numbers of labels used from each group to cover all 36 positions. The same construction as in the capacity inequality applies. The last column is a lower bound for the number of private residues of $d$ before its removal.

| Profile | Group of $d$ | Labels used by group | Total used | Private residues |
|---|---:|---|---:|---:|
| $P$ | 1 | (1,0,3,3,0,0) | 7 | 6 |
| $P$ | 2 | (0,1,3,2,4,0) | 10 | 3 |
| $P$ | 3 | (0,0,4,2,3,0) | 9 | 4 |
| $Q$ | 1 | (1,0,2,3,2,1) | 9 | 4 |
| $Q$ | 2 | (0,2,2,0,4,0) | 8 | 5 |
| $Q$ | 3 | (0,1,3,2,4,0) | 10 | 3 |

Indeed, if $j$ labels are used on the array, the remaining $12-j$ can be assigned one per old private residue of $d$ whenever there are at most $12-j$ such residues. Each assigned class covers that entire residue modulo $L$. This restores coverage after removing $d$ and contradicts privacy of 150 in the chosen quarter. The lower bound is $13-j$. The three group sizes among present labels are $(2,2,2)$ in $P$ and $(2,1,3)$ in $Q$. Consequently the sums are at least 26 and 22 respectively. These count distinct residues since all the moduli divide $L$.

## Verification

The [finite check](audit.py) tests primality, the intersections with the trace, and the capacity inequality against a separate enumeration of strips and single points. It checks both complements and the numbers of labels needed after one deletion. See [the transcript](audit.txt).

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~

## Further restrictions

In the contradiction argument with six classes present, [covering traces of 210](proof.md) determines the two possible inventories up to one choice among three labels. It forces $B$ to be full and $a_{70}\equiv a_{210}\equiv a_{60}\pmod5$. [The two-column argument](all156.md) gives all 156 possible private residues for 150 and another 84 for 100 in $R_0$. The sharpened lower bounds for the private residues of the six labels are 45 in $P$ and 40 in $Q$.

With [distinct digits of 70 and 210](distinct.md), at least eight of the seventeen classes must occur. Equality forces all four quarters in $B$ and at least twelve private residues **each** for 70 and 210 in $R_1$. [A calculation on six columns](density.md) then gives at least 114 private residues for 100 and 150 together. See also the [joint exposure bound](../private32V/exchange.md) with the number of absences counted across these same seventeen labels.

## Earlier search over inventories

The [strip search](seven.py) takes the absent labels passing the preliminary capacity bound, with 180 present. For each inventory it tries to cover a trace modulo 420 or 840 by placing those labels. On the trace $x+dj$ each option for $m$ fixes $j$ modulo $m/\gcd(m,d)$. The script checks every successful assignment by the original congruences. The [counts](seven.txt) are keyed by capacity and the two successes, in that order. Of 692 candidates with seven present, 606 passed the test for covering a trace modulo 420. The 86 without such a construction illustrate the limit of this method. The [comparison by charges](../nineV/README.md) excludes all 692 independently.

~~~sh
python3 -B seven.py | diff -u seven.txt -
~~~
