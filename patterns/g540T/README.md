# The ninth of 540 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` suppose 180 and 540 lie in region 0, the progression of 30 modulo 6, and 280 uses the common digit $G$ of 70 and 210 modulo 5.

**Then 540 uses $G$ in the half opposite 28, on a ninth $W$ disjoint from both the third $T$ of 180 and the ninth $Y$ of 270.**

## Physical positions

Use the [physical sums at 240](../last240T/README.md), the [positions of 250 and 750](../p240T/README.md), [420](../locate420T/README.md) and [280](../locate280T/README.md). In $x=2q$ use octant 0 at 112, quarter 1 at 40 and octant 3 at 240 after the [permutation of octants 3 and 7](../locate420T/README.md#locations-and-lengths). Leave 400 unrestricted. Take the maximum at 336 for each high and pure coefficient over the four even octants. For the summed prices retain 420 in region 1 at residues 4 and 10 modulo 12 and 280 at residues 0 and 4 modulo 8.

Number the ninths in region 0 by $y=0,\ldots,8$, with $Y$ at zero and $T$ at $y=1\bmod 3$. For $540=4\cdot27\cdot5$ use half $h$ of $q$ and ninth $W$. Thus the allowed residue modulo $\gcd(540,24)=12$ in the summed prices is $6h$. Mark 540 by adding 200 on that half and ninth. The full compulsory sum at 5 in thousandths becomes

```math
 A=456+40[q\text{ odd}]+200[q\ne7]
    +200[y\in Y\text{ or }(q\text{ odd and }y\in T)]
    +200[q=h\bmod2][y\in W],
```

where $q$ denotes an octant. Only membership in $Y,T,W$ enters the sums on each row. Within $T$ all three choices are equivalent for the sorted bounds. Outside $Y\cup T$ the five choices $2,3,5,6,8$ likewise give identical multisets, including choices in the third containing $Y$.

## Comparisons

Use [joint compression of 70 and 280](../child280T/README.md) on $Y$ and, for tests confined to the odd half, also on $T$. In the latter tests 280 has no physical charge. The weights on the kernel of ternary depth two are $1/6$ and $4/6$ respectively, with one adjustment in EG below.

* **EY** uses $h=0$ and $W=Y$. The excess $(A-1000)_+$ on even octants of $W$ is 56.
* **OT** uses $h=1$ and $W$ in $Y$ or $T$. The excess on octants 1, 3 and 5 of $W$ is 96.
* **EG** uses $h=0$, $W$ outside $Y$ and digit $G$ at 540. On tests confined to even $q$ omit 70 and 280 together over $W$ in addition to $Y$, since 540 supplies the full digit there. This omits 18 of 81 rows instead of nine. After compression the inner 27 rows retain both targets where their binary intervals permit them. The 54 outer rows use weight $18/54=2/6$ on the shortened kernel. Whole-region tests use only $Y$.
* **EF** has the same half and ninth as EG, with 540 on any digit other than $G$. On even octants in $W$ its digit is either a whole digit already covered by 10, 30 or 60, or the fifth digit $F$. Inside $F$ the child of 150 and the two disjoint leaves of 250 and 750 together have length 56. This gives overlap at least 56. Take credit 56 since $A=856$.
* **OF** uses $h=1$, $W$ outside $Y\cup T$ and any digit other than $G$. On octants 1, 3 and 5 in $W$, 10 and 30 are active, and 40 or 240 covers the third whole digit. Inside $F$ the distinct child of 100 adds another 40. Take credit 96 since $A=896$. Use no credit in octant 7.

In EF and OF apply the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) before compression. In a region 0 test of octants $B$ and cap $i/1000$ the additional demand per unit area is the sum of indicated credits divided by $9\lvert B\rvert(1000-i)$. No cell receives both overlap and excess credit.

## Verification

The [verifier](verify.py) uses [20 files](replay.txt) for **32 positive comparisons**, 2,758 tests and 1,030 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **45,698,327,232**. Each line gives the case, parity string at 112, 352 and 448, test count, double-event count and margins. Paired margins refer to $W=0,1$ for OT and $W=1,2$ for EG and EF.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` together with those flags for the direct Python comparison on virtual prices.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
