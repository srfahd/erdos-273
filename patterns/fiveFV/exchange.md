# Reassigning multiples of the compulsory moduli

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Assume [the five simultaneous placements and their hypotheses](README.md#conditional-theorem). Thus the original cover is in word `0100100`, geometry `555T` and orientation `111`, with 150 in $R_0$, 210 in $R_1$ and common digit $F$ of 70, 100, 150 and 210 modulo 5. All statements use original coordinates. Write $H$ for the half of 28 and $K$ for the half of 100. A quarter is a residue modulo 8 on the odd parity.

## A forbidden projection

Suppose a modulus $n$ must occur and a residue $a$ modulo $n$ is impossible for it. Let $D$ be a finite family of admissible proper multiples of $n$, each absent or projecting to $a$ modulo $n$. Suppose changing these labels and $n$ preserves the hypotheses forcing the restriction. Then **the private points of $n$ cannot be covered by one class per modulus of $D$**. In particular they occupy at least $|D|+1$ residues modulo $\operatorname{lcm}(\lbrace n\rbrace\cup D)$.

Indeed put $n$ at $a$, covering all the old classes at $D$. They were disjoint from the old $n$. Thus the only points still needing coverage are private points of $n$. Restoring those with $D$ would give a forbidden cover. If there were at most $|D|$ projected private residues one could assign each to a separate modulus by reduction.

The following applications use only moduli outside the defining data. They follow from [the five placements](README.md), [the placement of 270](../even250FV/README.md), [its digit in region 0](../leftRowFV/README.md), [its digit in region 1](../right40FV/README.md), and [the parity of 250 in region 1](../right250FV/README.md). In the second column, absent also qualifies. For a present auxiliary the condition refers to its old class.

| Required modulus | Condition on the auxiliary | Necessary private points |
|---|---|---|
| 240 | 1200 outside $R_0\cup R_1$ | At least two residues modulo 1200 |
| 250 | 750 even or in the progression covered by 6 | One in each of $R_0,R_1$ |
| 270 | 540 outside $R_0\cup R_1$, in $R_0$ with digit other than 40, or in $R_1$ with digit other than 30 and 60 | One on each half modulo 4 |
| 330 | 660 outside $R_1$ | One on each half modulo 4 |
| 378 | 756 outside $R_1$ | One on each half modulo 4 |

For the row at 250, the projection of an odd 750 in the progression of 6 need not be forbidden. Such a 750 can be discarded since 6 covers it, without affecting the private points of 250. Apply the absent case. The three lifts of 250 modulo 750 are its three odd progressions, only two of which can contain private points. Hence in this row 250 avoids both the digit of 30 modulo 5 and the lift of 150 modulo 25. For the row at 270, when 270 lies in $R_0$ the private point on $K$ lies in quarter 3 since 40 covers quarter 1 of its class.

Whether 270 lies in [region 0](../evenLeftFV/README.md) or [region 1](../evenRightFV/README.md), 88 occupies quarter 3. Also 112 is on $H$ by the corresponding comparisons in [region 0](../even112LFV/README.md) and [region 1](../even112RFV/README.md). Here 88 is part of the word. Replacing it leaves the twelve-pair frame intact, so the [word reduction](../finish1100/README.md) restores its odd parity, and a proposed even residue is already impossible. Thus 352 absent or outside quarter 3 forces private points of 88 in at least two residues modulo 352. Likewise 336 absent or outside the residue of 28 modulo 4 forces private points of 112 in each large region. The class of 250 has a new lift of $F$ modulo 25 in [region 0 for 270](../newLeftFV/README.md) and [region 1 for 270](../newRightFV/README.md). Hence the two-region conclusion at 250 holds whenever the projection of 750 lacks such a lift.

## Four separate requirements

By [the four exposed residues](../three840FV/README.md), the classes of 280 and 420 occupy four distinct traces modulo 840 in $R_0\cup R_1$. Each trace contains a private point of the corresponding class. In particular

```math
a_{280}\not\equiv a_{420}\pmod{140}.
```

Otherwise their intersection would be one of the traces since $\gcd(280,420)=140$ and $\operatorname{lcm}(280,420)=840$.

Let $E$ be any finite family of **absent** admissible proper multiples of 840. On each of the four traces, the private points of its label occupy at least $|E|+1$ residues modulo $M=\operatorname{lcm}(\lbrace840\rbrace\cup E)$. If one trace failed, insert one class of a different modulus from $E$ for each of its private residues by reduction. The defining placements remain fixed. Insertions cannot create new private points of the old label, so that trace would have none. This contradicts the four-trace conclusion applied to the new cover.

For example, absence of 2520 forces at least two of the three lifts of **each** trace modulo 2520 to carry private points. If 2520 and 4200 are both absent, there are at least twelve private residues of 280 and 420 together modulo 12600.

## A restriction on the column of 210

Here columns are residues modulo 7. Suppose 420 is in $R_1$ and the column of 210 is the column of 28. Then **420 has digit $F$ and 210 has a private point in each of quarters 1 and 3**.

Indeed 28 covers the entire half $H$ of 210. The old 420 is disjoint from 210, since otherwise it would be contained in 210 and have no private point. Move 210 to the projection of 420 modulo 210 and place 420 on the old 210 restricted to $K$. This preserves coverage, as well as the frame, word, geometry, orientation, location of 150 and membership of 210 in $R_1$. By [the common-digit theorem](../common111V/README.md) applied after the move, the new 210 has digit $F$, so the old 420 did too. Now the [four-trace result](../three840FV/README.md) applies to the new covering. Its two private points of 420 in quarters 1 and 3 are private points of the old 210 there, as the old 420 was disjoint from that class.
