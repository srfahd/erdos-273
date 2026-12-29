# The position of 486 when 256 is absent or odd

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [two pairs theorem](../extend355/pairs.md). Let $x$ be the common small region of 108 and 162.

* **If 256 is absent or has odd original residue, 486 has a private point and lies in $x$. The five classes at 96, 108, 162, 192 and 486 are then pairwise disjoint as subsets of the integers.**
* **If 486 is absent or outside $x$, 256 has a private point and even original residue. The private points of 108 occupy at least two residues modulo 243. So do those of 162.** If 486 is absent or in region 0 then $x=3$.

The [six coordinates](../opposite/coverage.txt) are the regions of 108, 162, 486, 96 and 192 and the parity of 256. Write them as $(x,x,z,8-x,8-x,t)$. Here `D` means $t=0$ (odd original residue) and `T` means $t=3$ (even original residue). Missing classes can receive any nominal destination.

## Five exclusions

The [earlier comparison](../fine70/short.md) excludes `330D` and `550D`. The [first two new exclusions](README.md) remove `550T` and `551D`. We now exclude `331D`, `553D` and `335D`. Thus $t=0$ requires $z=x$, and $z=0$ requires $x=t=3$.

If 256 is absent or odd, removing a redundant 486 or taking it absent would allow $z=0$ with $t=0$. Hence 486 has a private point. It is disjoint from 96 and 192 by the different residues modulo 6. Agreement with 162 modulo 162 would put its entire class inside 162. To check disjointness from 108, both residues are even in the original coordinates and $a_{108}\equiv2\bmod4$, since 108 has a private point and 4 covers residue 0. An intersection would imply agreement modulo $\gcd(108,486)=54$. Every private point of 486 is 2 modulo 4, so agreement modulo 27 would place that point in 108, a contradiction.

If 486 is absent or outside $x$, assigning $t=0$ is impossible. A redundant 256 could be removed while keeping the given location of 486, or choosing $z=0$ if 486 is absent. This proves the assertion about 256.

## Moving three classes

Suppose 486 is absent or outside $x$. The original classes of 108, 162 and 486, when present, are mutually disjoint. Removing any subset of these classes uncovers only their private points.

Recall the [exchange for 162](../extend355/pairs.md#consequences-by-exchange). If all private points of 162 had a single residue modulo 243, put 486 on that residue with even parity. Place 162 over the old 486, possible since $162\mid486$, or omit 162 if 486 was absent. This contradicts the necessity of 162 in the region of 108.

If all private points of 108 had a single residue modulo 243, put 486 on that residue with even parity. Place 108 at 2 modulo 4 and at the old residue of 162 modulo 27. This covers every private point of the old 162, since 4 covers residue 0. As before put 162 over the old 486 or omit it. The new 108 still lies in $x$ and 162 cannot be there. Both moves preserve the frame and the condition at 88, giving the required contradictions.

## The three remaining comparisons for the theorem

For each tuple use the [first partition](README.md#first-partition) with the same correction as in `551D` and the [support bound](../tail355/README.md). The [retained widths](../next180/README.md#physical-comparisons) keep all 81 rows in region 0. Only `331D` loses a row in region 1. The [verifier](plain.py) checks that the first files cover precisely the complement of the [specified exceptional cells](cells.py) among 168.

| Tuple | Cells excluded at first | Files | Regional tests | Cells left at `1111` |
|---|---:|---:|---:|---|
| [331D](331D/replay.txt) | 160 | 41 | 3,639 | [ELL, ESL, ESS](../lift331/README.md) |
| [553D](553D/replay.txt) | 161 | 39 | 3,670 | [ELL, ESL](../lift1111/README.md) |
| [335D](335D/replay.txt) | 161 | 47 | 4,065 | [ELL, ESL](../lift335/README.md) |

In each row the other five cells are `1010Y-E` with all four suffixes, and `1110Y-ESL`. For `1010Y` the [thirds of 180](../next180/README.md) cover eleven cells. The [extra comparison at 336](../mark336/README.md) handles `335D-1010Y-ESS`.

For `1110Y-ESL` use [H1, Q1 and Q3](README.md#key-1110y). In H1 use 71 of the 72 rows outside the ninth of 270 for the overlap and retain the ordinary excess on the nine marked rows. Q1 uses the quarter comparison without specifying 180 or 240. In Q3 distinguish the nine positions of 180 and add its compulsory contribution where applicable. As before use the larger of the overlap and the excess on each cell. All positions of 240 are allowed throughout. The [verifier](others.py) checks the partition and [33 comparisons](others.txt) with 4,073 regional tests, including 1,550 double events. The minimum normalized margin times $10^{15}$ rounded down is 2,091,760,932.

## Reproduction

Use the [two external inputs](../choice389/README.md#replay) and run from this directory. The optional accelerators use `--fast --paired`. The linked verifiers handle the other exceptional cells. The [combined replay](../thirds0103/status.md#reproduction) includes all five exclusions.

~~~sh
for g in 331D 553D 335D
do
    python3 -Bu plain.py "$NOTE25" "$UPDATE" "$g"
done
python3 -Bu others.py "$NOTE25" "$UPDATE"
~~~
