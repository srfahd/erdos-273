# Replacing 210 while keeping a class at 70

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope and normalization

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). The sole remaining word is `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. The following independent normalization applies to [all 35 geometries](../loss0100/README.md#geometry). A branch ruled out by a separate placement theorem can simply be dropped.

Fix every class except those at 70, 210, 280 and 420. If these fixed data extend to a cover, choose a completion giving the best possible location of 210 in the following order.

1. In $R_1$.
2. In $R_0$.
3. On the even integers.

Among completions with the preferred location, minimize the number of these four moduli used. Call this choice normalized. Conclusions using this priority are restrictions for an existence search. In particular we make no assertion that a non-normalized cover must obey them. The replacements leave the six geometry labels and all three binary orientation bits unchanged. They use admissible moduli since 71, 211, 281 and 421 are prime.

Let $A,D$ be the classes at 70 and 210. By [the private point theorem](../near0100/README.md) both are required, are disjoint, and $A$ has a private point in $R_1$. As $D$ has a private point it cannot lie in the odd progression covered by 6. The same theorem implies

$$
D\not\subseteq R_1 \quad\Longrightarrow\quad
A\text{ has a private point also in }R_0.
$$

Put $P_i$ equal to the private points of $A$ in $R_i$. A binary half or quarter means a residue modulo 4 or 8, respectively, within the given parity.

## Three restrictions for a normalized cover

**If 210 is even then 420 is present and even.** The class at 4 covers one half of $D$. Thus if 420 were missing, putting it on the remaining half would allow deletion of 210, which is impossible. A present class at 420 has a private point by minimality, so if odd it lies in $R_0$ or $R_1$. In that case project it onto 210 and move 420 to the remaining half of $D$. This preserves the cover and strictly improves the location of 210.

Suppose henceforth in this table that **210 lies outside $R_1$**. Use a modulus $m$ when its class is absent or agrees with 210 modulo 70. All applicable rows hold simultaneously.

| Moduli available under that rule | Necessary spread |
|---|---|
| 280 | At least two quarters |
| 420 | Both halves |
| 280 and 420 | All four quarters |

The table applies as follows.

* It always applies to $P_0$.
* If 210 is even it applies to $P_1$ as well.
* If 210 lies in $R_0$, it applies also to the points of $D$ left uncovered after removing 210 and **all** the indicated available moduli in that row. These include the private points of 210 and may include other points.

**Consequences for the digits.** When both 280 and 420 are available and $D\subset R_0$, the digits of 70 and 210 at 5 both avoid those of 10, 30, 60 and 40. They both avoid the digit of 28 at 7. Thus if the four digits at 5 of 10, 30, 60 and 40 are distinct, **70 and 210 agree modulo 5 and differ modulo 7**. With 420 alone available the same exclusions hold except for 40. Indeed 10 and 30 would cover an entire trace in $R_0$, 60 and 28 would cover a half, and 40 would cover a quarter. Two disjoint odd classes at 70 and 210 cannot agree at both 5 and 7.

## Proof of the table

Take any subset $S$ of the indicated available moduli. Let $B$ be the projection of $D$ to modulus 70. It contains every old class at a modulus in $S$. Also $A$ is disjoint from $B$. Suppose a choice of one class per $m\in S$ covers $P_0$. Replace $A$ by $B$, put 210 on $A\cap R_1$, and put the moduli in $S$ on those chosen classes. This intersection is a single class modulo 210. All old points of $D$ and the classes in $S$ remain covered by $B$. The only other points requiring attention belonged to $A$. Its nonprivate points are covered by unchanged classes by disjointness. Its private points are covered by the new 210 and the chosen classes.

This gives a cover with 210 in $R_1$, contradicting the priority even if some missing moduli were added. When 210 is even, the same construction with $P_1$ and $A\cap R_0$ places 210 in $R_0$, also a strict improvement.

For the third assertion let $D\subset R_0$. Suppose one class per $m\in S$ covers the indicated points of $D$. Keep $A$ unchanged, put 210 on $B\cap R_1$, and use $S$ on those points of $D$. Every old class in $S$ lies in $B$. The part of $B$ in $R_0$ is exactly $D$, the part in $R_1$ is covered by the new 210, and the remaining part lies in the class at 6. This again improves the location.

On either trace of $A$, and on $D$ when it lies in $R_0$, one quarter is contained in a single class at 280 and one half in a single class at 420. The latter follows since $\operatorname{lcm}(210,4)=420$. Any proper subset of the four quarters lies in a union of one half and one quarter. These facts give all three rows.

## A normalization involving 280

Return to **any** of the three possible locations of 210 in a normalized cover. Suppose the private points of 70, taken together, occupy one quarter modulo 8. This quarter cuts $A$ in one lift $E$ modulo 280. By the [exchange for multiples of 70](../both70/README.md#exchange-for-multiples-of-70), the class $F$ at 280 occurs. It is disjoint from $A$, since otherwise it is contained in $A$ and removing it contradicts minimality at the chosen location of 210. Thus every point of $A$ outside $E$ is covered without $A$ or $F$.

Project $F$ onto a class $`B'`$ at 70 and put 280 on $E$. This preserves the location of 210 and the number of moduli, so the resulting cover is normalized as well. The private points of the new 70 are precisely the old private points of $F$. In particular **280 is odd, has a private point in $R_1$ and differs from each of 70, 210 and any present 420 modulo 70**. Indeed $`B'`$ is disjoint from 210 by [necessity of 210](../near0100/README.md#consequences-at-210). If 420 were contained in $`B'`$ it could be dropped from the new cover, contradicting minimality. The assertion for the original 70 follows from $F\cap A=\varnothing$.

Any restriction on 70 involving only the unchanged labels transfers to the projection of $F$. For instance 280 has a private point in $R_0$ whenever 210 lies outside $R_1$, and also in [`555T` or `553T`](../both70/README.md#conditional-theorem) independently of the location of 210. In [these two geometries](../halve70/README.md) the digit of 280 at 7 must differ from that of 28. These examples use no simultaneous agreement of 70 with 28 and 40.

## A restriction without normalization

Suppose in any cover that 210 and 420 are both even and agree modulo 70. Then $P_0$ and $P_1$ each occupy both halves. If either occupies just one half, put 420 on that half of the corresponding trace of $A$, put 210 on its other trace, and put 70 over the two old even classes. As in the proof of the table this gives a cover, now contradicting the necessity of an odd 70. If one set were empty, 420 could be placed arbitrarily with the same contradiction. In particular this rules out agreement of 70 with 28 at 7 or with 60 at 5.

More generally, if 210 is even then **the table applies to both $P_0$ and $P_1$ without normalization** for every available subset $S$. The replacement would put 70 over the old even 210, which is impossible. If 210 lies in $R_0$ and all the moduli of $S$ are absent, the conclusions about $P_0$ and the private points of 210 also hold without normalization. In the first replacement the new 70 would have no private point in $R_1$, since the only old points needing its projection lie in $R_0$. In the third replacement the new 210 would be redundant since no old class in $S$ needs coverage in $R_1$.

## Finite control

The [check](audit.py) works on the common period 840, using the lower bound on coverage by the unchanged classes. It verifies all 22,050 possible even-to-odd exchanges between 210 and 420. For the table it uses representatives of the two disjoint projections modulo 70. The only other fixed coordinates in this check are modulo 4 and 6, so relabeling the pairs of digits at 5 and 7 within each parity is harmless. It verifies all 16 possible supports on four quarters, all available subsets and all compatible placements of their old classes, including absence. The [transcript](audit.txt) records 3,594 replacements concerning $P_0$, 2,396 concerning $P_1$ and 1,198 concerning $D$. The same check compares the private sets for all 38,640 exchanges of a quarter of an odd class at 70 with a disjoint class at 280. Enlarging the unchanged coverage deletes the same points from the two private sets.

~~~sh
python3 -B audit.py | diff -u audit.txt -
~~~
