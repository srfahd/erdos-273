# Locating 250 and 270 when 70 and 210 agree with 60

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the agreement theorem](../agree101W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose that 70 and 210 use the digit of 60 modulo 5.

**The class at 250 has odd residue and the class at 270 lies in $R_0$. Each of 250, 270 and 420 occurs and has a private point.** There is no assumption on the digit of 40 or on the sets of witnessing quarters.

## Proof

Use [the transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on $R_z$. The two halves $H,K$ have even and odd $t$ respectively. The classes of 28 and 60 are on $H$, those of 40 and 100 on $K$. Normalize 40 to quarter 1 of $t$. The quarter $q$ of 88 can be 0, 1 or 3 by permuting quarters 0 and 2, transporting all descendants. By [the placement of 126](../force126T/README.md), take 126 on third 0 of $R_1$.

Precede each of the following letters by $q$. An absent class may use a nominal small address.

| Letter | Assumption for the comparison |
|---|---|
| V | 250 is absent or has even residue. Leave 270 free. |
| X | 270 is absent, has even residue or lies in the progression already covered by 6. |
| B | 270 lies in $R_1$ on the third of 126. |
| C | 270 lies in $R_1$ on a different third. |

In X discard an inactive class if necessary. In B and C normalize 270 to ninth 0 and 1 respectively by permuting thirds and siblings in $R_1$. Retain only the region in its mixed prices. In X, B and C leave 250 free. Each comparison is independent of the other three.

### Shortening 70

In $R_0\cap H$ the class of 60 covers the entire contribution of 70, since their digits at 5 agree. Remove 70 there. Retain the whole class of 70 in $R_1$ and group it with 210. Their digits at 7 are distinct by the agreement theorem. They have a common binary and ternary support within $R_1$.

Let $Y$ indicate ninth 0 of $R_1$ in B, ninth 1 of $R_1$ in C and the empty set otherwise. Before the marks of 70 and 210 take the individual lengths $a,b/7,c/11$ at 5, 7 and 11 given by

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
&\qquad+200[z=0][t\text{ even}]+200Y,\\[2pt]
b&=[t\text{ even}]+z(1+[3\mid j]),\\[2pt]
c&=1+z+[t\bmod4=q].
\end{aligned}
```

Use [the group bounds](../grouped40V/README.md#physical-comparison) where a mark remains. The group has size one in $R_0\cap K$ and size two in $R_1$. In $R_0\cap H$ use the separate factors for the three axes. There are no additional marks or credits. Use the [weighted test in region 3](../fifth180V/weighted3.md) alongside the ordinary test there.

Use [the grouped price](../group420/README.md#grouping-the-targets) on every test of $R_1$. In $R_0$ put 70 last with zero price for tests contained in $H$. For those contained in $K$ take ordinary prices. A whole-region test would give binary exponent two at 70. All saved $R_0$ tests lie in one half.

Each margin is positive. Thus V is impossible, as are X, B and C. This proves both locations. A redundant label at either 250 or 270 could be deleted without changing the hypotheses, yielding one of the excluded absence cases.

### A consequence for 420

The [private point of 70 in the progression of 30](../both70/README.md) lies in $K$ by the shortening above. All such private points lie in a single residue modulo $420=\operatorname{lcm}(70,6,4)$. If 420 were absent or removable, first dispense with it. In this cover the same shortening still applies. Insert 420, admissible since 421 is prime, on that residue. The resulting cover preserves the hypotheses for the private point theorem yet has no private point of 70 in $R_0$. Thus 420 is necessary. Its parity remains unrestricted here.

## Verification

The [verifier](check.py) uses [nine integer lists](weights.gz) for twelve comparisons, with 1,664 regional tests per mode. The least margin occurs at `0C`, with floors 5877333969 and 5877333970 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic respectively. The [audit](audit.txt) checks 132 nominal placements, 377,664 projections and 34,164 cells with multiplicity. There are 173 tests omitting 70 in region 0, 124 retaining it there and 502 grouped tests in region 1. The [independent price calculation](review.py) checks the [mixed prices](review.txt) on both regions.

Use [the external inputs and ordinary evaluators](../batchDistinctV/README.md#verification) and build [the paired evaluator](../pairedFast/README.md#reproduction) for both modes. Run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
