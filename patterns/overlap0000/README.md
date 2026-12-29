# Five distinct residues modulo 7 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Then

$$
a_{28},\ a_{42},\ a_{70},\ a_{126},\ a_{210}
$$

**are pairwise distinct modulo 7**.

The [private points in the progression of 42](../exchange0000/README.md#the-digits-at-7) already separate 42 from 70, 126 and 210. The [common digit theorem](../digit0000/README.md) separates 70 and 210 modulo 7. We exclude the six remaining equalities with one calculation for each geometry.

## Omitting a redundant requirement locally

Use the [known locations](../frontier0000/README.md#conditional-theorem) and the [whole-region prices of branch F](../joint0003/README.md#the-binary-calculation). In the transformed coordinates take 30, 60, 66, 150 in region 0 and 42, 126, 210 in region 1. Charge 10, 22, 28, 40, 70, 88, 100 and 250 in both large regions. Each of 198, 270 and 330 is in one of the two regions, independently. Leave 396 unrestricted.

We improve only the mixed bound in region 1, corresponding to the progression of 42. A physical cell fixes the binary and ternary coordinates before compression. In this region 42, 70 and 210 are active in every cell, 28 in one binary half and 126 in one ternary third. Here active refers only to these two coordinates. The [domain](../loss0100/README.md#geometry) retains $77\le n\le81$ of the 81 rows at ternary resolution 243, each with full binary width. At least $n-54$ of those rows lie in the third of 126. Consequently the third occupies at least $23/77$ of the retained cells.

At a fixed cell let $F$ be the [mixed upper bound with the rank-zero discount at 5](../loss0100/README.md#constant-term-at-rank-zero). If a requirement $m$ is covered there by another active requirement, omit $m$ in constructing the avoiding measure. The actual compulsory lengths at 5 are unchanged because the omitted label always involves 7. For any sublist $U$ of the other active labels, the improvement over the bound with $m$ included is at least

$$
F(U\cup\lbrace m\rbrace)-F(U).
$$

Indeed this is increasing differences for the fixed physical discount. It is enough that this discount be valid on the full list and on the full list without $m$. The smaller lists are used to evaluate a difference of the function, as permitted by the constant-term argument. We subtract the improvement as a physical integral. The original full list can still be compressed, sorted and priced in the stored order. All high, pure and unlisted bounds retain their old prices.

## Three local calculations

All 540 region 1 tests have caps $i/1000,j/1000$ at 5 and 7 satisfying $0\le i\le248$ and $306\le j\le310$. Include 10 and 250 in every list below. For integers $r,t\ge0$, let $P(r,t)$ be the price of this list with $r$ active requirements of individual length $1/7$ and $t$ active targets of low type $5\cdot7$, with no further labels. The actual residues do not enter this price. The individual requirements come from 42, 28 and 126. The targets are 70 and 210.

For nonnegative integers $x$ put

$$
f(x)=(1000x-7j)_+/(7000-7j),\qquad s=(i-208)_+,\qquad L=s/160.
$$

Let $g$ be the linear interpolation of $f$. The [singleton interpolation](../rederive339/README.md#singleton-loss-and-spare-capacity) gives, up to a common singleton term,

$$
P(r,t)=W f(r)+\frac{160 g(r+(t-L)_+)+40 f(r+t)}{1000-i}.
$$

Here $W$ is the remaining rank-zero coefficient after the discount. The compulsory lengths in thousandths at 5 are 208 from 10 and 250, plus 200 on the quarter of 40 and 40 on the half of 100. They are at most 448. Thus $W\ge352/(1000-i)$. There are no requirements at 11 in the smaller lists.

Define the positive quantity

$$
D=P(2,2)-P(2,1)
=\frac{(200-s)1000+s(3000-7j)}{(1000-i)(7000-7j)} .
$$

Indeed $0\le L\le1/4$, $f(2)=0$ and $f(4)-f(3)=1000/(7000-7j)$.

1. **One of 70 and 210 agrees modulo 7 with 28 or 126.** In cells where this individual requirement is active, it covers the target. Omit the target. Include 42, that individual requirement and the other target in addition to 10 and 250. This saves at least $D$ throughout a fraction at least $23/77$.
2. **28 agrees with 42.** On the half of 28 omit it, keeping 42 and both targets. The saving is at least $P(2,2)-P(1,2)=D$. The equality follows from $f(1)=f(2)=0$ and $1+2-L=2+1-L$.
3. **28 agrees with 126.** In their intersection omit 126, keeping 42, 28 and both targets. The saving is at least $P(3,2)-P(2,2)$. The positive ranks contribute at least $D$ by convexity of $g$. Rank zero contributes at least

$$
\frac{352(3000-7j)}{(1000-i)(7000-7j)}\ge D
$$

since $352\cdot830>200\cdot1000$. This saves at least $2D$ on a fraction at least $23/(2\cdot77)$.

Thus every equality under consideration saves at least $(23/77)D$ times the size of region 1 in every test there. We use only one such saving even when several coincidences hold.

## Verification

The [integer calculation](check.py) deducts the saving rounded down from the contribution of 210. This is bookkeeping for an aggregate correction. The entry may be signed because 210 is a fixed charge in region 1. The [rational calculation](confirm.py) instead maximizes the uncorrected costs over the allowed locations and adds a separately rounded correction to the resulting lower bound. It recomputes all three price differences directly at the least possible width $W$.

The 35 files contain 3,047 regional tests and 3,729 shape records. The [audit](audit.txt) checks all 16,384 nominal assignments from the geometry and the three region choices, the row counts, the seven low types, the cap ranges and both transcripts. The [integer replay](replay.txt) and [rational replay](confirm.txt) give minimum normalized floors of 40568084629 and 40568084630 units of $10^{-15}$, both in `555T`. A positive margin contradicts the nonpositive comparison required for a cover. This excludes every equality above.

## Private points at 112

**The class at 112 is necessary. If it agrees with 28 modulo 4, it has a private point in the progression of 42, so it differs modulo 7 from both 28 and 42.**

Suppose first that 112 is present and agrees with 28 modulo 4. In region 1 the active eighth of 112 lies in the half of 28. If 112 has no private point there, omit it throughout that eighth. In the third local calculation replace 126 by 112, again of individual length $1/7$. Keeping the quantitative rank-zero bound, the mean saving over this region is at least

$$
\frac18\left(1+\frac{352\cdot830}{200\cdot1000}\right)D > \frac{23}{77}D.
$$

The same positive comparison applies. Agreement with either 28 or 42 modulo 7 would preclude that private point. If 112 were absent, insert a class at 112 contained in 28, possible since 28 divides 112 and 113 is prime. This preserves the frame and word but contradicts the private point just proved. Deleting a redundant 112 would give the forbidden absence.

## A further restriction at 40

**The common digit of 70 and 210 modulo 5 differs from that of 40.** Otherwise the quarter of 40 in region 1 already covers both targets. Remove them together in these cells. Keep 10, 250, 40 and 42 when estimating the difference, and also 126 in its third. All singleton lengths in these smaller lists sum to $408/1000$, exceeding $i/1000$. Thus the positive ranks of 5 all use the full target count, of total weight $200/(1000-i)$. Rank zero has identical prices with and without the targets. Putting $u=(n-54)/n$, the average saving is at least

$$
\frac{50}{1000-i}\left((1-u)(f(3)-f(1))+u(f(4)-f(2))\right).
$$

The factor $1/4$ comes from the quarter, and the term with 126 is at least as large as the term without it. This time use the [adjustment](quarter.py) to the same certificates. Whenever the new saving is less than $(23/77)D$, subtract the difference times the physical mass $n/486$ of the region and the weight of the test. Forgo any improvements. Round the total normalized debit upwards before deducting it from each of the two lower bounds. The [adjusted floors](quarter.txt) still have positive minima 35640931646 and 35640931647, proving the restriction.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run here with assertions enabled. Both calculations accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction). Compare the first two outputs to the archived transcripts before auditing.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
python3 -B quarter.py
~~~
