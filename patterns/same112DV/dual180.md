## The two comparisons with 270 in the progression of 42

Take the cases `0BS2` and `0CS2` of [the coincident eighths](README.md). In both, 270 is in $R_1$. Each of the two first comparisons has a negative margin. We use its individual restrictions, with the original orders, to justify a second comparison. Only the row for 180 in [the common table](supportBC.txt) is needed here.

In either case let $g$ denote the unnormalized first margin, including any credit, and $f(r)$ the weighted price of 180 at transformed residue $r$ modulo 36. Write $M$ for the maximum over its permitted addresses. These values use the same units. By [the individual placement inequality](../moreRightFV/README.md#recovering-placements), absence requires $g+M\le0$, and any actual address requires $g+M-f(r)\le0$. The [table calculation](support.py) rules out absence and places 180 on residue 0 modulo 12. Thus 180 lies in $R_0$ on the half of 28.

Its ternary restriction selects one third of $R_0$. Permute the thirds of this region together with their finer descendants to put it on third zero. This preserves the frame and every restriction used here. Both 126 and 270 are in the other progression, and the 39 earlier [address restrictions](../markSmall60V/support.txt) use divisors of 24. No further restriction from the new table is used.

On $R_0$, at binary sixteenth $t$ and ternary ninth $j$, the class of 180 adds one individual condition at 5 precisely when $t$ is even and $j$ is divisible by 3. Indeed $180=4\cdot9\cdot5$. Increase the nominal length there from 440 to 640 thousandths. This counts 10, 30, 150 and 180 with multiplicity. There is no assumption on the digit of 180. No duplicate credit is required. The clipping in quarter 1 is unaffected.

Recompute the physical coefficients and mixed prices with the same integer weights and orders as in the first comparison, requiring 180 to have transformed address 0 modulo 12. No other change is made to the allowable addresses. The two positive margins exclude both cases.

### Verification

First regenerate [the common table](supportBC.txt). The [second calculation](dual180.py) uses 156 tests in each case. Its minimum normalized floor is 12906471819 in [fast mode](dual180-fast.txt) and 12906471820 in [signed mode](dual180-signed.txt), in units of $10^{-15}$. The [physical audit](audit180.py) checks the intersection with 180 by lifting each physical cell to a residue modulo 864. It checks [5,760 cells, including 648 incidences of 180](audit180.txt), with multiplicity.

~~~sh
python3 -B support.py "$NOTE25" "$UPDATE" --signed BC | diff -u supportBC.txt -
for mode in fast signed
do
    python3 -Bu dual180.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "dual180-$mode.txt" -
done
python3 -B audit180.py | diff -u audit180.txt -
~~~
