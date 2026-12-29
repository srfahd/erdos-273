# Locating 270 in 333D, 335D and 335T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [one of the three geometries](../loss0100/README.md#geometry) `333D`, `335D` or `335T`. Then **the orientation is 111, 250 has the large parity, 126 and 198 are in region 1, and 270 is in region 0**. All four labels are necessary.

## Proof

Use [the position cases](../common555D/README.md#proof) with the [common digit of 70 and 210](../unionPortfolio/README.md). Every orientation other than 111 receives its own comparison. Within 111, exclude successively 250 on the small parity (A), 126 outside region 1 (B), 198 outside region 1 (C), and 270 on the small parity (S) or in region 1 (L). A missing or inactive label among these four may be assigned nominally to a small region at the stage when its location is tested. This leaves only R. All comparisons are made anew for the specified geometry.

The cases have 81 full rows in each large region. For the small regions use [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns). In region 3, 108 and 162 remove twelve of the widest rows. In region 5, 96 and 192 remove twelve columns. The position of 486 determines which region loses one more widest row. In T delete a further column in both small regions. In D charge 256 at all permitted locations on the large parity.

| Geometry | Region 3 | Region 5 |
|---|---|---|
| `333D` | 14 rows of width 48 and 27 of width 16 | 54 rows of width 36 |
| `335D` | 15 rows of width 48 and 27 of width 16 | 53 rows of width 36 |
| `335T` | 15 rows of width 47 and 27 of width 15 | 53 rows of width 35 |

For the orientation bits $s,h,p$, set $I=1$ in B, C, S and L and zero otherwise. Set $J=1$ in C, S and L and zero otherwise. Use [the binary and ternary coordinates](../unionR1L/README.md#locations). When $J=1$, put 126 on the first third of region 1. In S and L keep the region of 198 but release its third. Thus in L the ninth $y$ of 270 can be normalized to 0 if in the third of 126, or to 1 in either other third. This uses swaps of the last two thirds and permutations of the ninths within each third. No further ternary placement is fixed there.

Apply the same [physical estimate](../aheadWide/README.md#proof) to the following individual lengths before the common digit.

```math
\begin{aligned}
1000a &= 200 + 240[z=0] + 8I + 40[q\bmod 2=p] + 200[q\bmod4=s]\\[1pt]
      &\quad + 200z[q\bmod2=h] + 200z[\mathrm{L}][j=y],\\[1pt]
7b &= [q\text{ even}] + z(1+J[j\bmod3=0]),\\[1pt]
11c &= 1+z.
\end{aligned}
```

The new term at 5 is the condition left by 270 after fixing its parity and ternary address in L. Keep just its region when projecting its mixed charge. Use the [enlarged event](../six/events.md) with $1+z$ targets on one digit and the optional targets switched off. Group 70 and 210 in region 1 for the mixed comparison when $2v_7\le1$. All base floors are already positive before additional mixed credits. Each contradicts the nonpositive comparison required for a cover.

## Verification

There are twelve cases per geometry, with two comparisons in L. The [verifier](check.py) takes the six files for 010, 011, 100, 101, 111B and S from [the earlier location calculation](../aheadWide/README.md) and the other six from this directory. The first transfer failed for 111B in `335D` and for 110, 111A and 111C in `335T`. For these four comparisons it uses separate files prefixed by the geometry. The minimum floors in units of $10^{-15}$ are identical in the [fast](fast.txt) and [signed](signed.txt) checks.

| Geometry | Minimum | Case |
|---|---:|---|
| `333D` | 1038010824 | 111B |
| `335D` | 40709873533 | 110 |
| `335T` | 9590755516 | 000 |

The [audit](audit.py) checks 45,756 of the 46,080 nominal placements in each geometry, leaving 324 in R. It checks all four diagrams in each geometry, 1,227,824 projected residues and 150,912 physical cells with multiplicity over 3,740 regional tests. There are 920 grouped requests. No test needs an individual eighth.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
