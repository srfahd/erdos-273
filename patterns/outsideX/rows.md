# Twenty exposed rows in region 5

Assume [the same hypotheses](README.md#conditional-theorem). In transformed region 5 fix any 47 free binary columns modulo 256 avoiding the class at 256. There are 48 columns before this choice. A row is a residue modulo 243 among the 54 rows of this region. A row is **exposed** by deleting a set of classes if it contains, on a chosen column, a point no longer covered after their deletion.

**Deleting 108, 162, 486 and 270 exposes at least 20 rows.** Consequently the classes at 108, 162 and 270 occupy pairwise distinct residues modulo 27. Their private points on the chosen columns occupy at least 7, 1 and 7 rows respectively. At least 19 different rows contain a private point of one of the four classes.

If 540 lies in region 5, all these conclusions also hold with 540 in place of 270.

## Exposed rows and reduced height

Use [the placement of 270 and exclusion at 540](README.md). Write $E$ for the rows exposed by all four deletions. The rows exposed by deleting 108, 162 and 486 while retaining 270 form a subset $A$ of $E$. Each of these three classes can meet at most 9, 3 or 1 rows respectively, so $|A|\le13$.

Suppose $|E|\le19$. Delete the rows of $A$ and complete to thirteen deletions by taking as many additional rows from $E$ as possible, then using rows outside $E$ if needed. On the remaining 41 rows of 47 columns, remove 108, 162 and 486, and keep 270 only on the remaining rows of $E$. Every point there is still covered. Indeed on a row outside $E$ the four classes are all dispensable, and on a row of $E$ outside $A$ the deletion of the three pure classes leaves coverage when 270 is retained. The restricted class at 270 now meets at most six rows.

In all thirty-nine comparisons of [the preceding proof](README.md#the-first-exclusion), keep the same thirteen lists, the physical marks and the address restrictions other than that of 270. Constrain 270 to transformed residue 5 modulo 6. All placements refer to the original covering. We use this modified form of the cover only on the selected domain. This is possible because the [row comparison](../columns1100/README.md#simultaneous-rows-and-columns) in `555T` omits the three pure labels from the prices, and they have no required role outside region 5. The demand, high estimates, pure prices and all other tests are unchanged.

Use [compression on the selected domain](../rows103/README.md#prices-on-the-selected-domain) as in [the calculation at 396](../smallX/row396.md#a-shorter-mixed-support). Horizontally the indicator of 270 has at most the full width and vertically it has at most six rows in every column. For every mixed prefix use the initial rectangle of that width and height six. Ternary depths 3 and 4 give heights 9 and 3. Every other compressed indicator at fixed horizontal position is constant from row 4 through row 9. Hence the prefix integral at height 6 is the mean of those at heights 9 and 3. The same holds for the successive differences. Compute both price lists in the same order, round each entry upward, take the mean and round upward again.

The comparisons give positive margins throughout, contradicting $|E|\le19$.

## Consequences

The row counts of 108, 162, 486 and 270 are bounded by 9, 3, 1 and 9 respectively, a total of 22. In particular 108 and 162 are present and active. Every active ninth of region 5 has nine rows. If 108 and 270 agreed modulo 27 their nine rows would coincide. If 162 agreed modulo 27 with either, its three rows would be contained in the corresponding ninth. Either coincidence would lose at least three rows, which is impossible.

Thus the only possible row in more than one of the four supports is the row of 486. Each singly incident exposed row has a private point of its unique incident class. This gives at least 19 distinct rows with private points. For 108, at most $3+1+9=13$ exposed rows meet another class on the list, giving at least seven private rows of 108. The same argument for 270 gives seven, and for 162 gives one.

If 540 is in region 5, apply [the exchange](README.md#the-exchange) between 270 and 540 there. Both have private points, so the trace of 540 on this region uses the unique free binary residue modulo 4. On every chosen column the two traces are interchanged exactly. All other classes are unchanged. Applying the result just proved to the new covering therefore gives the stated conclusions with 540 in place of 270.

## Verification

The [verifier](rows.py) reuses the [same lists](weights.gz). Both [fast](rows-fast.txt) and [signed](rows-signed.txt) arithmetic give the minimum floor 1328898349 in units of $10^{-15}$. The [independent check](rowaudit.py) integrates directly at six rows and checks [70,829 prices in 137 distinct orders on region 5](rowaudit.txt). Of these, 24 exceed the direct ceiling by a single unit, and all others agree with it.

After [the preceding verification](README.md#verification), run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu rows.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "rows-$mode.txt" -
done
python3 -B rowaudit.py "$NOTE25" --signed | diff -u rowaudit.txt -
~~~

A [finite check](rowdirect.py) of the row count after the analytic bound tests [43,890 traces and 3,191,760 possible exposed sets](rowdirect.txt) with multiplicity. Run `python3 -B rowdirect.py | diff -u rowdirect.txt -` without external inputs. The [column argument](columns.md) strengthens the conclusion using the same inequalities.
