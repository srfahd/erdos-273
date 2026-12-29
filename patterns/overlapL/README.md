# Separating residues at 7 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$. Let $G$ be the [common digit of 70 and 210 modulo 5](../digitL/README.md).

1. **The four residues of 28, 42, 70 and 126 are pairwise distinct modulo 7.** Also 28 and 210 differ modulo 7.
2. **If 40 or 60 agrees with 28 modulo 4, its digit modulo 5 differs from $G$.**
3. **112 occurs and has a private point.** If it agrees with 28 modulo 4, it has a private point in $R_1$ and differs from 42 modulo 7.

## Proof

Use [the placement at 126](../loc126L/README.md), so 126 lies in $R_1$. Charge the remaining labels as in the [ordinary price comparison](../digitL/README.md#prices-before-using-the-digits), with no other placement assumptions. Use every label in the full mixed order. In each region there are $77\le n\le81$ retained rows modulo 243 of full binary width. At least $n-54$ of the rows in region 1 belong to the third of 126. Its fraction is therefore at least $23/77$.

### A lower bound on local savings

A physical cell fixes the binary and ternary coordinates before compression. In a cell, omit a mixed requirement $m$ if the remaining classes cover its points there. All omissions below preserve the compulsory lengths at 5. By [increasing differences for the local mixed bound](../overlap0000/README.md), a lower bound for the saving is the difference of the prices with and without $m$ on any smaller active list containing it. Fix the physical discount at 5 in both expressions. Subtract the savings from the integral before applying the ordinary compression and telescope to the full price. High, pure and unlisted costs retain their usual bounds.

Write $i,j$ for the caps at 5 and 7 in thousandths. Count a saving only when $i\le448$ in region 0 or $i\le208$ in region 1. Put

$$
v=\frac{200}{1000-i},\qquad
f(t)=\frac{(1000t-7j)_+}{7000-7j},\qquad
D=v(f(3)-f(2)).
$$

Keep 10 and 250 in both regions, and also 30 and 150 in region 0. They alone reach the cap at 5, so no target suppression is used on any of the smaller lists here. With $r$ active individual requirements of length $1/7$ and $t$ active targets of low type $5\cdot7$, the pair contribution is

$$
W f(r)+v f(r+t),
$$

where $W$ is the rank-zero coefficient after the physical discount at 5. The singleton term cancels in each comparison. In region 1 the compulsory length in thousandths is at most 648, so $W\ge152/(1000-i)$. Convexity gives $f(4)-f(3)\ge f(3)-f(2)\ge0$.

### A saving of at least $D/2$ on average in region 0

Suppose 28 agrees modulo 7 with 70 or 210. In its binary half, 28 covers the corresponding target. Omit that target and keep 28 and the other target. The pair changes from $(r,t)=(1,2)$ to $(1,1)$, saving $D$ throughout that half.

### A saving of at least $D/4$ on average in region 1

* If 28 agrees modulo 7 with 42, omit 28 on its half, retaining 42 and 70. This changes $(2,1)$ to $(1,1)$ and saves at least $D$ there.
* If 70 agrees modulo 7 with 126, omit 70 throughout the third of 126, keeping 42 and 126. This changes $(2,1)$ to $(2,0)$ and saves $D$ there.
* If 28 agrees modulo 7 with 126, omit 126 where both are active, keeping 42, 28 and 70. This changes $(3,1)$ to $(2,1)$ and saves at least $(1+152/200)D$. This intersection occupies at least $23/154$ of the region, and $(23/154)(1+152/200)>1/4$.
* If 40 or 60 agrees with 28 modulo 4 and has digit $G$ at 5, it covers 70 throughout its quarter or half in region 1. Omit 70 there, keeping 42 and 28. The change from $(2,1)$ to $(2,0)$ saves $D$ throughout a fraction at least $1/4$.

The two other pairs of the four in the theorem, 42 with 70 and 42 with 126, are already separated by [the private point at 70](../point70L/README.md) and [the location theorem at 126](../loc126L/README.md).

Suppose now that 112 is present, agrees with 28 modulo 4 and lacks a private point in $R_1$. First assume it differs from 40 modulo 8 or differs from 60 modulo 4. Omit it on its eighth there. Keep 42, 28 and 70. The local change is again $(3,1)$ to $(2,1)$. Now at least one of 40 and 60 is inactive, so the compulsory length at 5 is at most 448. Hence $W\ge352/(1000-i)$ and the mean saving is at least $(1+352/200)D/8>D/4$ when $D>0$, with zero sufficient otherwise.

### Combining the regions

Sum the regional lower bounds separately with their physical masses and the stored multipliers. Let $A$ be the sum for $D/2$ in region 0 and $B$ the sum for $D/4$ in region 1, using the indicated cap cutoffs. In every forbidden case we have an aggregate saving of at least $\min(A,B)$. Only this single correction is applied, even when several coincidences occur.

The [integer calculation](check.py) checks $A\ge B$ before booking $B$ as a downward-rounded credit against the fixed charge of 42 in region 1. The [rational calculation](confirm.py) computes $\min(A,B)$ separately and rounds at the end. The [audit](audit.txt) covers the 2,048 nominal assignments and checks the physical estimates.

The 35 files give 64 checks of 1,315 regional tests with 4,017 shape records. The [integer replay](replay.txt) and [rational replay](confirm.txt) give minimum normalized floors of 1570448792 and 1570448794 units of $10^{-15}$ in `555T`. Their positivity contradicts the comparison required for a cover.

If 112 were absent, place it inside 28 on a binary eighth differing from 40 modulo 8. This is possible since the half of 28 contains two quarters, and 113 is prime. Such a 112 has no private point in region 1, a contradiction. Removing a redundant 112 would give the excluded absence. With the additional binary condition just considered, agreement with 42 modulo 7 would cover the trace of 112 in $R_1$. This leaves the case of simultaneous activity of 40 and 60 on the eighth of 112.

### Removing the extra binary condition at 112

In fact, **if 112 agrees with 28 modulo 4, it has a private point in $R_1$ and differs from 42 modulo 7**, including when both 40 and 60 are active on its eighth.

Suppose it lacks that private point. Omit 112 on its eighth as above, but also keep 126 in its third. Write $u=(n-54)/n$ and $x=f(3)-f(2)$, $y=f(4)-f(3)$, $z=f(5)-f(4)$. Outside the third the local change from $(3,1)$ to $(2,1)$ saves at least $(152x+200y)/(1000-i)$. Inside the third the change from $(4,1)$ to $(3,1)$ saves at least $(152y+200z)/(1000-i)$. This latter bound is no smaller by convexity. The third occupies at least a fraction $u$ of the eighth, by the full binary widths of all retained rows. Thus for $i\le208$ the average saving over region 1 is at least

$$
\frac{152((1-u)x+uy)+200((1-u)y+uz)}{8(1000-i)}.
$$

The [adjustment](eighth.py) replaces $D/4$ by this expression. Sum the old value minus the new one with the same multipliers and physical masses $n/486$ in region 1. Take the positive part, normalize by the total test weight and round the debit upwards in units of $10^{-15}$. Subtract it from both previous floors. This is safe because neither calculation credited more than $B$. The [adjusted margins](eighth.txt) remain strictly positive. This excludes the missing private point. Agreement modulo 7 with 42 would cover the whole trace in $R_1$.

The adjusted minima are 1404929728 and 1404929730 in `555T`.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
python3 -B eighth.py
~~~
