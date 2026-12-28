# Region 1 for 60 and the small parity for 88

These certificates are the [second group of the comparison at 66 and 88](../even66/README.md#proof-of-exclusion). They exclude `0101003`, `0101303` and `0101503` under the hypotheses there. The prefix `0` places 66 in region 0. The prefix `J` permits region 3 or 5. All 35 geometries have each prefix.

The [integer verification](replay.txt) and the [rational calculation](confirm.txt) give their smallest lower bounds in `0-333T`. From this directory use the [two external inputs](../choice389/README.md#replay) and run

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
~~~
