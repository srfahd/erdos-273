# Lifts modulo 25 with 150 and 210 in opposite progressions

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$ and 210 lies in $R_1$. Write $a_m$ for the residue at $m$. Use the [orientation bits](../even210/README.md#physical-lengths) $s,h,p$ and number the four odd quarters modulo 8 by $q=0,1,2,3$ so that 28 occupies even $q$, 40 occupies $q=s$, and 60 and 100 use parities $h,p$ respectively. All statements apply in particular to `555T`.

* There is a fibre of $R_0$ with simultaneous private points of 150 and **all** other active labels of types 5 and 25 as defined below. If 150 has only one private digit at 7 there, **every** active type 35 label on a different row from 150 has a private point there.
* In orientation `101`, if $a_{150}=a_{60}$ modulo 5, **100 has a private point in $R_0$**, on the same fibre as private points of 150, 10 and 30. In particular $a_{100}\ne a_{30}$ modulo 5. If also $a_{100}=a_{40}$ modulo 5, then **600 must occur, be odd and have a private point**. This last assertion also holds with $a_{150}=a_{40}$ modulo 5 in place of the second equality.
* In orientation `111` a witnessing fibre for 150 on the quarter of 40 requires four distinct digits at 5 for 10, 30, 40 and 60. Both 100 and 150 must use the fifth digit, with different lifts modulo 25. On such a fibre at least one of the four singleton labels has at least $1+\lceil 3k/4\rceil$ private digits at 7 even after excluding any one of its lifts, where $k$ counts the active labels of type 35.
* In $R_1$ there is a fibre with simultaneous private points for 70, 210 and every active label of types 5, 7 and 35, including 280 and 420 whenever active there. If 100 is active and covered by an active type 5 label, **each** active type 35 label has private points in at least two different lifts modulo 25 there. Further restrictions on the quarters of such fibres are given below.

The two witnesses can be different. The statements constrain covers without excluding either orientation.

## Two tests on the same grid

Use the [fibre conventions](../cellGrid/README.md#conditional-theorem). Thus $B$ is a residue class modulo $2^a3^b$ with $a\ge3$, $b\ge1$ and the modulus divisible by every binary and ternary part of the finite cover. Use only labels present in the cover and in the mixed price list. Their type is the factor remaining on removing all powers of 2 and 3. Allow the following four types to vary on $B$ when their binary and ternary conditions hold there.

| Type | Count | Set covered on the grid modulo 25 and 7 |
|---|---|---|
| 5 | $r$ | A row, one digit modulo 5 |
| 7 | $t$ | A column, one digit modulo 7 |
| 25 | $l$ | A lift, one residue modulo 25 |
| 35 | $k$ | A cell, one row and one column |

Let $V$ consist of the pairs modulo 25 and 7 attained on $B$ by at least one integer uncovered by all other labels. This retains the effect of every high label. For sets $S,T,P$ of rows, columns and lifts, remove from $V$ their union, project to the grid modulo 5 and 7, and write $N(S,T,P)$ for the number of resulting cells. These cells require exactly that many type 35 positions after the indicated choices.

There is a fibre of $R_0$ satisfying the first test below, and a fibre of $R_1$ satisfying the second. In each test the inequalities hold **for all** choices with $|S|\le r$, $|T|\le t$ and the indicated bound on $\lvert P\rvert$.

| Progression | Bound | Test | Comparison |
|---|---|---|---|
| $R_0$ | $\lvert P\rvert\le l-1$ | $N(S,T,P)\ge k+1$ | [Missing 150](../odd150all/README.md#comparison) |
| $R_1$ | $\lvert P\rvert\le l$ | $N(S,T,P)\ge k$ | [Missing 210](../even210/README.md#physical-lengths) |

Indeed if no such fibre exists in the indicated progression, choose a failing triple of sets independently on each of its fibres. The remaining cells can be assigned to the available type 35 positions, which number $k$ or $k-1$ respectively. Assign the rows, columns and lifts to their positions and fill any unused positions arbitrarily. This still covers all integers on each fibre after omission. The omitted label, originally odd, is absent from both large regions in the comparison. The other progression and the small regions retain their coverage.

The [local replacement argument](../cellGrid/README.md#local-replacement) permits this choice. Both comparisons mark 70 alone, so that no two labels must share a digit. Each active type 25 position still contributes one individual length $1/25$ at 5, counted with multiplicity, including the contribution of 100 where compulsory. As in the [variation of one lift](../liftGrid/README.md#selecting-the-fibre-again), the bounds condition on the binary and ternary coordinates first. There is no change to the mixed types of the retained labels, their supports in those two coordinates, their single projected addresses or the high budgets. The local choices need not form a new system of residue classes. The positive comparison therefore contradicts the purported coverage.

## Private columns in the progression of 30

Use any fibre satisfying the first test. Every active lift has a private point there since otherwise one could delete it. Every active type 5 row has a private point too. Otherwise move that row onto the row of 150 and delete 150. The new row covers all of 150, including any intersection with the old row. In particular the $r$ rows are distinct and all the $l$ lifts are distinct and outside them.

Take $S,T,P$ to be the original choices, let $u=N(S,T,P)$ and let $e=k-u\ge0$. Reserve one actual type 35 position on each of the $u$ projected cells. Let $w_x$ count the remaining positions on row $x$, so $\sum_x w_x=e$. For a lift on row $g$, dropping the lift adds at least $e+1$ cells, all on row $g$. Among these at most $w_g$ may be covered by actual type 35 positions. Thus this lift has at least $e+1-w_g$ private columns. If it has just one, every spare position is on $g$. Every type 35 position off $g$ is then the only one on its projected cell and has a private point. The subtraction allows joint coverage by a lift and a position on its own row.

Let $d_g$ count the original projected cells on a row $g$ bearing $j\ge1$ lifts. For any actual type 5 row $x$, **even after excluding any $j-1$ of its lifts**, its private points must occupy at least

```math
1+e+d_g-w_x
```

columns. Move row $x$ to $g$, discard the $j$ lifts on $g$ and substitute the $j-1$ specified lifts on $x$. Exactly $u-d_g$ projected cells remain outside $x$. The first test requires at least $k+1$ overall. On $x$ at most $w_x$ of these cells can meet old type 35 positions, proving the bound.

For $s=p=1$ the following labels are active in $R_0$, in addition to 10, 30, 70 and 150 throughout. The table only records 28, 40, 60 and 100.

| Orientation | $q=0,2$ | $q=1$ | $q=3$ |
|---|---|---|---|
| `101` | 28, 60 | 40, 100 | 100 |
| `111` | 28 | 40, 60, 100 | 60, 100 |

In `101` the agreement of 60 and 150 at 5 excludes both even quarters for the first test, so 100 must have a private point with the asserted properties. In `111` the quarter $q=1$ requires four distinct rows and at least two lifts on the one remaining row $g$. Here $k+1\le7-t$ by the first test with these rows, $d_g=u$, and some singleton row $x$ satisfies $w_x\le\lfloor k/4\rfloor$. The bound gives the stated multiplicity for that same row under every exclusion of a lift.

## Two quarters in 555T

In geometry `555T` and all eight orientations there are first-test fibres in **at least two different quarters**. Indeed suppose they all lie in a single quarter. Keep the actual 150 in that quarter and use the failing choices of the first test everywhere else in $R_0$. This retains 150 on precisely the support of the [quarter comparison](../quarters150/README.md), separately from the real 600. Only labels of the original low types vary, and the two individual targets of that comparison in $R_1$ are unchanged. The same local argument gives its contradiction.

In particular, for `555T` and `101` the hypothesis $a_{150}=a_{60}$ modulo 5 forces witnesses in **both** $q=1$ and $q=3$. The quarter $q=1$ therefore gives the following stronger conclusions.

* The digits of 10, 30 and 40 at 5 are distinct. Neither 100 nor 150 can use any of them, and 100 and 150 have different residues modulo 25.
* If 100 and 150 have different digits at 5, **10, 30, 40, 60 and 100 then use all five digits**. No other type 5 position can be active on this witnessing fibre. The digit of 70 at 5 lies among those of 40, 60 and 100 by [its private point in the progression of 30](../both70/README.md#conditional-theorem).

In `111`, if $a_{150}=a_{60}$ modulo 5, both $q=0$ and $q=2$ must have such a witness since the other quarters contain 60.

## Private lifts in the progression of 42

Fix any fibre satisfying the second test. Keeping the original lifts gives the [ordinary cell test](../cellGrid/README.md#without-a-pair). Hence all active labels of types 5, 7 and 35 have private points. The active type 35 positions occupy $k$ distinct projected cells. Every active singleton row has at least as many private columns as the largest number of these cells on one row, and likewise with rows and columns exchanged.

Suppose $i$ active type 25 positions are covered by the actual singleton rows. Each of the $k$ cells must have private points in at least $i+1$ different lifts. Otherwise put the $i$ positions on the lifts supporting the private points of one such cell, remove the cell and keep the remaining positions. The old $i$ positions lie entirely in unchanged singleton rows, so no joint intersection is lost. This would give a covering with $k-1$ cells. In particular $i\le4$. When $s=p=1$ and $q=1$, agreement of 100 and 40 at 5 gives $i\ge1$.

## Concentration and exchanges

If all first-test fibres lie in one quarter $Q$ and 600 is absent or even, in the missing-150 comparison put 600 over 150 in $Q$. This is a class modulo $\operatorname{lcm}(150,8)=600$. On the other quarters use the local choices after omission of 150. The old 600 had no effect there. On the small parity the class at 150 can cover the old 600 by projection, or have a nominal address if 600 was absent. Thus we still have coverage, contradicting the same positive comparison. Both labels have admissible addresses in their indicated regions, with 600 unrestricted. In `101` under the two equalities of the theorem, $q=0,2$ and $q=1$ are excluded because respectively 150 and one of 100, 150 are covered by singleton rows. Thus $Q=3$. The equalities do not involve 600, so deleting a redundant 600 gives the same contradiction. This extends [the earlier exchange](../odd150all/README.md#exchanges).

For the second test there are two parallel consequences.

* If the witnessing fibres in $R_1$ all lie in one half, 420 cannot be absent or even. Use 420 over the old 210 on that half and use 210 over any old even 420. The relevant least common multiple is $\operatorname{lcm}(210,4)=420$.
* If the witnessing fibres in $R_1$ all lie in one quarter, 280 cannot be absent. If even, **it must have private points in both small progressions**. Otherwise cover its old private points in the one small progression by 210, taking a nominal address if there are none. This is possible since the old 280 fixes the residues modulo 70, and adding one progression modulo 6 specifies a class modulo 210. The remaining even progression is already covered by the frame. Put 280 over the old 210 in the indicated quarter by retaining its digits at 5 and 7 and prescribing that quarter modulo 8. This recovers the missing cell on that quarter of $R_1$ and can only add coverage in $R_0$.

In both arguments all other fibres in $R_1$ use the local choices after omission, and the original $R_0$ coverage is retained. The labels 280 and 420 are unrestricted in the missing-210 comparison. All replacements here leave the high labels unchanged.

For instance assume $s=p=1$ and $a_{210}=a_{28}$ modulo 7. Both even quarters are excluded, so 420 is necessary and odd. If 40 agrees modulo 5 with 70, 210, **or an active 420 in the quarter of 40 in $R_1$**, that quarter is excluded too. In this example both 420 and 280 must have private points. For 420 use the first consequence after deletion of a redundant 420. For 280 use the second after deletion of a redundant 280. The digit assumptions for each argument are unaffected by the respective deletion.

## Finite control

The [check](audit.py) verifies the projection counts, the intersection allowances, the orientation table and the supports of the exchanges. The [transcript](audit.txt) records the cases. No new weights are needed.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
