# Locating 66 when 88 is absent or even

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and the [preceding exclusions](../agree/frontier.txt). Let $R_0$ and $R_1$ be the progressions of 30 and 42 modulo 6 respectively, in the original coordinates. These are 3 and 5 in some order by the [disagreement theorem](../agree/README.md).

**If 88 is absent or has an even residue, 66 lies in $R_1$ regardless of the location of 60. Both 22 and 66 have private points there, in distinct residues modulo 22.** A private point belongs only to its own class in the full cover.

Indeed, the possibilities with an absent or even 88 were `0100003`, `0100103` and `0101103`. We exclude the first below. The other two give the asserted location of 66. The [joint deletion at 66 and 88](../even66/README.md) already forces a private point of 66. Suppose 22 had no private point in $R_1$. Reassign 22 to contain the old 66, and 66 to the intersection of the old 22 with $R_0$. This intersection is a single class modulo 66 by the Chinese remainder theorem. The third odd progression is covered by 6. The new classes cover all gaps left by deleting the two old ones, including their possible intersection. This contradicts the location just proved for 66. Finally, equality modulo 22 would make 66 redundant.

More generally, let $m$ be a different modulus with odd residue, divisible by 22, whose reassignment preserves the hypotheses, including the condition on 88. **Removing 66 and $m$ leaves gaps in at least two residues modulo $m$ in $R_1$.** Otherwise cover those gaps by one class modulo $m$ there, chosen arbitrarily if needed. The gaps in $R_0$ are all in the old class at $m$ and hence can be covered by one class modulo 66 there. This is the same contradiction. For instance, if 198 is in $R_0$, the private points of 66 meet at least two of its three lifts modulo 198.

## Joint placements

Use the [35 geometries](../loss0100/README.md#geometry), including the four cases there deferred to quarters. All comparisons here use whole regions. In `0100003` charge 10, 22, 28, 40 and 70 in both large regions, 88 in both small ones, 30, 60 and 66 in region 0 and 42 in region 1. Regions 0 and 1 are the transformed images of $R_0$ and $R_1$. Each retained ternary row there has all its binary columns.

A class at 150 has one region. Each of 100 and 250 has one parity, charged across both regions of that parity. Assign a missing class or one disjoint from the free grid a nominal small destination. Equivalently we may insert missing classes at those destinations. We only count a compulsory length when the corresponding class is present in the specified large region. Letters in the first column are the filename prefixes.

| Branch | 150 | 100 | 250 | Extra lengths used |
|---|---|---|---|---|
| `J` | Any | Any | Any | None |
| `N` | Outside 0 | Any | Any | None |
| `S` | 0 | Any | Any | 150 |
| `A` | 0 | Small | Any | 150 |
| `B` | 0 | Large | Any | 150, 100 |
| `C` | 0 | Large | Small | 150, 100 |
| `F` | 0 | Large | Large | 150, 100, 250 |

Nineteen geometries use `J` alone, thirteen use `N,S`, `333D` uses `N,A,B` and both `333T` and `555T` use `N,A,C,F`. In each geometry these cases partition all sixteen triples of destinations. The [previous fractional point](../barrier0100/README.md) for `555T` does not impose these choices or discounts.

## The binary calculation

Use the [loss comparison at five](../loss0100/README.md#a-sharper-comparison). Keep **all** the listed labels in the mixed comparison. Define $e_m$ to be one when $m$ occurs in the last column of the table and zero otherwise. For a test on a large region $z$ with cap $d/1000$ at 5, put

```math
H(n)=\frac{(\min(800,n)-d)_+}{1000-d},\qquad b=200(2-z)+40 e_{150}[z=0]+8e_{250}.
```

Brackets denote indicators. In the four quarters indexed by $q=0,1,2,3$, put 40 on quarter 0 by relabeling, and let $h,k$ denote the halves of 60 and 100. In units of $1/1000$ a lower bound for the sum of singleton lengths is

```math
n_q=b+200[q=0]+200[z=0][q\bmod2=h]+40e_{100}[q\bmod2=k].
```

Indeed 10 is active throughout, 30 throughout region 0, 40 on one quarter and 60 on half of region 0. The restrictions from 150, 100 and 250 have respective lengths $1/25,1/25,1/125$. Their binary and ternary conditions follow from $150=6\cdot25$, $100=4\cdot25$ and $250=2\cdot125$. No disjointness at 5 is assumed. The truncation ensures $H(n_q)\le\alpha_0=H(800)$ as required by the [constant term argument](../loss0100/README.md#constant-term-at-rank-zero). If there is spare capacity to reduce targets then this discount vanishes.

Set

```math
L=H(b),\qquad T=\min_{h,k}\frac14\sum_{q=0}^3 H(n_q),\qquad D=2T-L.
```

We have $L\le D\le\alpha_0$. For the upper bound choose $h=k=0$ in the minimum. The other half has discount $L$ throughout, and the first half has discount at most $\alpha_0$. This also handles caps where saturation prevents a convexity argument.

Sort the discounts increasingly from inner to outer columns as in the [level set proof](../loss0100/README.md#sorting-the-discount). Their histogram agrees in all retained rows. At fixed remaining ranks let $C$ be the nonnegative rank-zero term of the mixed or high comparison, and $C_1$ its value at binary rank one. After compression $C\ge C_1$ by monotonicity. Averaging over the binary direction gives

```math
\mathbb E[HC]\ge L\mathbb E[C]+(\mathbb E[H]-L)C_1
                 \ge L\mathbb E[C]+(T-L)C_1 .
```

Binary rank one has conditional mass $1/2$. The right side is exactly the saving obtained using $D$ at that rank and $L$ at every higher rank. Apply this inequality before the telescope over mixed labels. Both coefficients lie in the allowed interval, so the resulting costs still admit the usual supermodular comparison. For pure labels of binary valuation one the actual binary mean saves at least $T$. For the other pure labels and unlisted groups prime to 5 use the pointwise minimum $L$. Keep the other unlisted charges and both small regions unchanged.

## Exact verification

The [integer replay](replay.txt) enumerates $2048\cdot16=32768$ assignments, merging identical price comparisons. It uses 1,024 comparisons, 5,503 regional tests and 8,466 shape multipliers. The [rational replay](confirm.txt) instead maximizes the combined prices over the permitted placements in each file. It computes the rank-zero correction with signed events before rounding. The two minimum normalized margins, rounded down in units of $10^{-15}$, are 222762088 and 222762089, both in `S-555D`. A cover requires a nonpositive margin. This proves the exclusion.

The [audit](audit.txt) compares every file and checks the strip and cylinder bounds in all sixteen physical orientations of 40, 60 and 100 for both large regions, seven branches and 801 caps. It leaves eight words for these twelve pairs. These counts do not remove a new row from the external list of targets.

Use the [two external directories](../choice389/README.md#replay) and run here. The first and third commands accept `--fast` after their arguments with the optional integer accelerator. The final command is an optional [numerical search](../priorities/README.md#replay) with the stored test orders and caps but fresh multipliers.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 4
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 6
python3 -Bu audit.py "$NOTE25" "$UPDATE"
python3 -Bu ../loss0100/search.py "$NOTE25" "$UPDATE" /tmp/new-joint --joint0003 S-555D F-333T F-555T
~~~
