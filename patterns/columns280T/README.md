# Prices for a common digit with 280 or 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Use [the grouped price argument](../group420/README.md#grouping-the-targets) with two or three compulsory classes of low type 35 on the same row modulo 5. All grouped classes must be active on the entire test. For a group of size $g$ require $g\gamma_7/7\le1$. The calling comparison verifies these hypotheses and selects the physical marks. See [the physical bounds](../events280T/README.md) for the corresponding suppression order and intersection credit.

The [price routine](prices.py) leaves the ordinary group of 70 and 210 unchanged. In the other cases it uses one of the following groups. A region 0 test lies on the half of 28. A region 1 test lies in a single half. If 280 is grouped, the test lies in its quarter. In this application each test has positive binary rank at least two, or at least three if 280 is grouped, and positive ternary rank at least one.

| Region | Actual group | Exchange of names | Group in the evaluator |
| --- | --- | --- | --- |
| 0 | 70, 420 | none | 70, 420 |
| 0 | 70, 280 | 280 and 420 | 70, 420 |
| 0 | 70, 420, 280 | 280 and 210 | 70, 210, 420 |
| 1 | 70, 210, 420 | none | 70, 210, 420 |
| 1 | 70, 210, 280 | 280 and 420 | 70, 210, 420 |

## Calculation

Use the [original evaluator](../group420/bundle.py) after the indicated exchange on the price order. Every label exchanged has identical eligibility and identical low type on all positive-mass compressed cells. Indeed the transformed binary and ternary depths of 70, 210, 280 and 420 are respectively $(1,0)$, $(1,1)$, $(3,0)$ and $(2,1)$. A retained 150 or 210 with assigned binary depth two has its original eligibility throughout these tests. The one absent label, 210 in region 0 or 150 in region 1, is at the end of the price order. Retain its slot through the exchange, restore the original names after evaluation and set the absent price to zero. This last slot cannot change any preceding increment. In the third line of the table the evaluator's 210 stands for the actual 280, and its 280 stands for the missing 210.

The group is suppressed as one event and the constant is charged to 70. All group members occur throughout the test. The argument does not require the other active type 35 targets to have different digits. Use the same binary and ternary discount bands at rank zero of 5, where the exchanged labels do not contribute.

## Verification

The [independent calculation](direct.py) adapts [direct prefix integration](../together/prefix.py) to the original names. It omits the missing label entirely, charges the common digit once and integrates the surviving interval lengths with multiplicities before rounding. For a local arithmetic check the [audit](audit.py) takes shapes, thresholds, discounts and orders from [the third comparison](../left126T/README.md) as sample inputs. This test of the price identity makes no additional assertion about the placements used in that comparison.

The [audit output](audit.txt) records agreement on all 4,653 increments for nine combinations of group and binary depth. Run it with [the same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
