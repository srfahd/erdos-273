# A simultaneous restriction on eight more pure moduli

Use the [same hypotheses and private cells](README.md#conditional-theorem) with $P=62208$. Write

```math
D=\lbrace432,576,1152,1296\rbrace,\qquad
T=\lbrace2592,3456,3888,10368\rbrace,\qquad J=D\cup T.
```

Every member of $D$ already occurs in a small region by [the previous support table](../markSmall60V/support.txt).

* The small-region classes in $J$ have at least **372 distinct private cells**. Together with [the first six classes](README.md#private-cells) the bound is **759**.
* At least one of 2592, 3456 and 10368 occurs in a small region. In tags of type F, 2592 does so. At least two of 3456, 3888 and 10368 occur somewhere.
* The classes at 432 and 576 are disjoint. They and at least one of 1152 and 1296 form a pairwise disjoint triple. In particular 432 and 576 have different residues modulo 144.
* Both 576 and 1152 are disjoint from 256. In region 3 each of 432, 576 and 1296, if present there, has transformed residue 7 modulo 8. In region 5 the class at 576, if present there, occupies the other residue modulo 9 from 108. The same holds for 1152 outside tags of type D.

## Deficit in cell units

Return to the [joint comparison at four positions](../batch420DV/README.md#proof) with its **original** domains. Use the archived `placements` list in the tags beginning with 0 and `q` in the tags beginning with 3. Let $b$ be the [archived base floor](../batch420DV/cuts.json). It includes minimization over the joint choices and rounding down. Ignore every nonnegative gain. Use the placement of 462 in $R_1$ from [the separate proof](../bothDV/README.md) when bounding large-region charges below.

Write $W$ for the sum of regional test weights and $W_z$ for the sum restricted to region $z$, including the weighted test for $z=3$. Put $L=\min(W_3,W_5)$. Measure savings in units of $L/P$ before normalizing the gap by $W$. Their total cannot exceed

```math
d=\frac{-bWP}{10^{13}L}.
```

The [calculation](pure.py) gives $d<22$ throughout, $d<18$ in B and C, and $d<11$ in F.

Each member $m$ of $J$ divides $P$ and has address modulus 144. The maximum over permitted addresses in the original comparison pays at least $W_z/m$ for each small region $z$, since the address is permitted there and the pure test prices are at least $1/m$. An absence therefore saves at least $P/m$ units.

For placement on the large parity the charge is at most $(1-\lambda)L/m$, where $\lambda=46/100$ for the tags beginning with 0 and $48/100$ for those beginning with 3. The verifier bounds the sorted pure coefficient in each large test by the largest physical pure coefficient over the test. This is valid for both a maximum and a mean. It enumerates the [eighteen choices](../batch420DV/README.md#proof) of the three positions at 280, 336 and 420 with 462 fixed in $R_1$. Multiply that upper coefficient by the largest of the eight values $m$ times the rounded test price before discount. Sum the weighted results at each address modulo 144, then maximize over that address. The result is at most $(1-\lambda)L$. Thus a member of $T$ outside the small regions, including an absence, saves at least $\lambda P/m$ units.

## Paying once per exposed cell

Take any subset $A$ of the actual small-region classes of $J$ and write $I=\sum_{m\in A}P/m$. Remove the classes of $A$ and call a cell exposed if some integer in it loses coverage. Let $E$ be the set of exposed cells. Each cell in $E$ lies entirely in at least one removed class, since every removed modulus divides $P$. The pure charges for $A$ may be replaced by the charge of $E$ as in [the exposure argument](../pureDistinctV/README.md#paying-only-for-exposed-residues). In region $z$ each exposed cell costs at most $W_z/P$ even in the weighted test. The saving is therefore at least $I-|E|$ units. The same upper bound on the loss applies if some of the exposed cells lie outside a test domain.

This saving is simultaneous with the large-parity and absence savings on the other pure labels. No mixed order or high comparison uses the presence of these pure labels. At most $I-|E|$ cells of $E$ have two or more incidences with $A$. Every singly incident cell in $E$ contains a private point of the unique class there.

Take $A$ to consist of all actual small-region classes in $J$. The [verifier](pure.py) tries the sixteen membership patterns of $T$ in $A$. Put

```math
K=\left\lfloor d-\lambda\sum_{m\in T\setminus A}P/m\right\rfloor.
```

A negative value excludes the pattern. All surviving patterns give at least $I-2K$ distinct private cells, with the [tag minima](pure.txt) stated above. These cells are disjoint from every private cell counted in [the first calculation](README.md#private-cells), because all fourteen moduli divide $P$. Adding the two minima within each tag gives 759 as the smallest combined bound. The same enumeration proves the small-region occurrence assertions. Two absences among 3456, 3888 and 10368 cost at least $16+6=22$ units, which proves the other occurrence claim.

## Intersections

For two intersecting classes from the small-region members of $J$, take just those two in $A$. A duplicate incidence costs at least one unit per cell, hence at least $P/\operatorname{lcm}(m,n)$ units. The same conclusion holds for an intersection of $m$ with a reserved class $n$ from [the first six](README.md#private-cells), taking $A$ to consist just of $m$. Every cell of the intersection is then unexposed.

For $(432,576)$, $(432,1296)$ and $(576,1152)$ the costs are $36,48,54$, respectively. Thus no such intersection occurs. For $(432,1152)$ and $(576,1296)$ they are 18 and 12. If both occurred, the two intersections would be disjoint by the first exclusion. Taking $A=D$ would cost at least 30, proving the triple claim.

The cost of meeting 256 is 27 for each of 576 and 1152. In region 3 the family 11 modulo 16 has only three columns left per row. A class there at 432 or 1296 would lose at least thirteen of its sixteen columns on every row it occupies. A class there at 576 would lose at least one of four. The respective costs are at least 117, 39 and 27. The remaining family is 7 modulo 8. In region 5 every small private point is 3 modulo 4 in transformed coordinates. If 576 and 108 there agreed modulo 9, they would agree modulo 36 and intersect, costing 36 units. The corresponding cost for 1152 is 18, enough outside tags of type D.

## Verification

Regenerate the [joint comparison coefficients](../batch420DV/README.md#reproduction) and [the first six counts](README.md#verification), then run

~~~sh
python3 -B pure.py | diff -u pure.txt -
~~~
