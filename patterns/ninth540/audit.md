# Independent expansion for the ninth of 540 in region 1

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

This checks the [physical calculation in region 1](README.md#physical-calculation) at the stage before prices are evaluated. There are four even octants $v$ at 336, two octants $j=3,7$ at 400 and two halves $h$ at 540. The [audit](audit.py) visits all sixteen choices.

For each choice, fix the third of 126 at zero. Independently enumerate the ninths $X,T,W$ at 270, 540, 378 and the thirds $t,V$ at 198, 396. For octant $q$ and ninth $y$, form the integer tuple

```math
\begin{aligned}
A&=208+40[q\text{ odd}]+200[q\equiv1\bmod4]+40[q=j]\\
 &\quad+200[y=X]+200[q\equiv h\bmod2,\ y=T],\\
B&=7(1+[q\text{ even}]+[q=0]+[y\equiv0\bmod3]+[q=v]+[y=W])+[q\text{ even}],\\
C&=2+[y\equiv t\bmod3]+[q\text{ odd},\ y\equiv V\bmod3],\\
K&=5(1+[q\equiv1\bmod4])+[q\text{ odd}].
\end{aligned}
```

These are the sums of individual lengths scaled by 1000, 49 and 11, and the number of forbidden children off the common digit modulo 25. The two contributions in $A$ both apply when $T=X$ and $q$ is in the marked half. The audit identifies each tuple using the cell table of the verifier. For the whole binary test at depth $l=1$ it sorts cell indices within each ninth, then sorts the nine resulting row indices. It compares the **sets** of these multisets with those used by the verifier, separately for equality and inequality of $X,T$.

There are $9^2\cdot3^2=729$ choices with equality and eight times as many with inequality. They give 53 and 190 distinct matrices respectively in every one of the sixteen cases. The [transcript](audit.txt) gives $v,j,h$, the two counts of placements and the two counts of matrices.

The mixed bands use only $A$. At cap $346/1000$ the audit also checks all $2\cdot2\cdot9^2\cdot7=2268$ choices of $j,h,X,T$ and whole, half or quarter test. It expands all nine rows using the actual ninths, applies the capped loss and binary sorting, then compares the inner minimum and outer mean to those computed with $X'=0$ and $T'=[X\ne T]$. No cell has positive excess. The choice of $v$ is immaterial for these bands.

Run in this directory without external inputs.

```sh
python3 -Bu audit.py
```
