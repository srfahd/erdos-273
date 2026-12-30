# Excluding simultaneous placement of 180 and 270 with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**The classes at 180 and 270 cannot both lie in $R_1$.**

This excludes $4032/(3\cdot2)=672$ tuples from [the product of address groups](../proper111/README.md#counting-the-remaining-address-groups), leaving at most 3,360 by this restriction alone. These counts refer to symbolic groups of placements.

## Proof

Suppose both classes lie in $R_1$. By [the half comparison](../both180V/README.md) the class at 180 lies on the half of 60. By [the digit comparisons](../bothDigitsV/README.md) the two classes occupy different thirds of region 1. We need only this last conclusion about the thirds.

### Seventeen cases

Use [the seven domains](../batch111/README.md#seven-domains) of $A$ and the quarter $q$ of 88. In each domain take the binary eighth $e=0,2$ of 112 separately. The half of 112 is that of 28. After fixing the quarters, exchanging the two eighths inside any quarter and transporting all finer binary addresses preserves the other restrictions, as in [the earlier reduction](../proper270T/README.md#seven-domains). It is harmless that `012-3` permits a further symmetry.

Keep [the same mixed restrictions](../bothDigitsV/README.md#proof) with the transformed residue of 112 now equal to $2e$ modulo 16. In particular 180 has residue 10 modulo 12 and 270 has residue 4 modulo 6.

For $(A,q,e)=(013,3,2)$ replace the single comparison by four. Normalize the third of 126 to 0 in region 1. Write $r,s$ for the thirds of 198 and 396 respectively. The halves 0 and 1 are those of 28 and 60.

| Suffix | Half of 396 | Thirds |
|---|---:|---|
| `A` | 0 | All |
| `B` | 1 | $r=s$ |
| `C` | 1 | $r\ne s$, neither zero |
| `D` | 1 | $r\ne s$, one zero |

In these four comparisons use the corresponding mixed residue 4 or 10 modulo 12 for 396. All restrictions on the thirds are used only for the physical counts.

### Physical counts

Apply [the mixed support and physical rules for 70 and 150](../half180V/README.md#physical-counts). Let $t$ be a binary eighth, $i=t\bmod4$, and $j$ a ternary ninth. Write $h$ for the third of 180 and $y,v$ for the ninths of 270 and 378 respectively. Set
```math
X=[z=1][t\text{ odd}][j\equiv h\pmod3],\qquad Y=[z=1][j=y].
```
For the first thirteen comparisons set $J=0$. In the four cases with a suffix, put $J=[z=1][t\bmod2=\text{half of 396}][j\equiv s\pmod3]$. Use the following lengths before marking in the two large regions $z=0,1$.
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[i=1]\\[1pt]
 &\quad+200[z=0][t\text{ odd}]+40[z=0][i\in A]+200X+200Y,\\[1pt]
7b &=\min(4,[t\text{ even}]+z(1+[3\mid j]+[j=v])+[t=e]),\\[1pt]
11c &=1+z+[i=q]+[z=1][j\equiv r\pmod3]+J.
\end{aligned}
```

The additions here are 112 at 7 and 198 and, in the four cases, 396 at 11. Truncating the compulsory count at 7 to four as in [the earlier physical profiles](../proper270T/README.md#physical-profiles) leaves room for both marks. Region 0 uses the same $112/200$ factor on the pure term when $1000a=888$.

In region 1 mark 70 and 210 at 7 and 330 at 11, grouping the first two when $2v_7\le1$. Use [the compulsory rectangle of 462](../charge462V/README.md#reproduction) with the allocation there, retaining $k_0,k_L$, allocating the remaining mass first to $\eta DF$ and then to $k_E$. Its hypotheses hold by [the placement of 462](../rightHalfV/README.md). Indeed $X$ and $Y$ never coincide, so $1000a\le648$, and $7b+2\le6$, $11c+1\le6$. No additional marks for 280 or 420 are needed. Keep the ordinary mixed prefixes with the same grouping and intersection credit.

The choices $(y,h)=(0,1),(1,0),(1,2)$ suffice. They distinguish whether 126 shares the third of 270, that of 180, or neither. Permute the two nonzero thirds and the ninths within thirds to obtain these representatives. Take $v=0,1,2,y+3$, covering both coincidence and a different ninth of the same third as 270. Take all $r$ and, for the four suffixes, all $s$ subject to the table. The numbers of representatives are 36 for each case without a suffix and 108, 36, 24 and 48 respectively in the table.

In each test take upper bounds on the high and pure terms and a lower bound on the credit over its representatives. The sorted discount bands at 5 are independent of this choice, since the third of 180 misses the ninth of 270. Each of the seventeen margins is strictly positive, contradicting a cover in every case.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) in 1,747 regional tests including 366 grouped tests. The minimum normalized lower bounds in units of $10^{-15}$ are 1,006,585,598 in [fast](fast.txt) and 1,006,585,599 in [signed](signed.txt) arithmetic, both in `012-3-2`. The [audit](audit.py) checks the projected addresses, ternary orbits, individual counts, the savings at 462 by scaled subtraction, the rank profiles and the grouped and averaged prices. See [the audit transcript](audit.txt).

An [independent transport check](transport.py) verifies the simultaneous binary and ternary normalizations for [419,904 joint assignments](transport.txt) and checks 98,496 physical counts.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B transport.py | diff -u transport.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
