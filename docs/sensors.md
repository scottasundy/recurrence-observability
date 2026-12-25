# Can a single extra bit break the reflection limit?

A rotor changes through eight positions labeled 0 through 7. Each time the first rotor changes, keep its new position. Let B and C denote whether the second and third rotors respectively lie at positions 4 through 7. Compare two extras per trigger.

- **Named** stores B.
- **Symmetric** stores whether B and C differ, also called exclusive OR.

Each experiment gets the same 72 readings including the present trigger. This length was selected after enumeration to reach both stable partitions. The symmetric protocol has already stabilized at 28. The two readouts have equal storage at this fixed length, 288 bits in a raw four-bit format. An implementation could compress records. The symmetric flag requires access to two sensors, so we do not assume equal physical costs.

## Why the comparison is matched

Fix a new center value. There are seven possible previous center values. The two neighbors have 64 previous and 64 current assignments. Exactly 32 current assignments satisfy B and exactly 32 satisfy exclusive OR. Each of the 16 output tokens therefore occurs 7 × 64 × 32 = 14,336 times for each instrument. Both have four bits of one-reading entropy. This does not fix correlations across readings or conditional entropy given a history.

## Results for the same entries

| Target | Named | Symmetric |
|---|---:|---:|
| States uniquely determined at 72 | 203,423 | 3,004 |
| Periods uniquely determined at 72 | 218,224 | 224,160 |
| Remaining state bits at 72 | 0.376563 | 1.150774 |
| Remaining state bits at 8 | 1.583167 | 1.703333 |
| Remaining next-symbol bits at 8 | 0.276693 | 0.125633 |
| Periods uniquely determined at 8 | 86,112 | 144,420 |

A named flag resolves 200,419 more entries by state count. The symmetric flag resolves 5,936 more by period count. These are net differences. They do not assert that either set of solved cases includes the other. The named flag has lower state uncertainty at eight readings even while the symmetric flag has lower next-symbol uncertainty. Neither dominates on every target. See [protocols](../data/protocols.csv), [finite histories](../data/information.csv) and the [matched test](../tests/test_event_records.py).

## Which ambiguities survive?

Any observation unchanged by exchanging neighbors must preserve reflection partners because both the evolution and trigger commute with reflection. The [fixed-point proof](../theory.md) bounds the uniquely resolved share by 1/64. A sensor storing both neighbor positions sorted at each trigger attains this bound in ten readings. It determines every period and previous interval. The [histogram](../data/class_sizes.csv) has 3,584 singletons, 111,640 pairs and 628 groups of four. Since all fixed points are singletons, each group of four is two distinct reflection pairs. Thus even identifying states up to reflection leaves some ambiguity.

The named flag changes under reflection whenever B differs from C. It removes a necessary obstruction without guaranteeing reconstruction. Reading the other named neighbor produces the same aggregate results by relabeling the entire state space. Other asymmetric flags based on oddness or equality to zero also recover over 85% of entries. These exploratory comparisons do not optimize over every possible binary instrument.

The percentage ceiling assumes labeled states. If a physical theory treats mirror copies as the same state, the appropriate target is the orbit under reflection. The sorted record then determines this target on (3,584 + 2 × 111,640) / 229,376 entries. The extra 628 classes show why changing the target matters.

## Rejection tests

A symmetric instrument resolving more than 3,584 labeled states invalidates the calculation under these assumptions. Unequal aggregate results for the two named upper-half flags would also signal a problem. The exact percentages require this law and prior. Changing angle resolution, missing triggers or introducing unequal couplings is a new experiment.
