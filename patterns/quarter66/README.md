# Binary quarters when 150, 100 and 250 occupy the large parity

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Continue the [conditional proof for 66](../force66/README.md). These comparisons apply to the words `0100300` and `0100500` on the four grids `333D`, `333T`, `555D` and `555T`. They fix 150 in region 0 and 100 and 250 on the large parity. The three labels remain in the mixed list. Use the same [binary assignments and high increments](../quarters0100/README.md) with 22 on both large regions, 66 in its indicated small region and 88 anywhere on the large parity. In the D cases retain 256 on the large parity.

## Reading the filenames

Normalize 28 to 0 modulo 4 and 40 to $2s$ modulo 8, $s=0,1$, by interchanging binary digits on the large parity. Write $2h$ and $2p$ for the residues of 60 and 100 modulo 4. After the hyphen the first three digits give $s,h,p$. The code `222` allows all eight triples. The fourth digit gives the region of 66. The final letter `I` places 198 in region 1, `N` allows 0, 3 and 5, and `J` allows all four regions. An absent 198 can be included in N.

[Enumeration](cases.py) gives four files per D grid. The T grids use one J file for each triple in the table and two files I and N for every other triple.

| Grid | Region of 66 | Triples using J |
|---|---:|---|
| 333T or 555T | 3 | All except 101 and 111 |
| 333T | 5 | 100, 110 |
| 555T | 5 | 001, 011, 100, 110 |

## Loss on each test

Use the [singleton loss and sorting rule](../loss0100/README.md#a-sharper-comparison). For a test in region $z=0,1$ of depth $l$ and address $u$, keep quarters $q$ with $0\le q<4$ and $q\equiv u\pmod{2^{l-1}}$. The mandatory sum of singleton lengths in thousandths is at least

```math
A_q=208+240[ z=0 ]+200[ z=0,\ q\equiv h\pmod 2 ]+200[ q=s ]+40[ q\equiv p\pmod 2 ].
```

Here 10 and 250 supply 208, and 30 and 150 give 240 more in region 0. The remaining terms come from 60, 40 and 100. At cap $d/1000$ put $H_q=(\min(800,A_q)-d)_+/(1000-d)$. This allows repetitions and lies in $[0,(800-d)/(1000-d)]$. For each allowed orientation sort the losses increasingly, placing smaller values at the inner binary ranks. No discount is used on the small parity.

For mixed and high charges let $c$ be the minimum first entry over allowed orientations. At depth at most two let $b$ be the minimum second entry. At depth one let $S$ be the minimum sum of the four entries and put

```math
a=\min\{(800-d)/(1000-d),(S-b-c)/2\}.
```

Apply $c$ at binary ranks at least three, $b$ at rank two and $a$ at rank one, omitting unused ranks. For a fixed orientation the first entry and the sum of the first two are bounded below by $c$ and $b+c$. The full sum is at least $2a+b+c$. At fixed remaining ranks the charged rank-zero term of 5 increases with binary rank. Thus moving any excess from the two inner quarters to the outer half only decreases the saving. Both outer quarters have rank one. This proves the formula for a whole test, and the half and quarter tests use pointwise lower bounds. Apply the nonnegative high factors before using the binary increment comparison. For mixed labels subtract the discounts times the rank-zero increments computed with labels prime to 5 in their original relative order.

For a pure modulus with binary valuation at most $l$ the whole tested binary interval is present in its compatible rows. Use the mean discount $(2a+b+c)/4$, $(b+c)/2$ or $c$ at depths one, two or three respectively. For all other pure labels and the unlisted groups prime to 5 use the minimum $c$. Keep the original bounds on unlisted groups divisible by 5.

## Verification

The 54 files contain 4,596 regional tests, 7,310 shape records, 11,043 increment inequalities and 5,344 signed coefficients. The [first replay](replay.txt) and the [independent calculation](confirm.txt) obtain minimum margins of 98,860,961 and 98,860,963 at scale $10^{15}$, both in `333D-2223I`.

Use the [external inputs](../choice389/README.md#replay) and run here. The `--fast` option for `check.py` uses the Note 25 integer helper. The same option after the worker count for `confirm.py` uses the [separate accelerator](../loss0100/FAST.md). The optional numerical search discards all multipliers and retains only the test locations, caps and orders.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/new-quarters 333D-2223I
~~~
