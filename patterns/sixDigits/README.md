# Consequences of six quarter witnesses

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the six-quarter theorem](../sixQuarters/README.md) in `555T` and word `0100100`. Thus 150 lies in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and the orientation is `101` or `111`. Use the sets $A,B$ of [witnessing quarters](../fiveDigits/README.md#conditional-theorem) for the first and second grid tests respectively. The quarters are $0,1,2,3$, with 28 on $H_0=\lbrace 0,2\rbrace$, 100 on $H_1=\lbrace 1,3\rbrace$ and 40 on quarter 1. The half of 60 is $H_h$ where $h$ is the middle orientation bit. Write $a_m$ for the original residue at $m$.

The two tests can miss at most **two quarters in total**, counting a quarter missed by both twice. Hence they have at least two quarters in common. If one test misses two quarters then the other has a witness in **every** quarter. This follows by subtracting $\lvert A\rvert+\lvert B\rvert\ge6$ from eight.

## An equality on the side of 150

Suppose any one of the following holds.

* $a_{150}=a_{60}$ modulo 5.
* $a_{100}=a_{30}$ modulo 5.
* $a_{100}=a_{150}$ modulo 25.
* The orientation is `111` and $a_{100}=a_{60}$ modulo 5.

Then **every quarter belongs to $B$**. Indeed the [excluded half](../fiveDigits/README.md#when-150-is-restricted-to-two-quarters) removes two quarters from $A$. Apply the [second test](../liftR1/README.md#private-lifts-in-the-progression-of-42) to each quarter separately.

* Both 70 and 210 differ from 40 modulo 5. Their digits at 7 and that of 42 all avoid the digit of 28.
* **Every odd 280 has a private point in $R_1$. Every 420 lying in $R_1$ has a private point in each of its two quarters.** In each such quarter one and the same fibre supplies the private points of 70, 210, 42 and all other active type 5, 7 and 35 labels.
* Such a 280 or 420 differs from both 70 and 210 modulo 70. Its digit at 5 differs from that of 10 and, if active in quarter 1, from that of 40. Its digit at 7 differs from that of 42 and, if active on $H_0$, from that of 28. If an odd 280 and a 420 in $R_1$ lie on the same half then **they differ modulo 70** as well.

Every distinction follows because equality would cover a required cell by an active row, column or another cell. In particular these conclusions concern the original cover even if neither 280 nor 420 was assumed essential.

## Two quarters lost on the side of 210

Here is a test using only the actual digits and supports. In each quarter of $R_1$ mark the following positions when active there.

| Rows modulo 5 | Columns modulo 7 | Cells modulo 5 and 7 |
|---|---|---|
| 10, 40 | 42, 28 | 70, 210, 280, 420 |

Count a quarter as lost if a cell lies in a marked row or column, if two marked cells coincide, or if two marked columns coincide. Every lost quarter is outside $B$ by private points. **Three lost quarters are impossible. Two distinct lost quarters force $A$ to contain all four quarters.**

For example $a_{210}=a_{28}$ modulo 7 or $a_{42}=a_{28}$ modulo 7 loses all of $H_0$. Two losses can also arise separately. If 280 is odd with $a_{280}=a_{210}$ modulo 70 outside quarter 1 and $a_{70}=a_{40}$ modulo 5, both its quarter and quarter 1 are lost.

Whenever two quarters are lost, on first-test fibres in every quarter all active labels of types 5 and 25 have private points. In particular

1. The digit of 150 at 5 avoids those of 10, 30, 40 and 60. That of 100 avoids those of 10, 30 and 40. The two lifts of 100 and 150 differ modulo 25.
2. In `111`, **10, 30, 40 and 60 occupy four different rows and 100 and 150 share the fifth row**, by quarter 1. There every active type 5 position is one of these four.
3. In `111` when $H_0$ is lost, the row of 70 must be that of 60 or 150. Indeed 70 avoids 10 and 30 by [its private point in the progression of 30](../both70/README.md#conditional-theorem) and avoids 40 by the witness for $B$ in quarter 1.

## Transferring 420 to 210

Suppose specifically that **$a_{210}=a_{28}$ modulo 7**. The [exchange at 420](../odd150all/README.md#exchanges) forces 420 to occur with odd residue and a private point. It therefore belongs to $R_0$ or $R_1$.

If 420 lies in $R_0$, the following further restrictions hold.

* Its digit at 5 equals that of 70, and its digit at 7 differs from those of 70 and 28.
* **The original 280 is odd, has a private point, and is disjoint from both 70 and 210.**
* In `101` the row of 70 avoids that of 60. In `111`, if 420 lies on $H_1$, then **70, 420, 100 and 150 have the same digit at 5**.

For the proof put 210 over the former 420 by projection. Put 420 on the part of the former 210 in $H_1$. This is a class modulo $\operatorname{lcm}(210,4)=420$. The part in $H_0$ is covered by 28. All other classes are unchanged. This gives another actual covering with the same word, geometry and orientation, now with 210 in $R_0$.

Apply [the common digit theorem](../unionGrid/README.md#conditional-theorem) and [the half of 28 theorem](../share28/README.md#conditional-theorem) to this covering, using [the placement of 126 and 150](../jointR0/README.md#conditional-theorem). The new 210 has the old digits of 420 at 5 and 7, proving the first assertion. In `101` the simultaneous private point of 70 in $R_0$ on $H_0$ forbids agreement with 60 at 5. In `111`, if 420 was on $H_1$, its original private point forbids agreement with 60 at 5. By the two choices for the row of 70 above, it must then occupy the row of 150.

By [necessity of an odd 280](../odd280R/README.md) in the new cover, 280 is odd and has a private point. Such a point is private also in the original cover since the original 210 and 420 are covered by the new 210, 420 and the unchanged 28. Agreement with 70 modulo 70 would give containment. Agreement with the original 210 modulo 70 would give containment in 28 on $H_0$ or would contradict the original second-test witness on $H_1$. Since $\gcd(210,280)=70$, this proves the required disjointness.

## Control

The [check](audit.py) enumerates the witness counts and digit possibilities, verifies the support of the exchange and checks the conclusion on 280. The [transcript](audit.txt) records the cases.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
