# Fixed placement experiment at 131

This diagnostic extends the [uniform 127 calculation](../next/projected.md)
by one stage, retaining the same multipliers and the same compositeness
screen through 127. At the smallest target in millionths with positive
nominal escape, $t=0.186183$, the [131 stage](stage131.txt) and
[first crossings](cross131.txt) give $R<1.194496852263700$ and
$\Delta=0.008314133506312984$. The corresponding nominal margin
$1+t-R+\Delta$ is about $2.8124\cdot10^{-7}$. This would be a uniform
lower bound only if the discount could be verified at every placement.

Use the same [21 fixed inputs](../next/phases.txt) as in the
[earlier experiment](../next/README.md). Each consists of the 16 core
phases followed by the choices modulo 180 and 210. Apply the combined
tariff list and the single and joint projected-phase tests. The [recorded run](../../checks/probe131.txt)
leaves seven inputs open, numbered 4, 6, 10, 12, 16, 19 and 21.
For each unresolved row the last number is a tested forest deficit in units
of $1/(100H)$, with $H=16003008000000000$. It measures neither the
remaining deficit after partial conditional search nor the best achievable
bound. Closing these particular inputs would still leave the other
placements to be checked.

The crossing traversal uses 512,149,315 nodes, including 445,917,283 leaves.
The input to the compositeness test is at most
$131\cdot127\cdot4\cdot10^{11}+1<2^{53}$ and the probability calculation
uses at most $31+\lfloor\log_2(4\cdot10^{11})\rfloor+1<70$ floors per
path. The greatest power of 131 through $10^8$ is $131^3$ and
$(13100+268)268\cdot30000\cdot131^3<2^{63}$. The
[reverse replay](pay131.txt) checks the finite payments.

From the repository root run

    python3 -B -m cut.after.probe --rebuild

Omitting the flag reuses the recorded data. The flag checks the
additional stage, payment replay and crossing only.

## With the conditional rectangle bound

Append `--rectangles` to the command above to try [the new conditional estimate](rectangles.md), including the eight-policy retry. It closes [all 21 fixed inputs](../../checks/rectangles131.txt). This comparison tests the specified 18-tuples only. The [full search](check.py) branches over every 16-class root that reaches the first pass, then over all its remaining children.
