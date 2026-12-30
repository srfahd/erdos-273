# A lower bound of 77 or 79 exposed residues

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the two-digit theorem](README.md#conditional-theorem). Take [the thirty divisors of 25200](../private32V/exposed.md#conditional-theorem) in $T\cup P\cup S$. Delete their classes. Let $E$ be the set of residues modulo 25200 attained by integers left uncovered, and $a$ the number of moduli in $S$ that were absent. Let $G$ be the common digit modulo 5 of 70 and 210. Write $F$ for the digit of 100 and 150. Then

```math
|E|\ \ge\ \max\lbrace77,73+27a\rbrace + 2[G=F].
```

The linear term is [already known](exposed.md). We improve the constant by exploiting the freedom to reassign many labels while preserving the original hypotheses.

## Free labels

Suppose $|E|\le76+2[G=F]$. Use [the fixed projection](permutation.md#the-fixed-projection). Write $L$ for the union of the ten classes of $T$ modulo 25200. Put $D=P\cup S$, $Z=E\setminus L$ and $n=|Z|$. Use $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. The [first count](exposed.md) gives $n\ge21$ and $|E\cap L|\ge53+2[G=F]$. The [nineteen free assignments](permutation.md) exclude 21. Thus

```math
n=22\ \text{or}\ 23,\qquad
0\le |E\cap L|-(53+2[G=F])\le23-n.
```

Every assignment of the twenty moduli of $D$ covering $Z$ gives a cover. It leaves $E,L,Z$ unchanged. Each such assignment must use all twenty labels. Indeed [126, 240 and 600 are compulsory](../private32V/exposed.md#private-residues-and-available-labels) and one absence from $S$ would already force $|E|\ge100$.

Assign each residue of $Z$ to one of the classes of $D$ covering it. Every class receives at least one. Keep the $k$ classes receiving two or more residues on their assigned groups. We have $1\le k\le n-20\le3$. Call the other $20-k$ labels free. They can be assigned bijectively in **any order** to the remaining $20-k$ residues $I$, each class taking the reduction of its assigned residue. No two members of $I$ agree modulo a free label. Otherwise it could serve both, freeing another label for omission.

## How many free residues can be even?

**At most four.** Use [the same placement comparison](permutation.md#a-placement-constraint) on the twenty labels. The unrestricted floor is at least $-881351462776$ in units of $10^{-15}$. The eight largest reductions from imposing even original parity are as follows. Each is rounded down separately.

| Label | Reduction |
|---:|---:|
| 420 | 361147928179 |
| 280 | 297316712783 |
| 630 | 233094545018 |
| 240 | 221775481626 |
| 1050 | 181245587320 |
| 336 | 171894907050 |
| 700 | 158649970500 |
| 126 | 150978509897 |

At most three of these labels are fixed. Any five contribute at least 884544456393. Assigning five free ones to even members of $I$ would thus give a positive floor. Consequently at least thirteen members of $I$ are odd. They lie in $R_0$ or $R_1$ since 6 covers the third odd progression.

## The cost of moving 42

At least eleven residues of $E\cap L$ in $R_1$ are private to labels of $T$ other than 42 in every assignment. The identities of those residues may depend on the assignment. To see the bound, take [two second witnesses in different quarters](../common111V/columns.md#counting-thirteen). In each count two private pairs of 10 and one each of 70 and 210. On an even quarter add one of 28. In quarter 1 add two of 40. In quarter 3 there must be a fifth pair among 10, 70, 100 and 210. Indeed if only four occur, the [quarter-3 exchange](../common111V/columns.md#counting-thirteen) saves a cell regardless of the number of private pairs of 42. The column of 42 does not move in that exchange. If neither quarter is quarter 1, add a separate private point of 40 there.

Write $h$ for the number of residues of $E\cap L$ covered by 42 and by no other member of $T$. Since $R_0$ accounts for at least $40+2[G=F]$ we have

```math
h\le |E\cap L\cap R_1|-11\le 25-n.
```

If $h\le2$ and at least thirteen free residues are in $R_1$, move 42 within $R_1$ to a column modulo 7 containing at least three. There are only six available columns since $I$ avoids the old 42. Keep the $k$ fixed groups. At most $|I|-3+h$ residues now need coverage. This permits omitting one free member of $\lbrace126,180,240,600\rbrace$, since at most three are fixed. The remaining free labels suffice by reduction. The word is unchanged and the four labels are [necessary](../private32V/exposed.md#private-residues-and-available-labels), a contradiction.

If $h=3$ then $n=22$ and exactly eleven residues in $R_1$ of $E\cap L$ are covered by labels of $T$ other than 42. All eleven must remain private to those labels in **every** assignment. In particular no class in $D$ can meet any of the eleven.

## If 126 is free

Every member of $I$ must lie in $R_1$ since [126 must lie there](../force126T/README.md) and can be assigned to any one. By the preceding argument we need only consider $h=3$. In this case $|I|\ge18$. The members of $I$ have distinct residues modulo 126, and only $3\cdot6=18$ are available in $R_1$ outside 42. Thus they use all eighteen. Each of the eleven private residues just found lies outside 42. We can assign 126 to the member of $I$ agreeing with that residue modulo 126, destroying its privacy. This is impossible.

## If 280 is free and 126 is fixed

No member of $I$ lies in $R_1$. Assigning 280 to it would make 280 active in the same quarter of $R_0$ with all members of $Z$ there already covered by other labels, contradicting [the three-unit increase](permutation.md#an-additional-cell-in-a-quarter). Likewise if 420 is free no member of $I$ lies in $R_0$, using 420 in the other quarter of its half. This would leave no odd members.

It remains here to treat 420 fixed. At least one of 180 and 240 is free. We show that at most eight free residues lie in $R_0$. For any such $i$ put 280 on it and take a [first witness](../fullA111V/README.md) in its quarter. Freeze all classes outside $T\cup\lbrace280\rbrace$. The remaining pairs on the grid modulo 25 and 7 project into $E\cap L$ together with at most the single extra residue $i$. They must use $i$. Otherwise the same proof as for [the additional cell](permutation.md#an-additional-cell-in-a-quarter) gives an increase of three, while at most one unit is available.

Quarter 1 is impossible. There are at most $17+1+1=19$ pairs there. With four rows, one of the two lifts and two cells we could cover any such grid by leaving a row of size at most three, contrary to the test.

In each other quarter let $b$ denote its entry in [the table](permutation.md#the-fixed-projection). On **each** first witness, freezing outside $T$ alone gives at least $b$ distinct residues on that fibre. For quarter 3 use [the odd-quarter count](exposed.md#odd-quarters). For an even quarter use [the column count](exposed.md#even-quarters) within that fibre. Explicitly, with $W$ pairs outside the three sets there, the count is at least

```math
3\max\lbrace 1+[G=F],3-W\rbrace+W\ \ge\ 5+2[G=F].
```

These sets of at least $b$ residues are contained in a fixed set of size at most $b+1$. Hence any two intersect, even across different assignments. All these witnesses share an eighth modulo 16 and a third of $R_0$ modulo 9. Indeed all points on one fibre share those coordinates and both 16 and 9 divide 25200. The same coordinates therefore hold for every $i$ in the quarter. At fixed coordinates a digit modulo 5 determines a residue modulo both 180 and 240. Since at least one label is free, the digits must be distinct. Avoiding 10 and 30 leaves three choices per even quarter, and avoiding 60 as well leaves two in quarter 3. This gives at most eight, too few.

## If 420 is free and 126 and 280 are fixed

No member of $I$ is in $R_0$, by the same argument with 420. At least thirteen lie in $R_1$. We need only handle $h=3$, when $n=22$ and 240 is free.

In every assignment exactly two quarters have second witnesses by [the private count](../common111V/columns.md#counting-thirteen). The eleven private residues outside the count for 42 are fixed. Each witnessing quarter uses at least five of them on a single witnessing fibre, or six in quarter 1. If quarter 1 does not witness it contributes the remaining one. These counts exhaust the eleven, so the two witnessing quarters are exactly those with at least five. In each, a witnessing fibre accounts for the full contribution, fixing the eighth modulo 16 as well. In particular all private points of 210 lie in these two quarters.

Assign 420 to any $i\in I\cap R_1$. On every second witness in its half, 420 must have a private point since otherwise its cell could be spared. The only possible projection of that point is $i$, since the other members of $D$ cover the rest of $Z$ and $T$ covers $L$.

If the two quarters are in different halves, each $i$ must lie in one of the two fixed eighths. With distinct residues modulo 240 and avoiding 10, at most four digits per eighth are available. If both quarters lie in one half, no $i$ can lie in that half since it would be required in both quarters. In the opposite half it must use digit $G$ by [the exchange with 420](../common111V/exchange.md#an-exchange-with-420), since 210 has no private point in that half. This leaves at most seven choices modulo 420. Both bounds contradict thirteen.

## Three fixed labels

Only the fixed set $\lbrace126,280,420\rbrace$ remains. Then $n=23$ with three disjoint pairs, which is [impossible by the lift at 600 and the row at 240](three.md). This completes the proof.

## Verification

The [check](free.py) recalculates the placement reductions and the counts for all 1560 choices of $n$ and the fixed labels before using the geometric exclusions. With [the external inputs and evaluators](../massV/README.md#reproduction) compare the [fast](free-fast.txt) and [signed](free-signed.txt) transcripts.

~~~sh
for mode in fast signed
do
    python3 -Bu free.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "free-$mode.txt" -
done
~~~
