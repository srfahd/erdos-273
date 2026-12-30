# Exposure after removing thirty divisors of 25200

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the four fibres](README.md#conditional-theorem). Put $M=25200$. Use the following three disjoint sets of admissible divisors of $M$.

| Set | Moduli |
|---|---|
| $T$ | 10, 28, 30, 40, 42, 60, 70, 100, 150, 210 |
| $P$ | 126, 240, 600 |
| $S$ | 112, 180, 280, 336, 400, 420, 630, 700, 1008, 1050, 1200, 1800, 2520, 2800, 4200, 6300, 12600 |

Remove every class with modulus in the table. Let $E$ be the set of residues modulo $M$ attained by integers left uncovered, and $a$ the number of absent labels of $S$ before removal. Then

```math
|E|\ \ge\ \max(68,\,64+27a).
```

The same bound holds using the number absent after any preliminary deletions from $S$ preserving coverage. This counts exposed residues. A residue covered jointly by two removed classes can contribute.

## Private residues and available labels

First pass to a subcover minimal with respect to deleting members of $S$. This leaves $E$ unchanged. Use $a$ for the resulting number absent, which can only have increased. A private residue of a label will mean a residue modulo $M$ attained by one of its private points. All counted moduli divide $M$. Consequently private residues for different labels are disjoint.

Suppose a fixed collection of private residues, for one retained label in a prescribed part of the domain, is required to have size at least $b>0$ in every such cover, including after arbitrary additions from the absent labels of $S$. Then in this subcover its size is at least $b+a$. Otherwise choose up to $a$ of these residues to leave fewer than $b$. For each chosen residue $x$ insert a different absent $m$ with residue $x\bmod m$. This covers all its representatives. Insertions cannot create private points for any retained label. None of the additions changes the frame, word, six small-region choices, orientation, or positions of 150 and 210. This proves the assertion. One may use different additions to prove lower bounds for different collections.

The [necessity of 126](../force126T/README.md), [both lifts of 40 and necessity of 240](../spot240/README.md), [necessity of 600](../locate270T/quarter.md#consequences-for-additional-moduli) and [necessity of 180](../all180V/README.md) give at least $1+a$ private residues for each of those four moduli. In particular 180 is present. Every other retained member of $S$ has at least one private residue by minimality. Thus $P\cup S$ contributes at least
```math
4(1+a)+(16-a)=20+3a .
```

## The first region

Count private residues of the seven labels in [the four-fibre table](README.md#conditional-theorem). For each quarter apply the preceding insertion argument separately to each row and lift in $D,J$ of [the trading argument](README.md#trading-a-row-for-lifts). This adds $a$ to each individual lower bound. If $G$ is outside $D\cup\lbrace F\rbrace$, keep the extra unit in the table as follows. If 70 has a private point anywhere in this quarter of $R_0$, count one. Otherwise every enlargement retains the absence of such a private point, so one can increase the baseline by one for each distinguished label before applying the insertion argument.

There are $6+5+3+3=17$ distinguished label and quarter pairs. When $G=40$ the entry of 40 itself on the first fibre is two. The [two eighths of 40](../spot240/README.md) each require a private point in $R_0$, so they actually give at least $2+2a$ together. This gains $a$ over the count $2+a$. For $G=60,F$ the entry is three, giving a gain of at least $a-1$ over $3+a$. One may also add one to the original entry of 40 before applying the insertion argument, since each enlargement has a witness in one eighth and a private point in the other. The calculation takes the larger of these two estimates. In particular the following lower bounds hold for $R_0$.

| Digit | Private residues in $R_0$ |
|---|---:|
| $G=40$ | $32+18a$ |
| $G=60,F$ | $34+18a$ |

## The second region

Each quarter in the [second witness set](../liftR1/README.md#private-lifts-in-the-progression-of-42) $B$ of $R_1$ gives simultaneous private points for 10, 42, 70 and 210, and also 28 on even quarters and 40 on quarter 1. We always have [at least two such quarters](../fiveQuarters/README.md). Independently [40 has a private point in this region](../spot40/README.md). We may also count one private point of [28 anywhere](../class40/README.md), since 28 was omitted from the first-region private count. The following bounds use the insertion argument.

1. If 70 and 210 have distinct digits at 5, count at least $2+a$ for each of the four labels, and $1+a$ for each of 28 and 40. This gives $10+6a$. If $G=40$, quarter 1 cannot belong to $B$ because 40 covers 70 there. The [distinct-digit theorem](../allRight/README.md) now puts both even quarters in $B$ in every enlargement. Each of 10, 28, 42, 70 and 210 has at least $1+a$ private residues in **each** of these quarters. With 40 this gives $11+11a$.
2. If the digits agree, 70 and 210 occupy two different cells on a common row. On a second witness the row of 10 must have private points in at least two columns by [the second grid test](../liftR1/README.md#private-lifts-in-the-progression-of-42). Moving 10 to the common row saves two cells and costs at most one if there is at most one private column. Thus 10 gives at least $4+a$ private residues across the region. With the other five labels as above the total is at least $12+6a$.

For $a\ge1$, adding the first two regions and $20+3a$ gives at least $64+27a$ in all cases. Indeed the three lower bounds are $63+32a$ when $G=40$ and the digits differ, $64+27a$ when $G=40$ and they agree, and at least $64+27a$ for the other choices of $G$. These private residues lie in $E$ because all corresponding labels were removed.

## A separate bound when all seventeen are present

It remains to consider $a=0$. Count residues exposed by removing just $T$ in $R_0$. On a first witness one may freeze every label except the distinguished rows and lifts, the cell of 70, and on even quarters the column of 28. The resulting set of pairs left by the frozen classes still satisfies the first test with these reduced counts. A successful reassignment saving a lift would also save one with all active labels available.

* On quarter 1 with $G=40$ or 60 this gives at least 16 pairs. For each of the four occupied rows, select the other four rows of the grid and erase any one lift of the remaining row. At least two columns must remain, so the row had at least three pairs. On the fifth row each of the two lifts has at least two private pairs. For $G=F$ the same three-pair argument on all five rows gives 15.
* On an even quarter at least five pairs remain. From at most four, two rows could cover two pairs and one column a third, leaving at most one cell. This would pass the grid with no lift, which is impossible.
* On quarter 3 keep the lower bound of 9, 12 or 11 from the [private counts](README.md#conditional-theorem).

In addition 40 contributes a private point in the eighth not used by the witness in quarter 1. This gives at least 36, 39 or 37 residues for $G=40,60,F$ respectively. All are covered by labels of $T$ other than 42 on $R_0$, and none by $P\cup S$.

In $R_1$ we can always count at least eleven private residues without using 28 outside this region. For distinct digits and two quarters, both are even, giving ten private residues plus 40. For three or more quarters count the four basic labels in each. For equal digits each quarter gives at least five from the four labels together, plus at least one from 28 or 40 across the two quarters, since only quarter 3 contains neither. In fact there are at least twelve in this last case. If both chosen quarters are even add two from 28. If one is quarter 1 add two private columns from 40 on that witness. If the chosen quarters are 3 and an even quarter add one from 28 and the independent private point of 40.

Thus $|E|\ge36+11+20=67$. Suppose equality holds. The entire exposed set consists of those three disjoint groups. Exactly two of its residues are private to 42, since the eleven in $R_1$ come from two even quarters in the distinct-digit case. The twenty residues for $P\cup S$ are each private to a different label.

Reassign the twenty labels bijectively to their twenty residues, each label taking the reduction of its assigned residue. All other exposed residues stay covered by $T$. Since 126 [must lie](../force126T/README.md) in $R_1$ and can be assigned any of the twenty, all twenty lie in $R_1$. None is on the old column of 42 at 7. Of the six other columns one therefore contains at least four of them. Move 42 onto that column in $R_1$. Cover the remaining at most sixteen and the two old private residues of 42 one each with distinct labels from $(P\cup S)\setminus\lbrace126\rbrace$. The other exposed residues were covered by unchanged labels, and all points outside the projection were already covered by the fixed background. This restores coverage without 126, a contradiction. Both changes preserve the word, since the class of 42 stays in $R_1$. The lower bound 68 follows.

## Verification

The [arithmetic check](exposed.py) tests divisibility, primality, the two small grid counts and the lower bounds for the possible absence counts. It also checks the 282 unordered ways of distributing twenty objects in six columns. See [the transcript](exposed.txt).

~~~sh
python3 -B exposed.py | diff -u exposed.txt -
~~~
