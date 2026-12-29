# The sixteenths of 352 and eighths of 336 in a branch of 333T-Q0

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `333T`](../loss0100/README.md#geometry). Use the [Q0 branch](../q0333T/README.md#scope) in orientation `111`. In particular 250 uses the large parity, 126 and 198 are in region 1, and 270 is in region 0. Take 112 on eighth 0 and 88 on quarter 0, with 28 on the even half. Let 330, 378, 396 and 420 all lie in region 1. Assume 396 is in the half of 28 and 420 in the opposite half.

**In these circumstances the thirds of 126, 198 and 396 in region 1 cannot be pairwise distinct.** There is no assumption on the location of 180, 336 or 352. This is a restriction on one subfamily of Q0.

## Coordinates

Suppose the three thirds are distinct. In the [transformed regions](../routes389/README.md#proof) let $z=0,1$ be a large region and set

```math
t=\lfloor x/2\rfloor\bmod16,\qquad q=t\bmod8,\qquad j=\lfloor x/3\rfloor\bmod9 .
```

Normalize the thirds of 126, 198 and 396 to 0, 1 and 2, respectively. Within each third its three ninths are interchangeable, so take the ninth $k$ of 378 to be 0, 1 or 2. In region 0 normalize the ninth of 270 to zero. Retain all the mixed addresses consistent with these labels' regions and specified binary coordinates, ignoring their exact thirds and ninths in the mixed comparison. Only the physical lengths will use them.

Use [the row and column deletions of 333T](../expand333T/README.md#comparison). The two large regions each have 81 full rows of width 128. A cell of constant $t,j$ in either region has mass $1/864$.

## Eleven cases

On the large parity we may exchange eighths in a common quarter, and sixteenths within an eighth, keeping eighth 0 fixed as a set. Use the same permutations in both large regions. This preserves the quarter of 40, all halves and the binary prefix partitions. Extend these permutations to finer binary residues by keeping the remaining bits.

| File | 352 | 336 |
|---|---|---|
| S | Absent or small parity | Free |
| A0 | Sixteenth 0 | Free |
| A1, A2, A3 | Sixteenth 1, 2, 3 respectively | Free |
| Bx | Sixteenth 4 | Absent or outside region 1 |
| B0 to B4 | Sixteenth 4 | Region 1 on the indicated eighth |

Indeed the first four representatives on the large parity cover the two sixteenths in eighth 0 and the four in each of quarters 1, 2 and 3. In the remaining eighth 4 we can put 352 on sixteenth 4. In that case the eighths of 336 in region 1 still have orbits $\lbrace 0\rbrace,\lbrace 1,5\rbrace,\lbrace 2,6\rbrace,\lbrace 3,7\rbrace,\lbrace 4\rbrace$. In the mixed calculation the residue of 352 is used modulo 16, the projection from the physical calculation modulo 32. For 336 in region 1 retain its specified eighth when present, as its modulus is divisible by 16. An unrestricted 336 adds no compulsory length.

## Physical calculation

Use $I$ for the indicator of the prescribed sixteenth of 352, zero in S. Write $K$ for the indicator of the prescribed eighth of 336, zero except in B0 to B4. The compulsory lengths at 5, 7 and 11 before the mixed events are

```math
\begin{aligned}
1000a &=208+240[z=0]+(40+200z)[q\text{ odd}]+200[q\bmod4=1]+200[z=0][j=0],\\[1pt]
7b &=[q\text{ even}]+[q=0]+z(1+[3\mid j]+[j=k]+K),\\[1pt]
11c &=1+[q\bmod4=0]+I+z(1+[j\bmod3=1]+[q\text{ even}][j\bmod3=2]).
\end{aligned}
```

In particular 396 contributes only on the specified half of its third, and 352 contributes in both large regions on its sixteenth. By [the common digit theorem](../unionPortfolio/README.md) the marked targets of 70 and 210 at 7 use the same digit at 5. Their number is $1+z$. At each physical cell apply the [three-event comparison](events.md), with the further marked conditions from 420 and 330 indicated respectively by $p=z[q\text{ odd}]$ and $r=z$. Use ordinary or grouped prices as specified in that comparison and subtract its mixed intersection saving before compression. The digits of 330 and 420 at 5 remain free.

## Compression and verification

Follow the [ninth calculation](../ninth555T/README.md#compression-and-verification), sorting the physical high factors before forming binary bands. In a test of binary depth $l$ and address $u$ the eligible sixteenths have $t\equiv u\bmod 2^{l-1}$. On each row and for each high indicator, sort the factors decreasingly. For a rank $`a'=l,\ldots,3`$ use the average on positions $`2^{4-a'}+1`$ through $`2^{5-a'}`$ with one-based indexing. These bands have constant compressed activity on the indicated binary ranks. For ranks at least four use the largest entry, bounding both remaining sixteenths by it. The length at 5 is unchanged between the two sixteenths of an eighth, so its original sorting on eighths applies. For pure labels of binary valuation below four average the largest $2^{5-\max(l,\nu_2(m))}$ factors on the row. At valuation at least four use the maximum. These bounds allow different physical maxima for different coefficients.

Use the same ternary compression on the nine rows as in the ninth calculation. The high factors use the maximum for inner ranks and the average of the six smallest entries for the outer rank. For pure charges use the maximum when 9 divides the modulus and the mean otherwise. For each test take the largest high and pure bounds and the smallest summed mixed saving over $k=0,1,2$ independently. The [verifier](check.py) rounds the normalized base comparison and physical credit down separately in units of $10^{-15}$. It also maximizes the combined address charge separately for each label, following the [binary assignment argument](../quarters0100/README.md).

The [audit](audit.txt) covers 1,536 combinations of the two nominal addresses, 346,192 residue projections, 1,094 regional tests, 177 grouped tests and 37,944 physical entries. It independently computes lengths from congruences, integrates the mixed saving on consecutive intervals and expands the high and pure bounds by complementary events. The [fast](fast.txt) and [signed](signed.txt) runs both attain their minimum in B2, with 352 on sixteenth 4 and 336 on eighth 2. The fast base floor is **−41200084595** and the credit is **41475035860**. The resulting minima are **274951265** and **274951266**. Each of the eleven cases contradicts the nonpositive comparison required for a cover, proving the restriction.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
