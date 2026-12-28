# Locating 150, 210 and 250 in 0100103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0100103` write $R_0$ for the progression of 30 modulo 6 and $R_1$ for the progression of 42. The class at 60 lies in $R_0$, the class at 66 lies in $R_1$, and 88 is absent or even.

**Both 150 and 210 must occur with odd residues and private points.** The only remaining possibilities are as follows.

| Case | 150 | 210 | 250 | Grids |
|---|---|---|---|---:|
| `P` | $R_1$ | $R_1$ | Odd | 27 |
| `C` | $R_0$ | $R_1$ | Absent or even | 35 |
| `F0` | $R_0$ | $R_0$ | Odd | 35 |
| `F1` | $R_0$ | $R_1$ | Odd | 35 |

The table describes necessary conditions. In particular, if 150 belongs to $R_1$ or 210 belongs to $R_0$, then 250 has a private point. The [next comparison](../case150/README.md) restricts `P` and `C` further.

## The regional comparisons

Use the [35 geometries](../loss0100/README.md#geometry), the [location of 126 in $R_1$](../force126/README.md), and the [necessity of an odd class at 100](../force100/README.md). As in those comparisons, the moduli 10, 22, 28, 40 and 70 pay on both large regions. The class at 88 pays on the small parity even when absent. Assign an absent 150 or 210 to a small region, and an absent 250 to the small parity.

In every geometry `T` excludes a small placement of 210. In `331B` and `551B` use `N`. In all other geometries use `M` and `B`, followed by either `P` or `U`. The file prefix `P` excludes the entire remaining case `P` in `333B`, `335B`, `551O`, `553B`, `553O` and `555B`. Use `V` in all geometries.

| File prefix | 150 | 210 | 250 |
|---|---|---|---|
| `T` | Any | Small | Any |
| `N` | Outside $R_0$ | Any | Any |
| `M` | Small | Any | Any |
| `B` | $R_1$ | Any | Small |
| `P` | $R_1$ | Any | Large |
| `U` | $R_1$ | $R_0$ | Large |
| `V` | $R_0$ | $R_0$ | Small |

For counting purposes take the first applicable comparison in the stated order. Each file itself permits the full set of destinations in its row. The listed charges, including 150, 210 and 250, are maximized over the respective destinations after combining all weighted tests.

### Compulsory lengths at 5

Use the [joint discount](../joint0003/README.md#the-binary-calculation) with 100 always on the large parity. In transformed coordinates put 40 on binary quarter 0, and let $h,k$ denote the halves of 60 and 100. In a large region $z$ and quarter $q$ the lower bound on the sum of singleton lengths in thousandths is

```math
 b=200(2-z)+40 e_z+8f,\qquad
 A_q=b+200[q=0]+200[z=0,\ q\equiv h\bmod2]+40[q\equiv k\bmod2].
```

Here $e_z=1$ only when the file places an actual class of modulus 150 in region $z$. This happens in region 1 for `B`, `P` and `U` and in region 0 for `V`. Use $f=1$ in `P` and `U`, where 250 is present and odd. All other flags are zero. At cap $d/1000$ put $H(s)=(\min(800,s)-d)_+/(1000-d)$. As in the preceding comparison use the discount $L=H(b)$ for binary ranks at least two and

```math
 U=\tfrac12\min_{h,k}\sum_{q=0}^{3} H(A_q)-L
```

on rank one. After sorting, the first two quarters each have discount at least $L$ and the whole sum is at least $2L+2U$. The choice $h=k=0$ has two quarters at the base length, so $U\le H(800)$. Use $(L+U)/2$ for pure labels of binary valuation one and $L$ at higher valuations. This retains the same sorting and telescoping argument. No extra discount is needed for 210.

## Verification

The [integer calculation](replay.txt) and the [second calculation](confirm.txt) give minimum normalized margins of 51253253 and 51253255 in units of $10^{-15}$ in `T-1S`. The 171 certificates contain 6,812 tests and 28,825 shape records. The [audit](audit.txt) checks the binary inequalities for all 801 possible caps, including the prices of the next stage. Among $2048\cdot4\cdot4\cdot2=65536$ tuples it accounts for 57,500 excluded tuples. It leaves 1,892 in `P` and 2,048 each in `C`, `F0` and `F1`.

If 150 or 210 had no private point, deleting it would preserve the word and frame and contradict the table. The same holds for 250 when the location of 150 or 210 forces 250 to be odd. In particular the residues of 210 and 70 differ modulo 70.

Use the [two external directories](../choice389/README.md#replay). The first two commands accept `--fast` after the worker count for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively. The audit imports the first calculation and takes the same two paths.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py "$NOTE25" "$UPDATE"
~~~
