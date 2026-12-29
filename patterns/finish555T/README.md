# Exclusion of 555T for the word 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Consider a finite covering of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Assume [the numerical and high-stage estimates of Sergio Pérez](../high389/README.md) and [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem).

**The word `0101100` cannot occur in geometry `555T`.**

The [word](../trim88/README.md#sixteen-exclusions) records 30, 42, 22, 60, 66, 70 and 88, in that order. Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. In this word 60 and 66 lie in $R_1$ and the residues at 22, 70 and 88 are odd. In the [transformed regions](../routes389/README.md#proof) this [geometry](../loss0100/README.md#geometry) assigns 108, 162 and 486 to small region 5, 96 and 192 to small region 3, and 256 to the small parity. These assignments include the usual nominal destinations for absent classes.

This excludes one of the 35 geometries for this word. It leaves the other word `0100100` untouched and does not settle the twelve pairs or Erdős problem 273.

## Proof

Assume a cover with the stated word and geometry. Here are the implications used in the final step.

1. The classes at [150](../loc150allL/README.md) and [210](../finish210L/README.md) lie in $R_0$ and $R_1$, respectively. The [orientation](../side555T/README.md) of 40, 60 and 100 is `111`. The classes at [126](../need126L/README.md) and [250](../finishA555T/README.md) occur in $R_1$ and on the large parity, respectively.
2. [The three classes at 70, 210 and 420 share one digit modulo 5](../endY0420/README.md). This step includes the exclusions of NX, N0, YX and Y0 when 420 is assumed to use a different digit. The placements deduced inside those contradictions are not assumed here.
3. [112 is on the half of 28](../opp420/README.md), [270 belongs to the progression of 30](../target270T/README.md) and [198, 330 and 396 have private points in the progression of 42](../at330T/README.md).
4. [The digits at 10, 30, 40, 70 and 100 modulo 5 are all distinct](../gtzero/README.md). Denote the last four by $A,B,G,X$ respectively. The digit of 60 is $A$.
5. [Excluding the progression of 42 for 420](../finishNG/README.md) places 420 in $R_0$ on the half of 28. In particular its transformed residue is 0 modulo 12. The exclusion of the quarter of 40 for 88 in the preceding case was conditional on 420 lying in $R_1$. Here we must allow all four quarters.

Since $10\mid330$ and the class at 330 has odd residue and a private point, the digit of 330 at 5 cannot be that of 10. The four remaining possibilities are exhaustive.

### Seven comparisons

Put 28 on even eighths $q$, 112 on eighth 0 and 40 on quarter 1. In region 0 put 270 on ninth 0. In region 1 put 126 on the first third. Use the [lengths of the preceding case](../finishNG/README.md#physical-lengths-and-widths). For the three files `G`, `A` and `B` use no physical length from 88. When 330 has digit $X$, specify the quarter $e=0,1,2,3$ of the [necessary odd class at 88](../finish0103/README.md) and use file `Xe`. With $z=0,1$ a large region and $j$ the ninth, this gives

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]),\\[1pt]
11c&=1+z+[X][q\bmod4=e].
\end{aligned}
```

The count of targets at 7 on the common digit $G$ is now $n=1+z+[z=0][q\text{ even}]$. The total $7b+n$ is at most six. Use the [joint width](../group420/README.md#coordinates-and-widths) with this $n$, with the [reduction off the digit G](../caseB555T/README.md#joint-width-at-5-and-7) of one child modulo 25 on quarter 3. No separate mixed credit is taken.

Use [the grouped comparison](../group420/README.md#grouping-the-targets) for 70 and 420 in tests confined to the even half of region 0 whenever $2\gamma_7/7\le1$. In region 1 the available pair is 70 and 210. Apply the following rules.

* In `G`, include 330 with 70 and 210 if $2\gamma_7/7+\gamma_{11}/11\le1$. These three restrictions are active on the same digit throughout region 1. Use [the simultaneous bound at 7 and 11](../finishNG/README.md#simultaneous-conditions-at-7-and-11).
* In `A`, 60 covers the part of 330 on odd eighths. In `B`, 40 covers its part on quarter 1. Use [the omission of the charge at 330](../finishNG/README.md#omissions-and-shorter-intervals) on tests wholly contained in the indicated support in region 1.
* In the `X` files, on eligible tests in the odd half of region 1, use [the shortened interval from 100](../finishNG/README.md#omissions-and-shorter-intervals) without grouping. The mandatory prefix reaches the cap at 5. The price is bounded by the mixture with weights $3/4,1/4$ of the ordinary price and the price with the exponent of 5 at 330 raised to two.

Unless the triple or the shortening applies, group 70 and 210 in region 1 when $2\gamma_7/7\le1$. Retain ordinary prices wherever grouping and shortening are both inapplicable. All unlisted, pure, high and small-region terms remain as in the preceding proof.

### Verification

The [verifier](check.py) uses 908 regional tests. There are 213 grouped tests, 17 of which include 330, as well as 14 omissions and 36 shortened tests. The [audit](audit.txt) checks 7,680 nominal choices of digits and coordinates. It reconstructs the physical widths and independently checks the prices on tests that group 330 or shorten its interval.

| Digit of 330 | Quarter of 88 | Tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---|---:|---:|---:|
| G | any | 117 | 67230194331 | 67230194331 |
| A | any | 140 | 156280266750 | 156280266750 |
| B | any | 141 | 34929825714 | 34929825714 |
| X | 0 | 129 | 13985675082 | 13985675082 |
| X | 1 | 118 | 95051757028 | 95051757029 |
| X | 2 | 129 | 20102565485 | 20102565486 |
| X | 3 | 134 | 49419536535 | 49419536536 |

Every normalized floor in units of $10^{-15}$ is positive. Since a cover requires a nonpositive comparison, no digit of 330 is possible. This is the desired contradiction.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory, with assertions enabled, run

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~

These commands reproduce the last seven comparisons. The linked intermediate steps have their own verifiers and transcripts.
