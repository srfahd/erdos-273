# Three pairs assigned to 126, 280 and 420

Use [the fixed projection and notation](permutation.md#the-fixed-projection). Suppose $Z$ consists of 23 residues and contains three disjoint pairs, one pair agreeing modulo 126, a second modulo 280 and a third modulo 420. Then

```math
|E|\ge77+2[G=F].
```

Assume otherwise. Since $|E\cap L|\ge 53+2[G=F]$, equality holds in this last bound. Put 126, 280 and 420 on their respective pairs. Call the seventeen remaining residues $I$. Assign the seventeen remaining labels of $D$ to $I$ in any order, one to each residue by reduction. The counts at zero absences in [the exposure proof](exposed.md) apply directly in every resulting cover. Thus $E_T=E\cap L$ is fixed, each quarter of $R_0$ has exactly the stated minimum and the thirteen residues in $R_1$ are all private to members of $T$.

## No free residue lies in the progression of 30

Suppose $i\in I\cap R_0$ in quarter $q$. Assign 600 to $i$. It supplies a lift throughout this quarter of $R_0$ because $600=8\cdot3\cdot25$. On a [first witness](../fullA111V/README.md) there, freeze all labels outside $T\cup\lbrace600\rbrace$. The pairs left on the grid modulo 25 and 7 give residues in that quarter of $E_T$ together with at most $i$. Indeed the other labels of $D$ cover all of $Z$ except possibly $i$.

If $G=60$ and $q$ is odd, the row of 60 already covers the cell of 70. Keep the actual positions of $T$ except for 70 and put that cell on the one possible extra pair. This saves the lift of 600. In an even quarter at most $5+1=6$ pairs remain. Two rows can cover all but at most three, since six pairs on five rows force a repetition. The column of 28, one lift and the cell of 70 suffice for the rest. Both cases contradict [the first test](../liftR1/README.md#two-tests-on-the-same-grid).

Now suppose $G=F$. In quarter 1 at most $16+1=17$ pairs remain. Four rows, two of the three lifts and one cell suffice, since some row has at most three pairs. This also saves a lift.

In each other quarter, on **every** first witness, the pairs left after freezing outside $T$ alone account for the entire quarter's share of $E_T$. Indeed in quarter 3 the four occupied rows need three pairs each by [the odd-quarter argument](exposed.md#odd-quarters). In an even quarter use [the column argument](exposed.md#even-quarters) within the witness. Each of the rows $10,30,F$ needs two pairs outside the column of 28. If these were the only six pairs, two rows, one column and one cell could cover them. Thus there are at least seven. In each case distinct pairs give distinct residues modulo $M$, proving the assertion. Consequently the eighth modulo 16 of a witnessing fibre in $q$ is fixed across all assignments.

The lift of 600 has a private point on every first witness in $q$, since otherwise it could be omitted. This point must project to $i$. Thus $i$ lies in the fixed eighth. Now assign **240** to $i$ instead. On a first witness in $q$ it is an active row, since $240=16\cdot3\cdot5$. Freeze outside $T\cup\lbrace240\rbrace$. Again the only possible extra residue beyond $E_T$ is $i$. In quarter 3 use the four available rows on $10,30,60,F$. In an even quarter use three rows on $10,30,F$ and keep the column of 28. These choices cover every pair accounted for by $T$. The cell of 70 suffices for the one possible extra pair, saving at least one lift. This excludes $i$ in the last cases.

## Conclusion

By [the bound on even assignments](free.md#how-many-free-residues-can-be-even), at most four members of $I$ are even. The class of 6 covers the third odd progression. Thus at least thirteen of the seventeen are in $R_1$. Since $E\cap L$ has exactly thirteen residues in $R_1$, [moving 42](free.md#the-cost-of-moving-42) now saves one compulsory class. This is impossible.
