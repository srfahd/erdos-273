# An exchange for several classes at once

Assume [the same hypotheses as for the private residues](README.md#conditional-theorem). In particular $A$ is proper, 112 is odd and 336 must lie in the progression $R_1$ of 42.

## One arbitrary trace

Choose a set $S$ of $k$ distinct allowed moduli divisible by 6, other than 336, that are absent or lie in $R_1$. Require that adding or moving these classes within $R_1$ leaves the frame, word, geometry, orientation, 150 and 210 unchanged. Put
```math
L=\operatorname{lcm}\big(336,\ m\text{ for }m\in S\big).
```
Delete 112, 336 and the classes in $S$. Let $E$ be the set of residues modulo $L$ attained by at least one uncovered integer in $R_1$. A trace $T$ means any class modulo 336 in $R_1$, viewed as a subset of the residues modulo $L$.

**For every trace $T$, the set $E\setminus T$ cannot be covered using one class at each modulus in $S$.** Consequently
```math
|E|\ \ge\ k+1+\max_T |E\cap T|.
```

Indeed put 112 on the reduction of $T$ and put 336 on the original trace of 112 in $R_0$. This restores all possible losses in $R_0$ and preserves the failure of the first test on each formerly failing fibre by [the column argument](README.md#the-two-exchanges). The old 112 in the remaining odd progression lies inside the frame class at 6. No class in $S$ has been removed from outside $R_1$. The new 112 covers $T$. If the other exposed residues could be covered by the available moduli, choose such classes in $R_1$ and put unused labels anywhere in that progression. This contradicts the required location of 336. For the numerical consequence, any $k$ exposed residues can be covered individually by reducing them to the $k$ available moduli.

For example, [the simultaneous placements](../proper111/README.md#conditional-theorem) and [the placement of 126](../force126T/README.md#conditional-theorem) allow the six moduli 126, 198, 330, 378, 396 and 462. They are all in $R_1$ and none specifies the fixed data. The period is 166320. After deleting the eight classes, there are at least seven exposed residues outside every trace. This applies in both branches of 270.

## Three auxiliary moduli

Use the members of $\lbrace 672,1008,2016\rbrace$ absent or in $R_1$ as $S$ and count at the common multiple 2016 even for smaller $S$. The same proof applies at every multiple of $L$. Let $T_0$ be the original trace of 112 in $R_1$. Then
```math
|E|\ \ge\ |P_{112}|+k+1+[k<3].
```

Indeed $T_0$ contains $P_{112}$. When $k<3$, choose one of the three auxiliary moduli $d$ present outside $R_1$. Restore 112 and put 336 over the old $d$ by reduction. The new 336 is outside $R_1$, contains the old $d$ and supplies its column wherever active in $R_0$. We can now use $d$ and the $k$ moduli in $S$ in $R_1$. If there were at most $k+1$ exposed residues outside $T_0$, covering them individually would again contradict the required region of 336.

In particular $|E|\ge5$ for $k\ge2$. If $k=3$ and $|E|=5$, the arbitrary-trace inequality forces every occupied trace to contain just one exposed residue. Each of the five deleted labels can meet at most one trace. All five therefore occur with distinct projections modulo 112 and one private residue each in $R_1$.

## Two refinements when classes are absent

If 672, 1008, 2016 and 448 are absent, each of 112 and 336 has private points on **all twelve lifts of its trace modulo 4032**. If 2688 is absent as well, each has private points on **all 24 lifts modulo 8064**.

Fix one trace. Its members have the form $x+336j$. To cover all lifts except one with index $j_0$, put 672 on the indices differing from $j_0$ modulo 2. Use 448 on those agreeing modulo 2 but differing modulo 4. In the second assertion use 2688 on those agreeing modulo 4 but differing modulo 8. These sets on the trace are each obtained from one class of the stated modulus, since the ratios of the least common multiples with 336 to 336 are 2, 4 and 8. The class of 448 can also reach $R_0$, where its only effect on the first test is to add a column.

Among the remaining indices, take the two other residues modulo 3 with 1008 and 2016 respectively. The latter also specifies the parity of $j_0$. This covers the complement of the chosen lift without meeting it. If that lift had no private point, the [exchange for 112 or the omission of 336](README.md#the-two-exchanges) would give a contradiction.

## Check

The [finite check](joint.py) verifies the six moduli, the transfers for arbitrary traces and the choices for each omitted lift. See [the transcript](joint.txt).

~~~sh
python3 -B joint.py | diff -u joint.txt -
~~~
