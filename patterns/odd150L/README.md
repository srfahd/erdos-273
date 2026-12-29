# An odd class at 150 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42, respectively. **The class at 150 lies in one of $R_0,R_1$ and has a private point.** Its digit modulo 5 differs from that of 10, and also from that of 30 if it lies in $R_0$.

## Proof

Use [the placement of 100](../odd100L/README.md), so 10, 22, 28, 40, 70, 88 and 100 serve both large regions. The class at 30 serves region 0, and 42, 60 and 66 serve region 1. Suppose 150 is outside these two progressions or absent. Charge it on one of the two small regions, chosen arbitrarily if it misses the free grid. Use the same [35 geometries](../loss0100/README.md#geometry), with no placement requirement on 126, 198, 210, 250, 270, 330 or 396.

Keep 100 in every order and now use its length $1/25$ in the [binary calculation](../joint0003/README.md#the-binary-calculation). The only change from that formula with $e_{100}=1$ and $e_{150}=e_{250}=0$ is that 60 lies in region 1. More explicitly, on a retained row of a large region $z$ let $q$ index the four binary quarters. Relabel to put 40 on quarter 0, and let $h,k$ index the halves of 60 and 100. Put

```math
b=200(2-z),\qquad n_q=b+200[q=0]+200[z=1][q\bmod 2=h]+40[q\bmod2=k].
```

These lengths in thousandths come from 10, 30, 40, 60 and 100. For the cap $d/1000$ at 5 put

```math
H(n)=\frac{(\min(800,n)-d)_+}{1000-d},\qquad
L=H(b),\qquad D=\tfrac12\min_{h,k}\sum_{q=0}^3 H(n_q)-L.
```

We have $L\le D\le H(800)$ by considering $h=k=0$ for the upper bound. The proof by sorting the rank-zero term therefore gives discount $D$ at binary rank one and $L$ on the remaining ranks. Pure prices use $(D+L)/2$ for binary valuation one and $L$ otherwise. Unlisted labels prime to 5 use the lower bound $L$. Both small regions keep the original prices.

The [integer calculation](replay.txt) enumerates both small destinations of 150 in each geometry. The [rational calculation](confirm.txt) maximizes its combined charge over these two destinations. The [audit](audit.txt) compares every file and checks the 4,096 nominal assignments. There are 128 checks of 35 files with 1,910 tests and 4,248 shape records. The two minimum normalized margins rounded down at scale $10^{15}$ are both 1041913134 in `551D`. The resulting strictly positive margins contradict the comparison required for a cover.

Deleting a redundant class at 150 would give the excluded case of absence. It cannot be contained in 10 or 30, which proves the assertions about digits.

## Two consequences of agreement with 100

If 100 and 150 agree modulo 25 then all points of 100 in the progression of 150 are covered by 150. Thus 100 has a private point in the other progression, by the [private point property of 100](../odd100L/README.md).

* When 150 is in $R_0$, the classes at 100 and 60 must differ modulo 20. Otherwise 60 covers the remaining trace of 100 in $R_1$.
* When 150 is in $R_1$, the classes at 100 and 30 must differ modulo 5. Otherwise 30 covers the remaining trace of 100 in $R_0$. If 150 and 60 also agree modulo 5 then 100 and 60 must agree modulo 4, since opposite halves would cover all of 150.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory. The first two commands also accept a final `--fast` with the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
