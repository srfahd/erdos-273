# The nineteen free assignments

Use [the hypotheses and notation of the exposure bound](exposed.md). In particular $G$ is the common digit modulo 5 of 70 and 210, and differs from that of 40. Keep the ten classes in $T$ fixed. Let $L$ be their union modulo $M=25200$, $Z=E\setminus L$ and $D=P\cup S$.

**If $|Z|=21$ then $|E\cap L|\ge 59+2[G=F]$, so that $|E|\ge80+2[G=F]$ in this case.** We also obtain a bound for one quarter which does not require $|Z|=21$.

## A placement constraint

**At least one of 280, 420 and 630 occurs with an odd residue.** Use the comparison for `555T` and orientation `111` in the simultaneous bounds on missing moduli. None of these three labels enters a compulsory physical count or correction. If all three are absent or even, allow them only odd *transformed* addresses, including nominal ones if absent. This simply restricts three maxima after summing prices at each address. Their respective reductions, rounded down separately in normalized units of $10^{-15}$, are

```math
297316712783,\qquad361147928179,\qquad233094545018.
```

The unrestricted floor is at least $-881351462776$. Adding the three reductions gives a positive floor of at least $10207723204$, impossible for a cover. This argument uses no private point or witness hypothesis.

## The fixed projection

The sets $E,L,Z$ are fixed when the labels in $D$ are reassigned. We may place the twenty labels in $D$ in **any** way covering $Z$, including omitting unused labels. Indeed $T$ covers $L$, and all integers projecting outside $E$ are covered by the fixed background outside the thirty labels. The frame, word, six small placements, orientation, 150, 210 and the common digit are unchanged.

The projection $E_T$ obtained by removing only $T$ can change. In every resulting cover $E_T\subseteq E\cap L$ because all moduli in $T$ divide $M$. By [the exposure proof](exposed.md), in the quarters $0,1,2,3$ of $R_0$ it contributes at least the following numbers, and in $R_1$ at least thirteen.

```math
\begin{array}{c|rrrr|r}
G&0&1&2&3&\text{sum}\\\hline
60&5&17&5&13&40\\[2pt]
F&7&16&7&12&42
\end{array}
```

Indeed the counts at zero absences use witnesses in the resulting cover and do not require preliminary deletions. Thus $|E\cap L|\ge53+2[G=F]$.

## An additional cell in a quarter

Suppose that one of 280 and 420, say $m$, is active throughout a quarter of $R_0$ and all residues of $Z$ in that quarter are covered by $D\setminus\lbrace m\rbrace$. **In this quarter $E\cap L$ exceeds the entry of the table by at least three.**

Take a [first witness](../fullA111V/README.md) there. Freeze all labels outside $T\cup\lbrace m\rbrace$. Every remaining pair modulo 25 and 7 gives a residue of $E\cap L$ in this quarter. Indeed it gives a residue of $E$, and every residue of $Z$ there is covered in full by the frozen classes. Thus the original $T$ positions cover these pairs. The active cell labels here are 70 and $m$. After choosing the available rows and columns and one fewer lift, at least **three** cells must remain. Otherwise these two positions suffice, contradicting [the first test](../liftR1/README.md#two-tests-on-the-same-grid).

In an odd quarter all remaining pairs lie on the rows occupied by row labels and the row $F$. Choose all but one of those rows and erase one lift in the residual row. Three cells must still remain. Thus each row contributes at least four pairs. Quarter 1 requires at least twenty residues and quarter 3 at least sixteen.

In an even quarter let $U_x$ count the remaining pairs on row $x$ outside the column of 28, for $x$ among $10,30,F$. Let $W$ count all other pairs. Choose the two rows other than $x$ among those three and the column of 28. Every residual pair lies on the unchosen row or in the cell of 70. This cell is on $F$ if $G=F$. Hence each $U_x$ is at least three if $G=F$, or two if $G=60$. Instead choose the column through one of the pairs counted by $U_x$. At most $U_x-1+W$ cells remain, so also $U_x\ge4-W$. This gives at least ten pairs for $G=F$ and eight for $G=60$. The claimed increase follows in all four quarters.

## Why nineteen labels can be permuted

Now suppose $|Z|=21$. No two members of $Z$ agree modulo any $d\in D\setminus\lbrace126\rbrace$. Otherwise put $d$ on such a pair and allocate the nineteen remaining moduli to the other nineteen residues in any order. By the [necessity of 126 in region 1](../force126T/README.md), all nineteen must lie there. They avoid the column of 42 at 7. Hence only $3\cdot6=18$ residues modulo 126 are available. Place 126 on a repeated residue and use seventeen more moduli individually, omitting a member of $\lbrace180,240,600\rbrace$ different from $d$. This contradicts [necessity of these three moduli](../private32V/exposed.md#private-residues-and-available-labels).

The original twenty labels cover twenty-one residues, so 126 covers a pair. Keep it on that pair and write $I$ for the nineteen other residues. For every bijection from $D\setminus\lbrace126\rbrace$ onto $I$, assign each class its indicated residue by reduction. Each assigned class then meets $Z$ in exactly that one residue. If three members of $I$ were originally even, assigning them to 280, 420 and 630 would contradict the placement constraint. All originally odd members lie in $R_0$ or $R_1$ since 6 covers the third odd progression.

Take any originally odd $i\in I$. If $i\in R_0$, assign 420 to $i$. It is active in the other quarter of the same half modulo 4 in $R_0$. If $i\in R_1$, assign 280 to $i$. It is active in the same quarter modulo 8 in $R_0$, since 3 does not divide 280. In either case all residues of $Z$ in the indicated quarter of $R_0$ are covered by the other labels of $D$. The preceding increase of at least three therefore applies in that quarter. At least two different quarters must receive this increase. Otherwise there is a single such quarter $Q$. Every member of $I$ in $R_1$ must then lie in $Q$ and every member in $R_0$ in the other quarter of its half. The members of $I$ have distinct residues modulo 240. Within a fixed region and quarter these residues are specified by one of two eighths and one digit modulo 5. Avoiding 10 in $R_1$ leaves at most eight choices. Avoiding 10 and 30 in $R_0$ leaves at most six. With the two possible even members this gives at most sixteen, fewer than nineteen. Summing the two increases in the fixed set $E\cap L$ proves the assertion.

## Verification

The [check](permutation.py) tests the projection counts, label choices and both forms of the placement comparison. Direct restriction of the three maxima in 102 regional tests gives floor 10207723206 in both modes. Use the [inputs and evaluators](../massV/README.md#reproduction) in separate processes with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu permutation.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "permutation-$mode.txt" -
done
~~~
