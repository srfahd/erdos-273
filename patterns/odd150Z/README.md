# The parity of 150 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0100000`, **150 must occur with an odd residue and a private point.** Its progression modulo 6 is either that of 30 or that of 42. Its residue differs from that of 10 modulo 10 and from that of 30 modulo 30.

## Proof

Use the [35 geometries](../loss0100/README.md#geometry) and the [whole-region comparison](../joint0003/README.md#the-binary-calculation). The word puts 30, 60 and 66 in region 0 and 42 in region 1. Charge 10, 22, 28, 40, 70, 88 and [the odd class at 100](../odd100Z/README.md) in both large regions. Suppose 150 is absent or even. Allow it either small region, with no compulsory length. Leave 126, 198, 250 and 270 unrestricted.

In a large region $z$ normalize 40 to quarter zero, and let $h,p$ denote the halves of 60 and 100. In the notation of the whole-region calculation, the singleton lengths at 5 in thousandths have lower bounds

```math
n_q = 200(2-z) + 200[q=0] + 200[z=0][q\bmod 2=h] + 40[q\bmod 2=p].
```

The last term follows from $100=4\cdot25$. Use $b=200(2-z)$ and minimize the mean of the four discounts over $h,p$. These are exactly the earlier estimates with $e_{100}=1$ and $e_{150}=e_{250}=0$. In particular the aligned choice $h=p=0$ leaves one half with length bound $b$ throughout, giving the required upper bound on the outer discount. All three labels stay in the mixed comparison. The only required lower length among them comes from 100.

The [integer calculation](replay.txt) enumerates both small regions for 150 and both parities for 250. The [rational calculation](confirm.txt) maximizes these charges separately after combining the weighted tests. The [audit](audit.txt) covers $2048\cdot2\cdot2=8192$ assignments. Counting each geometry separately gives 1,928 regional tests and 5,377 shape records. The minimum normalized lower bounds, rounded down in units of $10^{-15}$, are 26468121726 and 26468121727, both in `Z-331O`. This contradicts the nonpositive comparison required for a cover.

Deleting a redundant 150 would give the excluded case of absence. Its private point cannot belong to the third odd progression, covered by 6. The residue restrictions follow since both 10 and 30 divide 150.

## Verification

The [routing table](routes.py) uses 20 distinct vectors. Nine are reused from the [preceding calculation](../odd100Z/README.md) for all six grids ending in B and for `53X`, `550` and `551O`. Among the eleven new vectors, `Z-333T` serves nine geometries and `Z-555T` serves eight. All prices and margins are recomputed for the actual geometry and restrictions. The suffix in a reused filename identifies the source of the weights only.

Run here with [the two external directories](../choice389/README.md#replay). Compare the first two outputs to the archived transcripts before auditing. Both calculations accept a final `--fast`, using the [Note 25 helper](../case375/README.md#replay) and the [mixed accelerator](../loss0100/FAST.md), respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~

The [orientation test](orientations.py) additionally checks the sorted discounts for all 801 caps on the grid, both regions and all sixteen choices of the residues of 40, 60 and 100 before normalization. It checks the partial sums at lengths one, two and four. The outer two quarters form a single rank band, so only their combined contribution enters. It also checks the grouping of the 2,048 geometry assignments. The [transcript](orientations.txt) is reproduced by

~~~sh
python3 -Bu orientations.py "$NOTE25" "$UPDATE" 1
~~~
