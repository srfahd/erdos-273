# The remaining quarter of 333T and the exclusion of 0101000

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) for Erdős problem 273. **If 60 lies in the progression of 42 modulo 6, then 66 lies in that progression, and 22 has a private point there.** This holds whether or not 88 is present.

The [six-word reduction](../force66/README.md) already forces the presence and odd residues of 22 and 66. The two classes are disjoint and each has a private point. The only remaining word in which 60 is in the progression of 42 and 66 is in the other large progression is `0101000`. We exclude this word below.

To see the last assertion of the theorem, write $R_0,R_1$ for the progressions of 30 and 42 respectively. Suppose 60 lies in $R_1$ and 22 has no private point there. Put 22 over the old 66 and place 66 on the intersection of the old 22 with $R_0$. This intersection is a single class modulo 66 by the Chinese remainder theorem. The old 22 was disjoint from the old 66. Its points in $R_1$ remain covered by unchanged classes and the third odd progression is covered by 6. This is a new cover with the same frame and 60 still in $R_1$, but 66 in $R_0$, contradicting the exclusion.

## Exhaustion of the word

| Stage | What remains |
|---|---|
| [Regional assignments](../regions1000/README.md) | 352 of the 131,072 tuples, split into the following two branches |
| [First branch](../row270/README.md) for `555T F`, all destinations of 126 | Four choices of the quarter of 88 and region of 180 |
| [Joint rows of 180 and 270](../rows180/README.md) | No case in that first branch |
| [Second branch](../all270/README.md) outside `555T`, with 126 in region 1 | Only `000` for 198, 270 and the relative halves of 40 and 60, in eleven geometries |
| [Binary quarters](../lift270/README.md) on those eleven | Only `333T-111EJ` |
| [Last split](check.py) below | No case |

In `333T-111EJ` both 198 and 270 are in region 0 and 126 is in region 1. In the notation of the binary quarter argument, 28 is in the even half, 40 in quarter 1, 60 and 100 in the odd half and 88 in quarter 0 after normalization. The location of 180 is free.

## One additional ninth at 7

The file `N378` places 378 outside region 1, including absence. Use precisely the preceding [prices](../lift270/README.md#prices). In `S378` the class at 378 is present in region 1. Since $378=2\cdot 3^3\cdot 7$, this supplies an additional length $1/7$ in one ninth of the rows. Replace the lower bound on the individual restrictions at 7 in region 1 by

```math
 b_0=(1+[q\text{ even}]+[\text{third of }126]+[\text{ninth of }378])/7.
```

Use the [pair flow and product of surviving factors](../rows180/README.md#a-second-discount-from-the-pair-flow). There are two types of relative location, according as the ninth is inside the third or disjoint from it. Both are admitted. At least five ninths avoid both classes. At a fixed binary rank the maximum surviving weight occurs on all of those rows, since the 5 contribution in this region is constant across rows. The three inner ninths therefore have equal maximum weight. Take the average of the other six on ternary rank 1 and then the separate maxima over both relative positions. Pure labels use the same physical product rule as before. No extra discount is subtracted from the mixed or unlisted charges.

The [first calculation](replay.txt) and the [second calculation](confirm.txt) give minimum normalized margins of 5090361292 and 5090361293 at scale $10^{15}$. The first holds the row of 378 fixed and varies the third of 126. The second fixes the third and tests one row inside and one outside. Both contradictions apply before imposing any finer residue at 180.

## Reproduction and scope

Use the [two external directories](../choice389/README.md#replay). The first command accepts `--fast` after both paths and the second after the worker count. The audit checks the partition and the margins in the archived transcripts. Run the price calculations in the linked stages to regenerate those transcripts independently.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

To check all seven stages at once, build the [Note 25 helper](../case375/README.md#replay) and the [mixed cost helper](../loss0100/FAST.md). Run the following in this directory.

~~~sh
python3 -B reproduce.py "$NOTE25" "$UPDATE" --parallel 8
~~~

The [driver](reproduce.py) compares the output of fourteen price calculations and three audits with the stored transcripts. The optional `--parallel` limit defaults to two concurrent commands.

This leaves [five words](audit.txt) within the twelve-pair family. The [external bounds](../high389/README.md) remain hypotheses. No additional row of the external list has been eliminated.

## Test of direct reuse

The [transfer diagnostic](transfer.py) holds the twelve final comparisons fixed, including their orientations of 40, 60 and 100. It changes the placement of 66 to region 1, either retaining 88 in quarter 0 or moving it to the small parity. It also tests both large destinations of 198. No discount in these twelve files depends on 66, 88 or 198. Only the listed charges of the moved labels change. For each, the diagnostic subtracts the old weighted charge from the new after summing over all compatible tests. If the original normalized margin has recorded floor $m$ at scale $10^{15}$ and the scaled charge change is $x$, the new scaled margin is strictly less than $m+1-\lfloor x\rfloor$.

All [48 upper bounds](transfer.txt) are negative. This rules out direct reuse of those particular weights on the indicated placements in `0101100` and `0101103`. It gives no feasibility claim for either word. Reproduce the calculation with `python3 -B transfer.py`, optionally appending `--fast`.
