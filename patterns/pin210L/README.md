# Consequences of 210 lying with 30 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. In the original coordinates write $R_0,R_1$ for the progressions modulo 6 containing the classes at 30 and 42, respectively. If 210 lies in $R_0$, **150 must also lie in $R_0$ and 250 must have an odd residue**. Both have private points. In particular 150 differs from 30 modulo 5 and 250 differs from 10 modulo 5.

## Proof

Use [the placement of 210](../odd210L/README.md), [the parity of 150](../odd150L/README.md) and [the parity of 100](../odd100L/README.md). Charge 10, 22, 28, 40, 70, 88 and 100 on both large regions, 30 and 210 in region 0, and 42, 60 and 66 in region 1. In each of the [35 geometries](../loss0100/README.md#geometry) let $r$ be the region of 150. Exclude the following possibilities, with filenames beginning in $r$.

| $r$ | Charge at 250 | Number of nominal assignments |
|---|---|---:|
| 1 | Either parity | 4,096 |
| 0 | Both small regions | 2,048 |

An absent 250 may be charged on the small parity. Leave 126, 180, 198, 270, 330, 352 and 396 unrestricted. Use the [binary calculation for this word](../odd150L/README.md#proof) with the added length $1/25$ from 150 throughout region $r$, since $150=6\cdot25$. Explicitly the compulsory lengths at 5, in thousandths, are

```math
b=200(2-z)+40[z=r],\quad
n_q=b+200[q=0]+200[z=1][q\bmod2=h]+40[q\bmod2=k].
```

Here $z$ is the large region, 40 occupies quarter 0, and $h,k$ are the binary halves of 60 and 100. There is no compulsory length from 250 in either comparison. For cap $d/1000$ put

```math
H(n)=\frac{(\min(800,n)-d)_+}{1000-d},\qquad
L=H(b),\qquad D=\tfrac12\min_{h,k}\sum_{q=0}^{3} H(n_q)-L.
```

Taking $h=k=0$ gives the upper bound in $L\le D\le H(800)$. Thus the [rank comparison](../joint0003/README.md#the-binary-calculation) applies unchanged. Use $D$ at binary rank one and $L$ on the other ranks. Keep 100, 150 and 250 in the mixed comparison. Both small regions retain their ordinary prices.

The [integer calculation](replay.txt) enumerates both parities for 250 in branch 1. The [rational calculation](confirm.txt) maximizes its combined charge over those two choices. The [audit](audit.txt) covers the 6,144 assignments in the table. There are 192 checks of 70 files with 2,682 tests and 8,345 shape records. The minimum normalized margins rounded down at scale $10^{15}$ are 4534035640 and 4534035641, both in `0-333B`. The positive margins contradict the comparison required for a cover.

The [private point property at 150](../odd150L/README.md) still applies. Removing a redundant class at 250 would give the excluded case of absence. The digit restrictions follow since 30 divides 150 and 10 divides 250.

## Exchange consequences

Still assuming 210 in $R_0$, delete 150 and one of 100 and 250, say $m$. **The gaps in $R_0$ occupy at least two residues modulo $m$.** Otherwise cover them by one class at $m$. All gaps in $R_1$ belong to the old class at $m$. Its projection modulo 50 intersects $R_1$ in a single class modulo 150. Putting 150 there would give a cover with the same word and 210 still in $R_0$, contradicting the theorem. Indeed both deleted classes were odd and the third odd progression is covered by 6.

If $m$ agrees with 30 modulo 5 then its trace in $R_0$ is covered by 30. The gaps there are precisely the private points of 150. These therefore meet both lifts modulo 300 for $m=100$, or at least two lifts modulo 750 for $m=250$.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory. The first two commands also accept a final `--fast` with the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
