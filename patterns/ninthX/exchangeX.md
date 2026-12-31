# Exchanges when the two pairs occupy different thirds

Assume [the hypotheses of the two-pair theorem](README.md#conditional-theorem). In $R_1$ let $A$ be the common third of 126 and 378, and $B$ the common third of 198 and 396. Here a third is one residue modulo 9 within $R_1$. **Throughout this note suppose $A\ne B$.**

Write $I=\lbrace126,378\rbrace$, $J=\lbrace198,396\rbrace$ and $M=\operatorname{lcm}(378,396)=8316$. For $m\in I\cup J$ let $P_m$ be the set of residues modulo $M$ containing private points of $m$ in the full cover. A private point belongs only to its own class.

## Exchanging one class from each pair

**Either both classes of $I$ have private points in at least two residues modulo 396 each, or both classes of $J$ have private points in at least two residues modulo 378 each.** There are at least six distinct private residues modulo $M$ among the four classes.

Indeed all four classes are disjoint. The two pairs occupy different thirds and the two members within a pair differ at 7 or 11 by [the two-pair theorem](README.md). Each class has a private point by the results at [126](../force126T/README.md), [378](../exterior60V/README.md) and [198 and 396](../nextX/README.md).

Take $i\in I$ and $j\in J$. If all the private points of $i$ agree modulo $j$ and all those of $j$ agree modulo $i$, put each class over the private points of the other. Nonprivate points of the removed classes remain covered by unchanged classes by disjointness. But each moved class is now in a different third from its unchanged partner. This contradicts the two-pair theorem. All exchanges here preserve the frame, word, geometry, orientation, the placements of 150 and 210 and the parity of 270. The conclusions of the two-pair theorem therefore apply afresh.

Since $i\mid378$ and $j\mid396$, a failure of both alternatives would permit this exchange. Private residues of different classes are distinct since all four moduli divide $M$. The asserted count follows. Taking $(i,j)=(126,198)$ also shows that either 126 has private points with different residues modulo 11 or 198 has private points with different residues modulo 7.

### Using both classes on one side

If the private points of 126 and 378 together have only one residue modulo 11, then **the private points of 198 cannot be covered by one residue modulo 7 and one residue modulo 378**. Otherwise place 198 over all the private points in $A$. Within $B$ a single residue modulo 7 specifies a class modulo 126, so 126 and 378 can cover the old private points of 198. This separates 198 from 396. In particular 198 must have private points in at least three residues modulo 378.

Similarly, if the private points of 198 and 396 together have only one residue modulo 7, those of 126 cannot be covered by one residue modulo 11 and one residue modulo 396. Move 126 to $B$ and use 198 and 396 in $A$. Hence in this case 126 has private points in at least three residues modulo 396.

## Three auxiliary labels

Use $S=\lbrace756,4158,8316\rbrace$. These are admissible since 757, 4159 and 8317 are prime by trial division up to their respective square roots. Each divides $M$. No original location or parity is required for a member of $S$.

Suppose $k$ of the three are absent. For $i\in I$ and $j\in J$ write $d_j(P_i)$ for the number of residues in $P_i$ outside its most populated residue modulo $j$. Then

```math
d_j(P_i)+d_i(P_j)\ge k+1.
```

Otherwise exchange the two classes over the chosen most populated residues. For each remaining private residue modulo $M$ use one absent label on its projection to that modulus. This covers the full residue and gives the same contradiction as before. In particular $|P_i|+|P_j|\ge k+3$. Each of the four sets also has size at least $k+1$, since otherwise the absent labels alone could replace its compulsory class.

A useful second bound is $|P_m|\ge k+2$ if 8316 is present **outside the third of $m$**. Put $m$ on the projection of the old 8316. The old classes were disjoint. Use 8316 and the absent labels to cover the private residues of $m$ if there are at most $k+1$. The new class at $m$ is either outside $R_1$ or in a different third from its unchanged partner. Both are impossible. Mere disjointness within one third would not justify this step.

## Removing all seven classes

Let $E$ be the set of residues modulo $M$ containing a point exposed when **all seven** labels in $I\cup J\cup S$ are removed from the original cover. Delete redundant auxiliary classes one at a time until every remaining auxiliary has a private point. Let $k$ count the absent auxiliaries at that stage, including original absences. Then

| $k$ | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Lower bound for $\lvert E\rvert$ | 9 | 12 | 14 | 18 |

The private sets in the following count refer to the current cover and can change after a replacement. The set $E$ stays fixed because all seven labels are removed in defining it. Each private residue of any of the seven in the current cover belongs to $E$ and is private to no other one of the seven. All seven moduli divide $M$. The four principal classes contribute residues in $R_1$, while no such restriction is made on the auxiliary contribution.

If 8316 is present, it is outside at least one of the two thirds. Two principal classes therefore contribute at least $k+2$ each and the other two at least $k+1$ each. Including the $3-k$ private auxiliary residues gives $9+3k$ in total.

If 8316 is absent and some present auxiliary has a single private residue modulo $M$, replace that auxiliary by 8316 on that residue. This preserves coverage, as the new class is contained in the old one and covers all its private points. The other auxiliaries and all four principal classes retain their private points, and the two thirds are unchanged. The preceding argument applies with the same $k$. Otherwise each present auxiliary contributes at least two residues, giving $4(k+1)+2(3-k)=10+2k$.

For $k=3$ there is a further restriction. In each half modulo 4 the private points of 378 must occupy at least three digits modulo 11. Otherwise 756 covers the opposite half of the class at 378, and 4158 and 8316 cover the at most two remaining digits in the chosen half. Indeed $756=2\cdot378$, $4158=11\cdot378$ and $8316=22\cdot378$. This would make 378 dispensable. Thus the four principal classes contribute at least $6+3\cdot4=18$ residues.

### Residues within the progression of 42

**In $R_1$ alone the lower bounds are 8, 11, 14 and 18, respectively.** If the minimal choice has all present auxiliaries in $R_1$, every residue in $E$ lies there. Otherwise let $t\ge1$ count the present auxiliaries outside $R_1$. The last of these in the list $(756,4158,8316)$ is a multiple of at least $t+1$ principal moduli, since the three entries are multiples of two, three and four of them respectively. For each such principal modulus $m$ the exterior exchange gives $|P_m|\ge k+2$. Indeed move $m$ onto the projection of that auxiliary outside $R_1$, freeing it together with the $k$ absent labels. Counting only the auxiliaries inside $R_1$ now gives at least

```math
4(k+1)+(t+1)+(3-k-t)=8+3k
```

residues there. Here $k\le2$ since $t\ge1$.

### Equality at nine

If $|E|=9$, all three auxiliaries are present and have private points. The four principal classes contribute exactly six residues. The exchange of one class from each pair excludes a singleton set on each side simultaneously. Consequently the two classes on one side contribute a single residue each, and both on the other side contribute two each. With the three auxiliary residues this gives five singleton residues. They and the two doubletons exhaust $E$.

**The five singleton residues are in the same third and are pairwise distinct both modulo 7 and modulo 11.** Indeed the five corresponding labels can be permuted freely over those five residues by projection, leaving the two doubletons covered. Both singleton labels from the same principal pair must always occupy the same third. Any two of the five residues can be assigned to these two labels, proving the common third assertion.

Call 126 and 198 the base labels of the two pairs. On a given third they specify one digit at 7 and at 11 respectively. If two singleton residues agree at the prime of the singleton pair, its base label can cover both. Put the three auxiliary labels over the other three singletons and omit the compulsory partner. If two agree at the other prime, move the base label of the doubleton pair over them. The five singleton labels can cover the other three singletons and the two former residues of this base label, one each. Its partner stays in the opposite third. Each construction covers every residue of $E$ and contradicts a necessary condition.
