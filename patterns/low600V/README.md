# Locating 600 when 270 lies in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**If 70 and 60 agree modulo 5 and 270 lies in $R_0$, then 600 occurs in $R_0$ or $R_1$.**

## Proof

Assume 600 is absent or outside both regions, giving it a nominal exterior address in case of absence. Use [the seven domains](../batch111/README.md#seven-domains) of $A$ and the quarter $r$ of 88. In transformed addresses impose $2r$ modulo 8 at 88, even parity at [250](../place250V/README.md) and [280](../place280V/README.md), residue 0 modulo 6 at 270, residue 4 modulo 6 at [330](../place330V/README.md) and [378](../place378V/README.md), either 0 or 4 modulo 6 at [240](../place240V/README.md), [336](../place336V/README.md) and [420](../full420/README.md), and neither at 600.

Put 270 in ninth zero of region 0 and [126](../force126T/README.md) in third zero of region 1. Use [the digit split](../place240V/README.md#proof) for 270. In D its digit at 5 is one of the four distinct digits of 10, 30, 40 and 60. In F it is the fifth digit, shared by 100 and 150. Append two digits to either letter.

| Condition | Suffixes |
|---|---|
| $r\ne3$ | `89` |
| $r=3$, `012` | `80`, `83`, `19`, `39`, `99`, `01` |
| $r=3$, `013` | `80`, `83`, `19`, `39`, `99`, `01`, `21` |

The second digit describes 198. Use 3 outside region 1, including absence, 0 in the third of 126, and 1 in a different third of region 1. For 0 and 1 impose residue 4 modulo 6, for 3 exclude this residue. The digit 9 leaves 198 unrestricted. For $r=3$ test `80` and `83` first. In the remaining case use third 1 for 198 by permuting the two other thirds of region 1. We can drop this information in the comparisons ending in 9.

The first digit describes 112. Use 8 for an unrestricted address, 9 for an even original address or absence, prescribing odd parity after transformation, and otherwise its binary eighth $h$ on the odd original parity, prescribing $2h$ modulo 16. The [binary symmetries](../proper270T/README.md#seven-domains) give representatives $h=0,1,2,3$ with 2 equivalent to 0 for `012` and $r=3$. This covers all cases without requiring the presence of 112 or 198.

## Physical comparison

Use [the profile with 70 in the row of 60](../proper270T/README.md#when-the-common-digit-is-the-digit-of-60). Mark 330 throughout region 1. In region 0 omit 70 on the odd eighths whose quarter belongs to $A$, where its trace is covered by 60, and keep it throughout the missing quarter. Use the same mixed prices, including the upper bound charging 70 in full on a test of the entire progression. On its odd half the only partial retention of 70 occurs for `012`, at depth three. Retain all of 210 in region 1, grouping it with 70 as in the cited profile.

In the notation of [the physical lengths](../proper270T/README.md#physical-profiles), count 112 in $7b$ only for $h=0,2$ on the prescribed eighth, still truncating this count at four. Increase $11c$ by one on the prescribed third of region 1 for final digit 0 or 1. No other ternary distinctions in region 1 are required apart from the ninth $k$ of 378. As all the remaining data there are constant inside each third, take separate extrema over $k=0,1,2$, one representative of each third.

Increase the nominal $1000a$ by 200 on the ninth of 270. Apply [the reductions for D and F](../place240V/README.md#overlaps-on-the-ninth-of-270) including [the extension to the missing quarter in F](../place336V/README.md#a-second-deletion-in-the-missing-quarter). In D on quarter 1 of that ninth remove the duplicate row. In F on the same ninth outside quarter 1, delete the lifts of 100 and 150 where present. On missing quarter 3 of `012` one can use the original positions on that ninth, since both lifts are covered by 270. Only 100 contributes a saving there, as the nominal prices already omit 150. Retaining 70 there is an upper bound even though the row of 60 is available.

Let $u$ be the resulting length in thousandths and $s$ the reduction from the nominal length. At cap $d/1000$ restore the nominal mixed prefixes and take the additional credit
```math
\frac{(u+s-d)_+-(u-d)_+}{1000-d}.
```
Compute the ordinary singleton excess on $u$. If $u>800$ we are in region 0, with no obligatory singleton at 7 and with zero or one remaining marks at 7. In the one-mark case the enlarged event covers the whole selected mass as in [the bound at 240](../place240V/README.md#overlaps-on-the-ninth-of-270). With no mark the pure term depends directly on that mass. Thus for $800<u<1000$ multiply the ordinary pure term by $(1000-u)/200$ in either case. For $u=1088$ in F the five rows cover every digit, so set the pure and high terms to zero before sorting.

All 36 comparisons are strict, proving the claim.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 4,042 regional tests, 934 grouped. The minimum normalized floor in units of $10^{-15}$ occurs at `013-3-D21` and equals 42,253,757 in [fast](fast.txt) and 42,253,758 in [signed](signed.txt) arithmetic. The [audit](audit.py) checks coverage, projected addresses, physical profiles for all nine positions of 378, mixed support lengths, averaged prices and grouped prefixes. See the [audit transcript](audit.txt).

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
