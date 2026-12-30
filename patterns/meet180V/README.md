# The quarter of 88 and the locations of 396 and 420 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose **270 lies in $R_1$**. Write $a_m$ for the residue at modulus $m$.

* **88 lies on the half of 60 and in the quarter opposite 40 on this half.** Equivalently $a_{88}\equiv a_{40}+4\pmod8$.
* **420 lies in $R_0$ on the half of 28.**
* **396 lies on the half of 60 and differs from 198 modulo 9.** Both classes lie in $R_1$, and 198 has a private point on the half of 60.

The [location theorem for 180](../cross180V/README.md#conditional-theorem) puts it in $R_0$ on the half of 28. In [the product of address groups](../proper111/README.md#counting-the-remaining-address-groups), fixing these regions of 180 and 270 gives 672 symbolic tuples. The conditions on 88 and 420 leave at most $672\cdot(2/7)\cdot(1/3)=64$ of them. The placement of 396 refines these tuples further.

## The comparisons

Use the [seven domains](../batch111/README.md#seven-domains) of the first witness set $A$ and the quarter $q$ of 88. In the transformed coordinates put 180 at 0 modulo 12 and 270 at 4 modulo 6. Use [the same mixed restrictions as in the exclusion of one half](../half180V/README.md#excluding-one-half) for all other labels, subject to the refinements below.

Let $e$ denote the binary eighth of 112. Its possible representatives are 0 and 2, using the permutation of the two eighths in its quarter. Let $p$ be the quarter of 280, also 0 or 2. Transport both labels in any interchange of quarters 0 and 2. Let $w$ record the region and half of 420, with possibilities `00`, `10`, `11` in this order corresponding to residues 0, 4 and 10 modulo 12. Let $H$ be the half of 396 with possibilities 0 and 1, corresponding to 4 and 10 modulo 12. Halves 0 and 1 are those of 28 and 60.

The [case list](cases.txt) has one line per comparison, written as $A$, $q$ and a five-character suffix $eLwp$, with $w$ occupying two characters. Use the specified values also in the mixed prices, including residues $2e$ modulo 16 and $2p$ modulo 8 when specified. The placeholders 8 for $e$, 9 for $p$ and `92` for $w$ leave the earlier restrictions in force and omit the respective extra physical contributions.

Write $r,s$ for the thirds of 198 and 396 within $R_1$. The letter $L$ sets the following restrictions. Restrictions on thirds are used only for the physical counts.

| Letter | Half $H$ | Thirds |
|---|---:|---|
| `U` | Either | All |
| `A` | 0 | All |
| `F` | 1 | All |
| `B` | 1 | $r=s$ |
| `E` | 1 | $r\ne s$ |

1. The first seven comparisons exclude $q=1$ in both domains of $A$ and $H=0$ in every remaining domain.
2. For $q=0,2$ exclude `B` and both placements of 420 in $R_1$. For $q=3$ also exclude these two placements, splitting by $e$. Hence $w$ must be `00`.
3. With this $w$ exclude `E` for $q=0,2$, splitting by $e$ when $A$ is `013`. This leaves only quarter 3.
4. For $q=3$ exclude `B` for both $e$. In `013` with $e=2$ split further by $p$. This proves $r\ne s$.

## Physical counts

In $R_0$ put the third of 180 at 0. In $R_1$ put the third of 126 at 0 and write $y,v$ for the ninths of 270 and 378 respectively. By permuting thirds and then ninths within thirds use $y=0,1$ and $v=0,1,2,y+3$. Take all $H,r,s$ allowed by the case. The sorted discount bands at 5 are independent of these positions because only the ninth of 270 matters in region 1. Take maxima for the high and pure bounds and a minimum for the intersection credit in each test.

For large region $z$, binary eighth $t$, quarter $i=t\bmod4$ and ternary ninth $j$, the lengths before marking are
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[i=1]\\[1pt]
 &\quad+200[z=0][t\text{ odd}]+40[z=0][i\in A]\\[1pt]
 &\quad+200[z=0][t\text{ even}][3\mid j]+200[z=1][j=y],\\[1pt]
7b &=\min(4,[t\text{ even}]+z(1+[3\mid j]+[j=v])+[t=e]),\\[1pt]
11c &=1+z+[i=q]+z[j\equiv r\pmod3]+z[t\equiv H\pmod2][j\equiv s\pmod3].
\end{aligned}
```

Use [the support rule for 70 and 150](../half180V/README.md#physical-counts). The number of effective marks at 7 is
```math
n=\min\big(6-7b,\ 1+z-[z=0][t\text{ odd}][i\in A]+[i=p]+[(z,t\bmod2)=w]\big).
```
The last two marks come from 280 and 420 whenever specified. Keep [the pair 70 and 210](../halves02/README.md#one-pair-and-additional-marks) in region 1, dropping only additional marks if the cap binds. Use a single mark for 330 at 11 in that region. Apply [the correction for 462](../charge462V/README.md#reproduction) there, since $1000a\le648$, $7b+n\le6$, $n\ge2$ and $11c+1\le6$. In region 0 the only length above 800 thousandths is 888 on quarter 1, where $b=n=0$. Keep the earlier factor $112/200$ on the pure coefficient there.

Use [the extra weighted test](../fifth180V/weighted3.md) in region 3 where specified, adding its charges to the ordinary charges at each address before maximizing. Each comparison gives a strictly positive margin.

## A private point of 198

Suppose all private points of 198 lie on the half of 28. Put 198 over the old 396 by reduction modulo 198. Put 396 on the lift of the old 198 in the half of 28, which is one residue since $\mathrm{lcm}(198,4)=396$. This covers all private points of the old 198 as well as every point of the old 396. All other points retain a covering class. The two moved labels stay in $R_1$, so the first witness set in $R_0$ is unchanged. The new placement of 396 contradicts the half restriction just proved.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 34 comparisons, comprising 3,397 tests including 766 grouped tests. The smallest lower bound in units of $10^{-15}$ is 361,241,556 in `013-3-2B000` in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks transport, coverage, physical counts, ranks and mixed prefixes. Its remaining letters `C` and `D` subdivide $r\ne s$ according as neither or one is zero. See [the audit transcript](audit.txt).

An [independent check](events.py) tests the coverage and physical counts on [2,520 representatives and 181,440 cells](events.txt), including the correction at 462.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B events.py | diff -u events.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
