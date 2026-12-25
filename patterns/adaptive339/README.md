# Configuration 339 forces the parity of 22

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** We assume the rank comparisons, 96 cell bounds, assignment bounds and low remainder estimates from [Sergio Pérez, Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1), as in the [375 calculation](../case375/README.md). We have not independently derived the full set of inputs. The calculation permits arbitrarily large prime factors.

Use translated coordinates. Suppose the classes at 4, 6, 12, 16, 18 have respective residues 1, 1, 3, 2, 5 and those at 10, 28, 30, 40, 42, 60 have even residues. **A covering with these properties must contain a class at 22 with even residue.** If the class at 22 were absent we could insert one with odd residue. The proof excludes the odd choice. Neither the residues at 36 and 72 nor the other low assignments are prescribed.

As in Note 7, region $z=3s+j$ fixes parity $s$ and residue $j$ modulo 3. The five initial classes leave region sizes $(21,21,21,0,0,8)$ modulo 144. Missing listed classes can be inserted. A class serving only empty regions can be moved to a nonempty one, respecting any parity already specified. Indeed the empty regions are covered by the first five classes. A listed class with a factor 3 then serves one region. Any other listed class serves a single parity.

We modify the weighted comparisons at 375 in two ways. Both modifications work with the same high cells and common terms. The low list here includes 36 and 72.

## Varying the caps with active low labels

The constant-cap tests are those of Note 16. In an adaptive test the region is even. Take 5 as the singleton and 7, 11 as the final pair. At a fixed binary and ternary prefix, let $I$ and $J$ indicate that the binary conditions of 28 and 88 are active, respectively, including parity. Use
```math
 1000(\delta_5,\delta_7,\delta_{11})=(a,b+yI,c+xJ).
```
Here $0\le y\le142$, $0\le x\le90$ and $x=0$ unless 88 is even. All caps satisfy the usual bounds $0\le\delta_p\le1-1/p$. The measure construction in Note 16 §§2–3 takes place separately at each prefix, so these choices are permitted there. The point requiring proof is that compression of the earlier binary and ternary coordinates still works with these dependent caps.

### The pair charge

Let $r$ be the sum of the powers $7^{-i}$ active on the 7 axis alone among the pair, less $\delta_7$. Define $s$ likewise for 11, and let $N_{ij}$ count the mixed terms. Fix the singleton rank and the active targets of Note 16 for now. Write $g=(1-\delta_7)^{-1}$ and $k=(1-\delta_{11})^{-1}$. The pair charge of Note 16 §2 is
```math
 B=\max_{0\le l,t\le1}\left(tgr+lks+\sum_{i,j\ge1} N_{ij}\min(l,g7^{-i})\min(t,k11^{-j})\right).
```
The products $gr$ and $ks$ need not increase as their caps change. The following equivalent form avoids needing that property. Define
```math
 G(R,S,N)=\max_{0\le u\le1/7,\ 0\le v\le1/11}\left(vR+uS+\sum_{i,j\ge1} N_{ij}\min(u,7^{-i})\min(v,11^{-j})\right).
```
Then, writing $r_- = \min(r,0)$ and $r_+ = \max(r,0)$,
```math
 B=gr_+ + ks_+ + gkG(r_-,s_-,N).
```
Indeed substitute $l=gu$, $t=kv$ and factor out $gk$. Initially $v\le1/k$. For $r\ge0$ use the endpoint $v=1/k$, earning $r/k$ and saturating all mixed factors in that coordinate. Setting the remaining coefficient to zero and restricting to $v\le1/11$ permits the same saturation. For $r<0$ no $v>1/11$ is needed. The same argument applies to $u$ since $1/g\ge1/7$.

The function $G$ is nonnegative by the zero choice, increasing in each input and supermodular. The expression being maximized has increasing differences in every pair among the inputs and optimization variables. Taking the coordinatewise maximum and minimum of two optimizers proves the supermodular inequality for the maximum. Replacing two separate inputs by their negative parts as defined above preserves increasing differences by monotonicity of those substitutions. Thus $B$ has increasing differences in the independent variables $r,s,N,g,k$. This includes the multipliers since $G$ is increasing and nonnegative. At fixed $g,k$ the original maximum also shows convexity separately in $r,s$ and each $N_{ij}$.

Activating 28 increases $r$ by $1/7-y/1000\ge0$ and increases $g$. Activating 88 increases $s$ by $1/11-x/1000\ge0$ and increases $k$ when its cap varies. Both activations therefore preserve monotonicity and increasing differences with each other and with all ordinary label increments. For two increments affecting the same coordinate, such as 28 and another 7-axis label, use the separate convexity just proved. The analogous reasoning applies if one or both caps are constant.

In Note 16 §§3–4 the designated targets have product $5q$, with $q=7$ or 11, in these three primes. Neither of the two cap-changing labels is a target. The successive differences in the target count are increasing and increase with all remaining labels by the preceding argument. Their upper bound is still $\gamma_q/q\le1$ by the original maximum. The singleton cap stays fixed. Hence the interpolation argument of Note 16 §4 is unchanged. For fixed singleton-only load, interpolating the target count uses fixed weights, preserving increasing differences in the other labels. As the singleton load increases below its cap, the slope from the interpolation is proportional to the corresponding target increment. At the cap it rises to the singleton multiplier. This proves monotonicity and supermodularity of the combined low charge in the active labels.

### High stages and compression

For a fixed prefix, apply the later-stage comparison of Note 16 §5 with its own three caps. Couple the resulting independent ranks at 7 and 11 by two independent uniforms. For depth $i>0$ the 7 condition is that its uniform is at most $g/7^i$, and likewise at 11. Conditional on the uniforms, a 7 condition is constant or the indicator $I$ because its threshold is increasing in that single bit. The 11 condition is constant or $J$. Thus each activated contribution to a high stage is a nonnegative multiple of a conjunction of binary and ternary address conditions, including any needed cap-changing labels. Such a conjunction is increasing and supermodular in the individual activity indicators. Summing and applying the increasing convex positive-part charge of Note 7 preserves those properties, as does expectation.

We may now compress the binary coordinate and then the ternary coordinate by the initial-interval argument of Note 16 §4. In the compressed grid the marker for 28 turns on at binary rank 2 and the marker for even 88 at binary rank 3. Therefore a test with parameters $(a,b,c,x,y)$ uses these cap numerators.

| Binary rank | 5 | 7 | 11 |
|---|---:|---:|---:|
| 1 | $a$ | $b$ | $c$ |
| 2 | $a$ | $b+y$ | $c$ |
| At least 3 | $a$ | $b+y$ | $c+x$ |

For the low terms, the markers that change caps are present in every relevant assignment. At each compressed rank the caps are now fixed, so the usual ordered marginal prices at those fixed caps apply to any allowed sublist. The checker sums three price vectors using disjoint pieces of the profile. For unlisted 11-smooth classes the largest cap in each column suffices. For high terms each of the 96 reference cells belongs entirely to one of the three rows, so Note 7 §5 gives the corresponding change of law with the same conditional charges across all tests. The assignment masks and shape inequalities on those charges remain unchanged.

## Joint price for six pure moduli

Use $`P=\{96,192,768,256\}`$ and $`Q=\{162,486\}`$. In each even region the initial free set has mass $M=7/48$. Seven of the eight binary addresses of even parity are free at each ternary position. Restrict attention to the members assigned to the region, including 256 across all three even regions if its residue is even.

A member of $P$ restricts only the binary coordinate within the region. Set $X$ equal to the sum of $1/m$ for those present, with $1/(3m)$ in place of $1/m$ for 256. The actual covered mass $X'$ on the free set is at most $X\le M$. A member of $Q$ restricts only the ternary coordinate, covering a fraction $6/n$ of the ternary positions there. The fraction in their union is at most the sum $Y$ of these fractions, which is below one. Independence gives the upper price
```math
 X'+(M-X')Y\ \le\ X+MY-XY.
```
This argument permits overlaps within each group. The first two terms are the individual prices. The deduction $XY$ is the sum of $6/(mn)$ over present pairs, with $2/(mn)$ for pairs involving 256. It is valid with the binary and ternary coordinates uniform as in Notes 7 and 16. Odd regions use the individual prices only.

The checker first applies the inherited [weighted comparison](../case375/README.md#verifying-a-weighted-test) with individual pure prices. It then replaces the total price of these six labels by their joint maximum. It enumerates the assignments of 162 and 486. For each such choice the other four prices, after the deductions, can be maximized separately. Only the deductions are exact subtractions, and the original individual prices retain their upward rounding.

## Certificate and replay

Split on the parity of 88. The three even regions have equal profiles and pure prices, so fix 30 in region 0 and use only 0 and 1 for the split at 42 while the remaining two regions are interchangeable. The checker verifies that no other specific assignment precedes this split. These are symmetries of necessary inequalities under relabeling, as in Note 7 §17. An even 60 serves one of 0, 1, 2, so its price in region 5 is zero. Each other specific split includes all four nonempty regions.

The [certificate](cert.json.gz) has 22 leaves with even 88 and 7 with odd 88. Of 1,429 weighted tests, 309 use variable caps. The least margin exceeds $0.000001426925291$. Each test records $(z,a,b,c,p,t,x,y,o)$ and a positive weight, with $p$ the singleton prime, $t$ the target bit and $o$ the permutation of indices of the 517 listed labels in increasing order. The other records are the shape and assignment multipliers of the 375 verifier. No previous 375 leaf or input tree is needed.

After extracting the archive as in the [375 replay](../case375/README.md#replay), set NOTE25 to the absolute path of expanded/note-25. From this directory run

~~~sh
python3 -B check.py "$NOTE25" --fast
~~~

Compare the [recorded output](replay.txt). Omit the flag for the slower Python integer pricing. The optional search uses the [priorities code](../priorities/README.md#replay), the compiled integer accelerator, NumPy and highspy. It writes a new file to the supplied path.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new339.json.gz
~~~

This floating-point search is outside the proof. Results may depend on the platform and solver. For an independent replay of regenerated data put the new file under the name cert.json.gz next to a copy of the checker in a sibling directory.
