# The location of 150 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem) and word `0100000`. In original coordinates let $R_0,R_1$ be the progressions modulo 6 of 30 and 42, respectively. Then **150 occurs in $R_0$ and has a private point there**. In particular its digit modulo 5 differs from that of 30.

## Proof

The [parity theorem for 150](../odd150Z/README.md) already gives a private point in one of these two progressions. Suppose 150 lies in $R_1$. Again use the [35 geometries](../loss0100/README.md#geometry) and the [whole-region comparison](../joint0003/README.md#the-binary-calculation). Place 30, 60 and 66 in region 0 and 42 and 150 in region 1. Charge 10, 22, 28, 40, 70, 88 and [the odd class at 100](../odd100Z/README.md) across both large regions. The labels 126, 210 and 270 remain unrestricted.

Separate the original parity of 250. Branch `E` allows 250 to be even or absent and charges it across both small regions. Branch `O` puts 250 on the odd parity and charges it across both large regions. Write $e=0$ in `E` and $e=1$ in `O`. In a large region $z$ normalize 40 to quarter zero, and let $h,p$ denote the halves of 60 and 100. In units of $1/1000$ a lower bound for the sum of singleton lengths at 5 in quarter $q$ is

```math
b=200(2-z)+40[z=1]+8e,\qquad
n_q=b+200[q=0]+200[z=0][q\bmod 2=h]+40[q\bmod 2=p].
```

Since $150=6\cdot25$, its length $1/25$ applies everywhere in region 1. The odd class at 250, when counted, contributes $1/125$ everywhere on the odd parity. These bounds require no disjointness. All three labels 100, 150 and 250 remain in the mixed comparison. Apply the [binary calculation](../joint0003/README.md#the-binary-calculation) with this $b$ and these four lengths. For the upper bound on the outer discount take $h=p=0$ in the minimum, leaving half the quarters at the baseline $b$.

In `O` on `555T` distinguish three destinations for 198. Branches `O0` and `O1` put it in regions 0 and 1, respectively. Branch `O35` allows either small region, including absence by a nominal assignment. In every other case the destination of 198 is unrestricted. In particular no compulsory length is used for 198.

The [integer calculation](replay.txt) enumerates the four destinations of 198, combining geometrical assignments with identical prices. The [rational calculation](confirm.txt) maximizes the combined charge after summing the weighted tests. The [audit](audit.txt) covers $2048\cdot2\cdot4=16384$ assignments exactly once. Across the 72 branches the integer calculation performs 512 comparisons. Counting each branch separately gives 3,697 regional tests and 9,000 shape records. The minimum normalized lower bounds, rounded down in units of $10^{-15}$, are 677114587 and 677114588, both in `E-335O`. This contradicts the nonpositive comparison required for a cover. Thus 150 lies in $R_0$. Agreement with 30 modulo 5 would put it entirely inside the class of 30.

## An exchange with 100

Delete 100 and 150. **The uncovered integers in $R_0$ must occupy at least two residues modulo 100.** Otherwise put 100 on a residue covering them. In $R_1$ every gap belongs to the old class of 100. Its projection modulo 50 intersects $R_1$ in a single class modulo 150 by odd parity, $\gcd(6,50)=2$ and $\operatorname{lcm}(6,50)=150$. Put 150 there. The third odd progression is covered by 6 and both deleted classes were odd. This preserves the frame and the word and gives a cover with 150 in $R_1$, just excluded.

In particular **if 100 agrees with 30 modulo 5, then 60 and 150 differ modulo 5**. Indeed the old trace of 100 in $R_0$ is then covered by 30. The gaps there are precisely the private points of 150. They must meet both lifts of 150 modulo 300, since $\operatorname{lcm}(100,150)=300$. If 60 and 150 agreed modulo 5, they would agree modulo 30 because they both lie in $R_0$. Their intersection would cover one of these two lifts, since $\gcd(60,150)=30$ and $\operatorname{lcm}(60,150)=300$.

## Verification

The [routing table](routes.py) uses 64 vectors. In branch `E`, the vector for `333T` also serves `331T`, `333D`, `333O`, `335D`, `335O` and `335T`. The vector for `555T` also serves `551T` and `553T`. All prices are recomputed for the actual geometry. The [orientation check](orientations.txt) tests the two implementations of the loss bound for 801 caps, both regions, both parities of 250 and all sixteen orientations of 40, 60 and 100.

Run here with [the two external directories](../choice389/README.md#replay). Compare the first two outputs to the archived transcripts before auditing. The first three commands accept a final `--fast`, using the [Note 25 helper](../case375/README.md#replay) for the first and third commands and the [mixed accelerator](../loss0100/FAST.md) for the second.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B orientations.py "$NOTE25" "$UPDATE"
python3 -B audit.py
~~~
