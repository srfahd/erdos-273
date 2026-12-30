# A weighted test in region 3 of 555T

Use the [geometry of 555T](../loss0100/README.md#geometry) on the transformed grid of size $256\cdot243$. The existing test on the whole of region 3 is still available. A second test, marked by $(z,l,u)=(3,1,3)$, admits all the same projected addresses as the original $(3,1,0)$. It imposes no extra restriction on the placements of 96, 192 and 256.

## Test data

* The demand is $35\cdot27/(256\cdot243)$.
* For mixed labels start with the histogram of 27 rows of width 35. Keep all entries of binary rank at least 3. Halve every entry of binary rank 2 and ternary rank at least 2, transferring the removed mass to binary rank 2 and ternary rank 1. Use the resulting activities in the ordinary telescope along the certificate order.
* For high charges the only nonzero occupied fractions are $F(3,2)=F(4,2)=1$, $F(2,2)=3/64$ and $F(2,1)=3/128$. Binary rank 4 and ternary rank 2 represent the respective tails.
* For a listed pure modulus $m$ put $h=243/\gcd(243,m)$ and $w=256/\gcd(256,m)$. The upper count is $\min(w,35)\min(h,27)$, multiplied by $67/70$ if $8\nmid m$ and $9\mid m$. Divide by $\mathrm{lcm}(m,256\cdot243)$ and round upwards as usual. Keep the same upper price for the unlisted tail.

## Proof

Before the column deletions, region 3 consists of 27 rows with columns $7,11,15$ modulo 16 and 27 rows with just column $11$ modulo 16. The placements of $96,192,256$ remove a total of at most 13 binary columns, identically on every row on which they existed. Indeed the only ternary condition in these three moduli is at the first digit. Write $d$ for the number of columns that survive in the family $11$ modulo 16. We have $3\le d\le16$. Among the other columns one can keep exactly $35-d$ in the family $7$ modulo 8, since at least 35 columns survive on the wider rows. Let $A$ be these $35-d$ columns on 27 rows and $B$ the $d$ columns in the other family on 54 rows. Use the pointwise test with weight one on $A$ and one half on $B$, taking the same three caps throughout. Its demand is independent of $d$.

Compress separately on the two rectangles as in [Section 3 of the derivation](../rederive339/README.md#3-derivation-of-the-low-prices). Compute in column units of $1/256$ and row units of $1/243$, with continuous positions to allow arbitrary fine ranks. The labels of binary valuation at most 2 can all be enlarged to appear on both rectangles if compatible with region 3. These labels constitute the common list $C$. Those of binary valuation at least 3 can be present in at most one rectangle since the rectangles have distinct residues modulo 8. Separate them into lists $U$ on $A$ and $V$ on $B$. Each list at compressed position $(x,y)$ is restricted to labels active at the ranks of that position. The common list does not depend on $x$ for $0\le x<32$.

Fix the auxiliary ranks and any nonnegative increasing supermodular charge $G$ on these lists. This includes the mixed charge of the cited derivation, with no compulsory discount in region 3. For high labels apply the argument to [the entire high comparison](../high389/README.md#a-single-choice-of-law) at fixed auxiliary ranks. That function is increasing and supermodular, and these properties persist under averaging. Define
```math
D_V(x,y)=G(C(y)\cup V(x,y))-G(C(y)).
```
The lists $C$ and $V$ can only grow when $y$ decreases. Hence $D_V(x,y+27)\le D_V(x,y)$ for $0\le y<27$, by increasing differences. Supermodularity therefore gives
```math
\begin{aligned}
&G(C(y)\cup U(x,y))+\tfrac12[D_V(x,y)+D_V(x,y+27)]\\[1pt]
&\qquad\le G(C(y)\cup U(x,y)\cup V(x,y))
\end{aligned}
```
for $0\le x<d$. Since $d\le35-d$, the right side can be integrated in the first rectangle. Enlarge its list to all compatible labels everywhere. The total charge is bounded by the integral of the full list over $[0,35-d)\times[0,27)$, plus $d/2$ times the common-list integral over $0\le y<54$. The latter list is exactly the binary rank 2 list after enlargement. Going from $d$ to $3$ in this bound replaces each pair of half-weight common terms at $y,y+27$ by one full-list term at $y$ in a column in $[35-d,32)$. This can only increase the bound.

The resulting histogram has all binary ranks at least 3 on the first 27 rows and three half-weight columns of rank 2 on 54 rows. In the block of binary rank 2 and ternary rank at least 2 it uses area $3\cdot27/2$ out of $32\cdot27$. Its block of binary rank 2 and ternary rank 1 uses the same area out of $32\cdot54$. All finer ranks within the tails occur at their ordinary relative frequencies, so conditional averaging over those tails gives the stated fractions directly. This proves the mixed and high bounds. For pure labels apply the same bound to their additive indicator. In particular a label with $8\nmid m$ and $9\mid m$ sees a width of $32+3/2$ throughout its ternary interval, giving $(32+3/2)/35=67/70$. For the unlisted tail the test weights everywhere are at most one, so the former global upper bound still applies.

## Verification

The [verifier extension](weighted3.py) supplies the fractions and exact counts to the ordinary engines. The [audit](audit3.py) enumerates 72,369 choices of column masks, including empty masks, and reconstructs the histogram from the two rectangles independently. It checks all 150 rank pairs and their pure prices. To reproduce [the transcript](audit3.txt), run the following command in this directory.

~~~sh
python3 -B audit3.py | diff -u audit3.txt -
~~~
