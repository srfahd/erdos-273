# The 50 exceptional pairs when the residue at 28 is even

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume [the earlier parity result](../class28/README.md) with its external inputs and the [whole-region comparison with unrestricted early targets](../high389/README.md). Suppose a finite covering by single congruence classes at distinct moduli $m=p-1$, with $p\ge5$ prime, has

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Write $(a,b)=(a_{36},a_{72})$ in standard ranges, inserting zero if missing. Assume $a$ is even or 1 modulo 6, with $a$ different from 6 and 30. Assume that **28 has even residue**. By [class40](../class40/README.md), both 28 and 40 occur with private points and 40 is odd. By [class28](../class28/README.md) there are only 50 possible pairs, including $(10,6)$. They have either

* $b$ equal to 6 or 30, or
* $a\equiv10\pmod{12}$, $b\equiv22\pmod{24}$ and $a\not\equiv b\pmod9$.

**In these circumstances, 22, 30, 42, 60 and 66 must all occur with odd residues and private points.** A private point belongs only to its own class. For some ordering $(R,S)$ of 3 and 5 modulo 6,

```math
 a_{30}\equiv a_{60}\equiv R\pmod6,\qquad a_{42}\equiv a_{66}\equiv S\pmod6.
```

In particular the classes at 22 and 66 are disjoint, since 22 divides 66. The classes at 30 and 60 are also disjoint. Only the location of 60 with 30 remains open. This conclusion requires 28 to have even residue.

## Proof

Use the template $(10,6)$. Translate by one and interchange ternary digits on the new odd numbers as in [choice389](../choice389/README.md#statement-and-domain). Index the regions by $3(x\bmod2)+(x\bmod3)$. After removing 4, 6, 12, 16, 18, 36 and 72, the free counts in regions 0 through 5 on the grid modulo 144 are $(24,24,0,4,0,6)$. Regions 0 and 1 are interchangeable. The transformed placements at 10 and 40 are even. The transformed placement at 28 is odd.

Use whole regions. Split in the order **30, 42, 22, 66, 60**. A multiple of 3 receives one live index 0, 1, 3 or 5. The label 22 receives 0 for transformed even and 3 for transformed odd, allowing it to serve every region of that parity. Exchange 0 and 1 simultaneously on all labels if necessary to omit code 1 at the first split. Any absent label or label serving no selected position can be given a live location, as its charge is zero.

The [checker](check.py) reads twelve exact certificates. Each uses only the regional terms `p` and shape terms `H` of [the whole-region proof](../choice389/README.md#weighted-proof), with the assembled [high allowances](../high389/README.md). It checks 830 regional terms and 1,236 shape terms. The least positive normalized margin multiplied by $10^{15}$ and rounded down is 6,598,300,612. Hence the 382 normalized tuples matching one of the checked prefixes are impossible. The other two tuples out of 384 are `01010` and `01011`. The first four digits specify the placements other than 60. A missing label among the five split labels could be given code 3, contradicting the surviving tuples. Deleting any one of the five if it lacked a private point would preserve a cover with that label missing.

### Ruling out `01011` by quarters

In this branch the transformed classes at 42, 60 and 66 all belong to region 1, and 30 belongs to region 0. The transformed parities are even for 10, 22 and 40, odd for 28. No other assignment is required. Normalize 40 to residue zero modulo 8 by flipping second and third binary digits on the entire transformed even parity. This fixes the other parity, including 28. Use [the binary tree](../quarter389/README.md#high-charges-on-a-binary-tree) with $s=0$, keeping the two smaller regions whole. They now have row widths $(3,1,0)$ and $(3,3,0)$ modulo 9. There is no reservation.

Here the [high comparison](../high389/README.md) is a single increasing supermodular set function $F$ for the entire schedule. At each depth replace the ordinary increment by

```math
 F(P\cup L)-F(P)
```

with $P$ the preceding active labels and $L$ the current block. For raised nonbinary ranks at the same depth we have $P\subseteq P'$ and $L\subseteq L'$ with $L$ disjoint even from $P'$, because block membership is fixed before sampling. The increment increases weakly on enlarging $P$ by supermodularity and then enlarging $L$ by monotonicity. The exact sum over groups still telescopes. Keeping compatible groups and enlarging their preceding sets gives the same upper bound for a restricted test. Common increments at ternary rank zero use the same function in both regions. This proves the tree inequalities for this schedule. No individual payment is treated as a separate increment.

The [additional certificate](last.json.gz) has 124 tests and 322 auxiliary terms. Both replays give normalized margin at least $543219083/10^{15}$. This contradicts coverage on `01011`. Hence `01010` is the unique surviving tuple. Reversing the relabeling gives the claimed arrangement.

### Transfer

The [transfer check](lift.py) takes the same [subset and permutation rule](../choice389/README.md#extension-to-all-1296-pairs-with-even-36) over all 2,592 pairs. On 1,056 of them the two original odd regions remain full and the even regions admit simultaneous subsets with the template row widths and no larger pure maxima. This includes all 50 exceptions. The subsets and permutation are chosen before any placement decisions. The original odd part agrees pointwise, so all of its binary subdivisions survive the same transfer. The stated physical locations in the original odd parity therefore remain valid up to the exchange of its two full regions.

## Replay

Set NOTE25 and UPDATE as in [the earlier replay](../choice389/README.md#replay). In this directory run

~~~sh
python3 -B lift.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu last.py "$NOTE25" "$UPDATE" --fast
python3 -Bu rebuild_last.py "$NOTE25" "$UPDATE" 2
~~~

Compare [lift.txt](lift.txt), [replay.txt](replay.txt), [confirm.txt](confirm.txt), [last.txt](last.txt) and [rebuild_last.txt](rebuild_last.txt). Omit `--fast` for the Python low prices. The [second calculation](confirm.py) reconstructs the high allowances separately, computes the geometry on the original positions and charges 22 and 28 across all live regions of the allowed parity. All local calculations are exact.

The [optional generation](search.py) uses the [priorities dependencies](../priorities/README.md#replay). Set the output prefix to a writable temporary path.

~~~sh
python3 -Bu search.py "$NOTE25" /tmp/k "$UPDATE"
python3 -Bu ../quarter389/search.py "$NOTE25" "$UPDATE" /tmp/last.json.gz 0 even28
~~~

The search uses floating point. In the initial whole-region search the negative objectives at the stopping points for `01010` and `01011` were about −0.000516 and −0.000145 after division by 1,000. They give no evidence of an actual cover.
