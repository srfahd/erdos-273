# The half of 112 in 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry).

**The class at 112 is necessary, agrees with 28 modulo 4 and differs from 28 modulo 7.**

## Proof

Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42, respectively. Use the [common digit of 70, 210 and 420 modulo 5](../endY0420/README.md), denoted by $G$. The class at 420 has [odd residue](../odd420T/README.md) and a [private point](../twins555T/README.md), so it must be in $R_0$ or $R_1$ since 6 covers the other odd progression. If it lies in $R_0$, it [agrees with 28 modulo 4](../even420R0/README.md).

Use [orientation 111](../side555T/README.md) with 28 on even eighths $q$. The first two digits of a filename specify the transformed region $s$ and half $h$ of 420, so the possible pairs are 00, 10 and 11. The corresponding transformed residues modulo 12 are 0, 4 and 10. For each pair we exclude two alternatives for 112.

* S allows any address of 112 on the small parity or absence.
* H allows any address of 112 on the large parity with odd $q$.

No assumption is made on the locations of 198 or 270. Start with [comparison F](../caseB555T/README.md#joint-width-at-5-and-7), using [250 odd](../finishA555T/README.md) and [126 in the progression of 42](../need126L/README.md). In large region $z$ with ninth $j$, retain the same compulsory lengths at 5, 7 and 11,

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

On $G$ use the additional count at 7

$$
n=1+z+[z=s][q\bmod 2=h].
$$

Indeed 70 supplies one individual target, 210 a further one in region 1, and 420 another in its region and half. The sum $7b+n$ is at most six. For the joint correction in the high and pure terms use this count and the common outside bound $d_*v_5$ of comparison F, without the extra reduction from 100. Keep ordinary mixed prices throughout, with no separate credit. The location of 112 is used only in the address comparison.

### Verification

The [verifier](check.py) uses 820 regional tests. The [audit](audit.txt) checks 188,832 residues across the six files and reconstructs the joint widths in 14,112 physical cells by allocating the available mass at 5 to digits outside $G$ first. The normalized floors in units of $10^{-15}$ are

| File | Regional tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| 00S | 96 | 5443617066 | 5443617067 |
| 00H | 189 | 10985051203 | 10985051204 |
| 10S | 91 | 78631692290 | 78631692291 |
| 10H | 176 | 27596775388 | 27596775389 |
| 11S | 94 | 5635881287 | 5635881288 |
| 11H | 174 | 2096773134 | 2096773135 |

All floors are positive, contradicting the nonpositive comparison required for a cover in these cases. Hence 112 must occur on the half of 28. Removing a redundant 112 would give the excluded case of absence. Since 28 divides 112, agreement modulo 7 would make 112 redundant.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
