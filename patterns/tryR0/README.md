# Two inconclusive comparisons with 150 in the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Take 150 in $R_0$ and 210 in $R_1$. Leave 126 unrestricted. The two comparisons here concern orientations `101` and `111` only.

**Neither saved comparison yields a contradiction.** These values do not prove the existence of a covering, the feasibility of all inequalities, or a bound on what other tests or weights could achieve.

## Calculation

Start from [the two-event comparison](../bothR1/README.md#proof) with the following changes.

* Move the compulsory individual length $1/25$ at 5 from 150 to region 0. Require residue 0 modulo 6 for 150 in transformed coordinates and residue 4 modulo 6 for 210.
* Allow every projected residue of 126. Use no compulsory length from this class.

Thus 70 is marked in both large regions and 210 is a second individual target in region 1. No relation between their digits is used. Retain the ordinary mixed prices, without an extra intersection or overlap credit. Over the binary eighths $q$ the compulsory lengths before marking the targets are

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\bmod 2=p]+200[q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b &=[q\text{ even}]+z, \qquad 11c=1+z .
\end{aligned}
```

The [eight-orientation convention](../even210/README.md#physical-lengths) gives the digits $s,h,p$ in that order. The high and pure bounds use the same event widths as the earlier comparison evaluated at these lengths. The [audit](audit.txt) independently checks the projected addresses, physical profiles and test counts.

## Results and limitations

For each of the two orientations we performed twelve exploratory solves with fractional placements. Initial test orders came from earlier trials with 150 on the small parity and trials with 126 outside region 1. At each step we looked for additional violated tests with the available cap triples and orders from decreasing fractional occupancy. After the last solve we rescaled and rounded the dual weights. The [verifier](check.py) takes those integers as input. For each label, it maximizes the combined charge over eligible projected residues, independently of the optimizer's fractional choices.

The entries are the computed normalized margins rounded down at scale $10^{15}$. A positive lower bound would exclude the corresponding case.

| Orientation | Regional tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| `101` | 122 | −530438082496 | −530438082496 |
| `111` | 121 | −590055056968 | −590055056967 |

The final exploratory placements put 126 in region 1, 250 on the large parity and 270 in region 0 in both orientations. These are possible cases to examine in a finer comparison. They are numerical observations only. The replay checks the displayed margins without relying on or reproducing the proposed placements.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
