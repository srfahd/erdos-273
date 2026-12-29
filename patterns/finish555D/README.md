# Exclusion of 555D for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering cannot combine word `0101100` with geometry `555D`.**

## The last seven comparisons

By [the preceding exclusions](../common555D/README.md), only orientation `111` and case R remain. On the transformed large parity let $q$ denote the binary eighth and $j$ the ternary ninth. Then 28 uses even $q$, 40 uses quarter 1, and 60 and 100 use odd $q$. Put 126 on third 0 of region 1 and 270 on ninth 0 of region 0. Keep 198 in region 1 but discard its contribution to the compulsory length at 11. Thus its third is unrestricted in both the physical and the mixed calculations. The same calculation applies to D and E of the preceding split.

By [necessity of an odd 88](../finish0103/README.md), 88 has a quarter in both large regions. The following cases exhaust 112, including absence.

| Case | 112 | 88 |
|---|---|---|
| S | Absent or small parity | Any quarter |
| H1, H3 | Eighth 1 or 3 respectively | Any quarter |
| Q0, Q1, Q2, Q3 | Eighth 0 | Quarter given by the suffix |

Indeed in the half opposite 28 one can exchange the two eighths inside the quarter of 112. In the half of 28 both quarters are free, so one can also exchange them to put 112 on eighth 0. These permutations respect every coarser binary partition and can be extended to finer ones by keeping the remaining bits. Use them on the large parity only, in both regions together. This keeps 40 fixed. In the Q cases the quarter of 88 is read after normalization. No location of 420 is assumed.

## Widths and prices

Retain the [preceding length at 5 and joint correction](../common555D/README.md#joint-bound), including 270. Write $I$ for the indicator of the prescribed eighth of 112 in H or Q and zero in S. Write $K$ for the indicator of the prescribed quarter of 88 in Q and zero otherwise. Use

```math
7b=[q\text{ even}]+z(1+[3\mid j])+I,\qquad 11c=1+z+K.
```

Here $7b+1+z\le6$. Use the unchanged mixed prices including grouping of the pair 70 and 210 when eligible. At 112 keep the specified parity in S or the specified eighth in the other cases. At 88 keep the large parity, and in Q use its indicated quarter. Both are shared across regions because neither modulus is divisible by 3. In the code the value 4 is used for both D and E since it now only restricts 198 to region 1.

## Verification

The [audit](audit.txt) enumerates 5,184 nominal choices, checks 220,416 projections and reconstructs 11,538 physical entries. The seven [exact comparisons](check.py) use 859 regional tests, 159 with grouped prices. The minimum normalized floors in units of $10^{-15}$ are **839210005** in the [fast](fast.txt) run and **839210006** in the [signed](signed.txt) run, both for Q0. All cases contradict the nonpositive comparison required for a cover. This completes the proof for this word and geometry.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
