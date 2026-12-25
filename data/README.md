# Generated tables

All counts use complete enumerations for the stated sector. Read leading zeros in witness labels and histories as strings. Decimal entropy and frequency columns are floating-point estimates.

| Table | Row unit and fields |
|---|---|
| [protocols](protocols.csv) | One protocol after stabilization. Counts of entries with unique targets, class count, history length, remaining bits and expected best single-guess success. |
| [records](records.csv) | One suffix length for each spatial sensor set. A hidden gap lasts more than one underlying update. Columns ending in known or resolved count event entries. |
| [information](information.csv) | Selected suffixes. Conditional bits for state and next site-0 symbol, plus full-period identifiability count. |
| [class sizes](class_sizes.csv) | Multiplicity by number of entries per final class. Weighted sizes sum to 229,376 per protocol. |
| [identification](identification.csv) | Independent primitive-word totals for the three spatial protocols. The next site-0 symbol follows immediately from the forward word. |
| [memory witness](memory_witness.csv) | Entries with identical 87-reading histories and different successors. |
| [witness](witness.csv) | Two entries with identical infinite changed-symbol histories and different elapsed gaps. |
| [witness traces](witness-traces.csv) | Every update on those cycles. The two triples are octal digit strings. |
| [transient](transient.csv) | Grid and defect flag, all starts, off-cycle starts, maxima and repeated site-count observations strictly before physical cycle entry. |
| [frequencies](frequencies.csv) | Periodic network side length, frequency ratios and their absolute difference times one million. Last column is the exclusive half-width limit for symmetric bounded errors in the two-candidate test. |
| [speeds](speeds.csv) | Second gradient speed, discretization scale, ordered mode and maximum fractional frequency residual. |

Protocol keys: site0 samples the changed rotor, sites01 adds its named neighbor, sites012 samples all three, site0_plus_flag adds the previous-gap indicator and site0_plus_gap adds the previous gap to every site-0 symbol.

The additional protocols retain site 0 and one field at each trigger. The labels left and right mean sites 1 and 2 respectively. sorted_neighbors retains the unordered pair including multiplicity. left_parity tests oddness, left_zero tests equality to zero and left_high and right_high test codes 4 through 7. high_xor tests whether exactly one neighbor is high. high_count stores how many are high. The history length in protocols.csv is the first stable partition length, which can exceed the length needed for a particular target.
