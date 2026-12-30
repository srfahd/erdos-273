# Parity tests with both quarters opposite the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T` and orientation `101` or `111`. Suppose 150 is in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Let the sets of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) be $A=\lbrace 1,3\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**The classes at 112, 240, 280, 336, 420 and 462 occur and are odd. In `101` this holds also for 600.** In the corresponding orientation, each of these odd classes with modulus divisible by 3 belongs to one of $R_0,R_1$.

## Proof

Use [126 with 42](../force126T/README.md) and [the agreement of 70 and 210 modulo 5](../allLeft/README.md), since $A$ is smaller than four. Apply the [full second support comparison](../fourTwo/README.md#retaining-the-common-digit-in-the-full-region). In region 0 use local choices to omit 150 on quarters 0 and 2, retaining it throughout the opposite half at binary depth two. Leave region 1 unchanged. Mark 70 at 7, also marking 210 on region 1 and grouping the pair there when $2\gamma_7/7\le1$. Use ordinary prices otherwise. No mark at 11 is used.

Test absence or even parity in the original coordinates, with a nominal even address for an absent class. In transformed coordinates impose odd parity at the tested label. A class contained in the progression of 6 can first be deleted without changing either witness set. In each orientation test the following moduli individually.

| Orientation | First comparisons | After fixing the quarter of 88 |
|---|---|---|
| `101` | 240, 280, 336, 420, 462 | 112, 600 |
| `111` | 112, 240, 280, 336, 420 | 462 |

In the last column retain the five parities established by the first comparisons for that orientation. Put 88 on quarter $r=0,1,3$, using transformed residue $2r$ modulo 8. This suffices by interchanging 0 and 2 throughout, preserving both witness sets, the quarter of 40 and all compulsory halves. In the first comparisons use $r=4$ to omit this physical column and retain only the parity of 88 in the prices. Each tag gives the orientation, tested modulus and $r$ in order.

Let $h$ be the middle bit of the orientation, $z=0,1$ the region, $q$ the binary eighth and $j$ the ternary ninth, with 126 on third zero in region 1. The compulsory lengths before marking are

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\text{ odd}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

The last two terms at 5 are 60 and the shortened 150. Use [the physical comparison](../halves02/README.md#one-pair-and-additional-marks) with $n=1+z$ and [binary and ternary compression](../octQ0/README.md#tests-at-depth-four). All nineteen margins are positive.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 2,362 tests, including 780 grouped tests. No mixed credit is needed. The smallest floors in units of $10^{-15}$ occur at `111-336-4` and are 3554766707 in [fast](fast.txt) and 3554766708 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 597,968 projected residues, 146 physical profiles and 826 rank profiles.

Use the [inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
