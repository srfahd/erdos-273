# The two remaining inventories and the digit of 210

Assume [the six-present case](README.md#six-present-classes). Then **180, 280 and 420 all occur**. In profile $P$ the present moduli in $S$ are precisely $400,1200,180,1800,280,420$. In profile $Q$ they are $400,1200,180,280,420$ and one of $700,1050,4200$.

Furthermore **every quarter belongs to the second witness set $B$, and 70 and 210 both agree with 60 modulo 5**. At 420 there are at least 23 private residues modulo 25200 in $P$, and at least 21 in $Q$.

## Traces in the progression of 42

We will put absent classes over the trace of 210 in specified quarters of $R_1$. Whenever this covers the whole trace in a quarter, the enlarged cover has no [second witness](../liftR1/README.md#two-tests-on-the-same-grid) in that quarter. Indeed on every such fibre 210 can be omitted using the actual remaining choices. The enlarged cover must have [at least two witnessing quarters](../closeCross/README.md). Hence covering three quarters is impossible.

For clarity, these are ordinary residue classes, chosen independently by the Chinese remainder theorem. Use their binary and ternary restrictions as specified below. Give them the digit of 210 at each of 5 and 7 present in the modulus, and when necessary prescribe one of the five lifts of its digit modulo 25. On writing the trace as $x+210j$ modulo 25200, the coordinates of $j$ modulo 8, 3 and 5 distinguish eighths, thirds and lifts, respectively. A given class at $m$ through a point on the trace covers precisely the positions agreeing with it modulo $m/\gcd(m,210)$ in the $j$ coordinate.

Here $700,1050,4200,2800,6300,12600$ have residual factor **175** after removing all factors of 2 and 3. They are outside the four variable grid types, so points they cover are removed from the fixed background's uncovered set. At $1800=8\cdot9\cdot25$ the residual factor is **25**. Its actual lift uses exactly one additional lift position on each active fibre. The other added positions have types 5, 7 or 35. After dropping 210, the actual positions thus use at most $r$ rows, $t$ columns, $l$ lifts and $k-1$ cells with the counts of the enlarged cover. Moreover [old failures of the test persist under additions](../sixReserves/README.md#monotonicity-under-additions), since the background's uncovered set can only shrink and the four counts can only increase.

The following operations will be useful.

* Put 112 and 336 on opposite eighths to cover a whole quarter.
* Put 630 and 2520 on two different thirds of a chosen quarter. The former covers that third throughout $R_1$.
* To finish the last third of a quarter, put 1008 on one eighth there. In the other eighth use five different lifts. For three of them use 2800, 6300 and 12600. Use any two available among 700, 1050, 4200 and 1800 for the others. Each can cover the assigned lift throughout the indicated eighth and third, possibly also covering points elsewhere.

## Required labels

We know that 420 occurs. Suppose 280 is absent. Use it for one quarter and 112 and 336 for a second. Cover two thirds of a third quarter by 630 and 2520. If 180 is absent, give it the remaining third on that half. Otherwise finish this third by the five-lift construction. In $P$ there are two absences among 700, 1050 and 4200. In $Q$ there is one among those three and 1800 is absent. This contradicts the two-quarter requirement.

Now if 180 is absent, we are in $Q$, with two absences among 700, 1050 and 4200. Use 112 and 336 to cover one quarter. In the opposite half cover two thirds of **both** quarters by 630 and 180. Cover the last third in one quarter by 2520, and in the other by the five-lift construction. Again three quarters are covered, proving the claimed inventories.

## Witnesses and digits

Either inventory permits covering any two chosen quarters. Use 112 and 336 for one, then 630 and 2520 followed by the five-lift construction for the other. The two remaining quarters must both have witnesses in the enlarged cover, hence also in the original one. Varying the choice gives full $B$.

Cover the two quarters of the half of 28. The resulting witness set is exactly the opposite half, so [the distinct-digit alternative](../allRight/README.md) implies agreement of 70 and 210 modulo 5. Their digits have stayed fixed. On the original witnesses [70 has a private point](../liftR1/README.md#private-lifts-in-the-progression-of-42) in every quarter. Thus it differs from 40 modulo 5 and from 28 modulo 7. It also [differs from 10 and 30 modulo 5](../both70/README.md). If its digit were that of 150, it would meet one of the 72 required private residues of 150 on the half of 28. Hence the common digit must be that of 60.

## Private residues of 420

Remove 420. Reassign 420 over 210 on one half of $R_1$ and use 112 and 336 on a quarter of the other half. Nine absent labels remain available. If they can cover all old private residues of 420 modulo 25200, the result is a cover with at most one second-test quarter, impossible. This argument uses the test in the new cover directly.

Write the old class of 420 as $y+420j$, with $j$ modulo 60. Use 630 to cover a most populated third modulo 3. Use 2520 to cover a most populated residue modulo 6 among the four residues remaining. At most six residues modulo 12 now remain since a single residue modulo 6 has two lifts. Put 1008 on a most populated one of these. These moduli impose just $3,6,12$ respectively on $j$, by division by the gcd with 420. Every estimate is an upper bound on the number left, and an empty set requires no further work.

* In $P$, starting at 22 or fewer private residues, the three operations leave at most 14, 10 and 8, respectively. Use 700 and 1050 to take the two largest of five classes of $j$ modulo 5. This leaves at most four, covered individually by the four remaining labels.
* In $Q$, starting at 20 or fewer, the operations leave at most 13, 9 and 7. At least one of 700 and 1050 is absent. Use it for a most populated class modulo 5. The remaining five labels can cover all five or fewer residues left.

This proves the stated bounds. Substituting these into the [previous table](README.md#private-residues-of-the-six-labels) raises the total number of private residues of the six labels to at least **45** in $P$ and **40** in $Q$.

The [finite check](trace210.py) verifies the trace placements on all 120 positions and checks the strip sizes on the old 420. See [the transcript](trace210.txt).

~~~sh
python3 -B trace210.py | diff -u trace210.txt -
~~~

## Excluding six present labels

The two-quarter construction works on **any** trace $x+210j$, since every incidence depends only on the differences of $j$. Consider the intersection of 70 with $R_0$. This is a class modulo 210 because $\gcd(70,6)=2$ and both conditions require odd parity. Use the absent labels to cover its two quarters in the half $H$ of 28. The [witness and digit argument](#witnesses-and-digits) has already forced the digit of 70 to be that of 60. Thus on the opposite half the class of 60 covers the entire trace of 70 in $R_0$.

The enlarged system is a cover with the same frame and geometry. Yet 70 has no private point in $R_0$, contradicting [the two-region theorem for 70](../both70/README.md). Consequently **at least seven of the seventeen moduli occur**. This applies also after any preliminary deletions from $S$ that preserve coverage. The separate private counts for the six-present case are unnecessary for this contradiction.
