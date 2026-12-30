# The placement of 270 for a proper first witness set in 111

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs](../trim88/README.md#conditional-theorem) and [the external estimates](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**270 occurs in one of $R_0,R_1$. If it is in $R_1$ it has a private point.**

## Seven domains

Suppose 270 is absent or outside both regions. In the absent case give it any nominal exterior address with its nonnegative price. By [the nine exclusions](../batch111/README.md#nine-exclusions), 250 and 280 are odd, 240 lies in one of the two regions and 378 is in $R_1$. Also [420 lies in one of the two regions](../full420/README.md). Impose this last condition in the mixed prices, leaving both halves of each region available. Neither 420 nor 280 is needed as a physical mark.

Take the same [seven domains](../batch111/README.md#seven-domains) for $A$ and the quarter $q$ of 88. In particular $B$ is full. Write $G$ for the [common digit of 70 and 210](../allLeft/README.md) modulo 5. The [witness in quarter 1](../locate270T/quarter.md) gives distinct rows at 10, 30, 40 and 60, and distinct lifts at 100 and 150 on the fifth row. The [private point of 70 in region 0](../both70/README.md) rules out the digits of 10 and 30 for $G$. On a [second witness](../liftR1/README.md#private-lifts-in-the-progression-of-42) in quarter 1 of region 1, the row of 40 is active and 70 has a private point. Thus $G$ is the digit of **100 or 60**.

The first two fields of a tag are $A$ and $q$. Use the following third fields.

| $A$ | $q$ | Fields |
|---|---|---|
|`012`|0, 1|`free`|
|`013`|1|`free`|
|`013`|0, 2|`out`, `in`|
|`012`|3|`out`, `100`, `60e`, `600`, `601`, `603`|
|`013`|3|`out`, `100`, `60e`, `600`, `601`, `602`, `603`|

Here `free` leaves 330 unspecified, `out` puts it outside $R_1$ including absence, and all other fields put it in $R_1$. Only in the last two rows with 330 in $R_1$ do we use the digit split. The field `100` means that $G$ is the digit of 100. In the remaining fields starting with `60` it is the digit of 60. The suffix `e` means 112 is even or absent and a numeral gives its binary eighth on the odd parity. Exchange the two eighths inside any quarter, transporting all finer binary addresses, to take representatives 0 through 3. For $A=$ `012` and $q=3$, interchanging quarters 0 and 2 preserves every prescribed address and both witness sets, so 0 represents both even quarters.

In transformed coordinates the large parity is even and regions 0 and 1 are residues 0 and 4 modulo 6. Prescribe $2q$ modulo 8 at 88 and twice the indicated eighth modulo 16 when specified at 112.

## Physical profiles

Use the [retained support](../sixQuarters/README.md#three-quarters-in-a-mixed-test) of 150 on $A$ in region 0, with the local reassignment from the failing first test only on its missing quarter. Retain all of 210 in region 1. Put [126](../force126T/README.md) on third zero in region 1. With $t$ a binary eighth, $j$ a ternary ninth, $k$ the ninth of 378 in region 1 and $z=0,1$, take lengths
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[1pt]
 &\quad+200[z=0][t\text{ odd}]+40[z=0][t\bmod4\in A],\\[1pt]
7b&=\min\{4,[t\text{ even}]+z(1+[3\mid j]+[j=k])+I\},\\[1pt]
11c&=1+z+[t\bmod4=q].
\end{aligned}
```
Here $I$ counts 112 only in fields `600` and `602` on its prescribed eighth. Truncating the lower count at 7 to four leaves room for both marks. Mark 70 except where removed below, and mark 210 and 330 in region 1 whenever prescribed there. Use [the physical comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$. For each test take separate upper bounds for the high and pure terms and a lower bound for credit over $k=0,1,2$. Every ninth is equivalent to one of these by a permutation within its third. All terms at 5 that enter the mixed bands are independent of $k$.

### When the common digit is the digit of 100

Use [the shortened first event](../share100T/README.md#shortening-the-first-event) in region 0 and on grouped tests of region 1. In region 0 count $1+[t\text{ odd}]$ forbidden lifts when $t\bmod4\in A$. These are 150 and, on odd eighths, 100. In the missing quarter use zero forbidden lifts, since reassignment may change the digits. In region 1 count just 100 on odd eighths. The argument for the shortened event uses only these exclusions, the lower singleton lengths and the marks. All mixed prefix prices are unchanged.

### When the common digit is the digit of 60

On each odd eighth of region 0 with $t\bmod4\in A$, the original row of 60 covers the trace of 70. Remove that trace and its mark. Keep 70 on the entire missing quarter, since its reassignment need not preserve the coincidence. In a regional test of the full progression charge the original price for 70, an upper bound by monotonicity of the support comparison. Elsewhere charge its full depth on tests retaining it throughout, and move it to the end of the price order with price zero if absent. The only intermediate case is the odd half with witness set `012`, where just quarter 3 remains, giving [binary depth three](../omit240T/README.md).

In region 0 on quarter 1 the length is $a=0.888$ and both the lower count at 7 and the number of marks there are zero. The selected mass at 5 is at most $0.112\gamma_5$, in place of the truncated $0.2\gamma_5$. Multiply just the pure bound there by $112/200$. The mixed bands and high bounds keep their usual truncation.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1,768 regional tests, 507 grouped. The minimum normalized floor is 941,850,330 in units of $10^{-15}$ at `013-3-600` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. This proves the asserted placement. If 270 is in region 1 and redundant, removing it leaves $A$ unchanged, contradicting the placement just proved. Removing a redundant class in region 0 could change $A$.

The [audit](audit.txt) independently checks the coverage of the positions, 629,440 projected residues, 321 physical profiles, the nine positions of 378 in rank calculations, the mixed support lengths, 23 distinct averaged requests and the grouped prices.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
