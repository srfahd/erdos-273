# The location of 210 in 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42 respectively. **The class at 210 must be in the progression of 42 and have a private point there.** This applies to every geometry for this word.

## Proof

By [the odd residue and private point at 210](../odd210L/README.md) it suffices to exclude a location in region 0. Suppose this location holds. The [placements](../chain462L/README.md) put 270 in one of the two large regions. The [digit separation](../quarterGL/README.md) applies to 70 and 210. Use all eight relative binary orientations of 40, 60 and 100 with respect to 28.

1. The [joint ninths argument and its two companion comparisons](../last270/README.md#elimination-of-the-branch) exclude `555T`.
2. The [other binary comparisons](../other210L/README.md) and [seven joint comparisons](../other270/README.md) leave only `333T`, `333D`, `555D` and `335T`. All four have 270 in region 0 and orientation `111`.
3. In these four cases both large regions are intact. Apply [the comparison on ninths](../ninth555T/README.md) with the actual small-region prices and lists of pure moduli. In `333D` and `555D` place 256 on the large parity. In the other two, 256 has already been removed. The proofs of the mandatory lengths, common digit correction and intersection saving are unchanged. In particular 270 and 378 remain in different regions, so each ninth can be normalized within its own region.

Use the same six prefixes for 88 and 112 and the same meaning of the suffix for 198 and 396. In `333D`, `555D` and `335T` use `323` for every prefix. This omits the corresponding physical discounts and allows every half of 396 and all thirds of both classes. In `333T` use `323` except for prefixes `00` and `20`. For these two prefixes use the twelve suffixes in [the position enumeration](../ninth555T/README.md#positions). The [manifest](check.py) specifies which multipliers are shared. It recalculates the widths, bounds and savings for every suffix even when sharing a file.

These last four cases give 46 comparisons with 28 files and 3,930 regional test occurrences. The minimum normalized floor is **62578827** in units of $10^{-15}$ in both the [fast](fast.txt) and [signed](signed.txt) runs. In the fast calculation for `333T-00101` the floor before the intersection saving is $-76343777428$ and the credit is $76406356255$. In `333T-20102` the corresponding numbers are $-9930378303$ and $19738589285$. In particular the individual terms alone would not have sufficed for these multipliers. Each final floor is positive, which contradicts a cover.

The [index audit](audit.txt) covers all $35\cdot2\cdot8=560$ triples of geometry, location of 270 and orientation exactly once across six directories. Its 335 files count the six terminal directories only, excluding prerequisite results. The [raw assignment audit](../other210L/audit.txt) checks the reduction of 2,048 geometry tuples before normalization. The final four cases have 23,328 nominal relative addresses at 88, 112, 198, 396 and 378.

## Consequences for multiples of 210

Let $m$ be an admissible proper multiple of 210. **If all private points of 210 occupy a single residue modulo $m$, the modulus must occur and its class lies in the progression of 42.** If the two classes are disjoint then the class at the larger modulus also has a private point.

Indeed if $m$ were absent, put it on the indicated residue. This would make 210 redundant without changing the word, a contradiction. A redundant class at the larger modulus disjoint from 210 can first be deleted without changing the private points of 210.

If the class at $m$ lies outside the progression of 42, move 210 to the projection of that class modulo 210 and move $m$ to the old private points of 210. Every old point of $m$ stays covered. The old nonprivate points of 210 had other coverage by unchanged classes since the old $m$ was disjoint. This gives a cover with 210 in the wrong progression. Both replacements preserve the word.

One cannot simply delete a redundant class contained in 210 in the disjointness argument. Its deletion might create additional private points of 210. An independent restriction confining the private points even after deletion suffices.

**In particular, if 210 agrees with 28 modulo 7 or with 60 modulo 5, then 420 is necessary, lies in the progression of 42 and has a private point.** The agreeing label covers all of one binary half of 210 since 60 is in the same progression. The other half is a single residue modulo 420. The restriction persists after deleting a redundant 420, so the absence argument applies. Conversely, if 420 is absent or outside this progression, private points of 210 occupy both odd residues modulo 4.

The [relocation argument at 30 and 42](exchange.md) also forces private points of 30 in both halves and in at least two residues modulo 7.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). From `patterns` run the six terminal checks with assertions enabled.

~~~sh
set -eo pipefail
for folder in ninth555T end270L last270 other270 other210L finish210L
do
    (
        cd "$folder"
        python3 -B audit.py | diff -u audit.txt -
        set --
        case "$folder" in
            other210L|finish210L) set -- 3 ;;
        esac
        for mode in fast signed
        do
            python3 -Bu check.py "$NOTE25" "$UPDATE" "$@" "--$mode" | diff -u "$mode.txt" -
        done
    )
done
~~~
