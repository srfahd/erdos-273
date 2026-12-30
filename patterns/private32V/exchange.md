# Reassigning the classes outside the ten fixed labels

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Use the [hypotheses and notation of the exposure bound](exposed.md#conditional-theorem). In particular $E$ is the projection modulo $M=25200$ of the uncovered integers after removing the thirty labels in $T\cup P\cup S$. Then
```math
|E|\ge\max(70,64+27a).
```
Here $a$ counts absent labels in $S$. The improvement from 68 to 70 uses the [new positions for distinct digits](../batchDistinctV/README.md).

## What the ten labels must do

Suppose $|E|\le69$. By [the first bound](exposed.md) we may assume that all twenty labels $D=P\cup S$ are present, each with a private residue. Let $Z$ be the set of members of $E$ outside the classes of $T$, and put $n=|Z|$. All moduli used in the reassignments divide $M$. Consequently it suffices to cover each required residue in full by one class. Outside $E$ the unchanged background covers every integer.

We record the counts in [the separate bound for zero absences](exposed.md#a-separate-bound-when-all-seventeen-are-present).

* At least 36 residues in $E$ are covered in $R_0$ by $T$ without using 42 or 210. If $G\ne40$ at least 37 are covered there. Here $G$ is the digit of 70 at 5, and 40 stands for the digit of the class at 40.
* In $R_1$ at least eleven private residues come from $T$, and at least twelve if 70 and 210 agree modulo 5. At least nine are private to labels of $T$ other than 42. Indeed for distinct digits and two witnessing quarters we have four in each even quarter apart from 42, plus 40. With three or more quarters count 10, 70 and 210 in each. For equal digits take two quarters with two columns of 10 and one each for 70 and 210, and count 40 as well.

Thus $20\le n\le22$. When 42 moves but stays in $R_1$, besides $Z$ at most $69-36-9-n=24-n$ residues require new coverage.

## Using the freedom to permute labels

If $n=20$, assign the labels in $D$ bijectively to $Z$ in any order. Since [126 must lie in $R_1$](../force126T/README.md), every member of $Z$ lies there. None is in the column of 42 at 7. Inside $R_1$ this gives at most $3\cdot6=18$ residues modulo $126=2\cdot9\cdot7$. Put 126 on a repeated residue and use at most eighteen other labels for the remaining points, omitting [the compulsory 180](../all180V/README.md). This is impossible.

For $n=21$ we can cover a pair of members of $Z$ by a single label in $D$, since the original twenty classes cover $Z$. For $n=22$ we can cover a triple by one label or two disjoint pairs by two different labels. To see this, assign each point to one original class covering it and count the savings over assigning them individually. Fix these one or two labels on their groups. With $k$ fixed labels there are $20-k$ remaining points and $20-k$ free labels. We are free to assign the latter in any order.

For **distinct digits of 70 and 210**, we can leave either 126 or 336 free. If both were fixed, put 112 on the group assigned to 336, since $112\mid336$ and 112 is then free. Now [both 126 and 336 must lie in $R_1$](../batchDistinctV/README.md). Hence by permutation every one of the $20-k$ points is in $R_1$. This argument also applies with **equal digits** whenever 126 was left free.

Move 42 to a column at 7 covering at least $\lceil(20-k)/6\rceil$ of these points. For $n=21$ this saves at least four and costs at most three old residues. For $n=22$ it saves at least three and costs at most two. Keep the fixed groups. We can now omit a free member of $\lbrace126,180,240,600\rbrace$, since at most two were fixed, and cover the remaining points individually. This contradicts [the necessity of these four classes](exposed.md#private-residues-and-available-labels). Each reassignment here keeps 42 in the same progression, hence preserves the word.

## Equal digits with 21 remaining residues

With equal digits and $n=21$, all the counts $36+12+21=69$ must be exact, so $G=40$. Quarter 1 cannot belong to $B$ as 40 covers 70 there. There are exactly two quarters in $B$, since three would give at least fifteen private residues in $R_1$. They cannot both be even. Each such quarter supplies six private residues, and 40 supplies one more in quarter 1 by [the two-region theorem](../spot40/README.md).

Thus one is quarter 3. Count two private columns of 10 and one private pair each of 42, 70 and 210 there. The even quarter supplies six private residues, and 40 supplies one in quarter 1. This exhausts the twelve.

On the witnessing fibre of quarter 3 the lift of 100 lies on the fifth row $F$, disjoint from the cell of 210 on row $G$. No private pair of 100 is available, since its private point would give an additional residue of $E$ outside $Z$. Also 210 can have only one private pair there. Move the lift of 100 onto that pair and omit the cell of 210. This loses no point of the remaining grid. The two old positions were disjoint and every old point relying on 210 alone lies in the chosen lift. This contradicts [the second test](../liftR1/README.md#two-tests-on-the-same-grid). This excludes the last possibility.

## Verification

The [counting check](exchange.py) verifies the available positions at 126, the exchange counts for all one- and two-label choices, and the final quarter counts. See [the transcript](exchange.txt).

~~~sh
python3 -B exchange.py | diff -u exchange.txt -
~~~
