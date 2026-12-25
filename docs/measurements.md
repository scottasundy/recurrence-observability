# Measurements in the two finite models

[Start here](start-here.md) · [Data dictionary](../data/README.md) · [What each sensor records](sensors.md)

Stable length counts how many readings are needed before older readings stop separating cases. The prior interval is the wait since the previous change. The period is the number of updates for the full state to return. Bits left measures the remaining uncertainty about that state. Each percentage counts unique answers among equally weighted starts.

## When different cycles look identical

![Two durations produce the same visible sequence](../event-cycles.png)

In the example below a single rotor in two different histories reports the repeating word **1, 0, 7, 0**. Even an infinite change-only record cannot distinguish the histories. A counter of elapsed updates can.

| Case | Initial state ID | Durations of 1, 0, 7, 0 in updates | Full period |
|---|---:|---|---:|
| A | 64 | 2, 1, 2, 1 | 6 |
| B | 5231 | 5, 8, 5, 8 | 26 |

[Inspect every update](../data/witness-traces.csv). Both states are members of a 44-entry class for the one-site record. Each initial state represents a pair of consecutive configurations. The complete system consists of three rotors with eight possible angles each. We observe only entries at which site 0 has just changed. All twelve protocols below use the same 229,376 entries and include the current reading.

## Which extra observation helps?

| Added to site 0 at each trigger | Stable length | Exact prior interval | Exact period | Exact full state | Bits left |
|---|---:|---:|---:|---:|---:|
| Nothing | 88 | 95.81% | 88.23% | 1.15% | 1.898 |
| Gap > 1 | 74 | 99.76% | 89.97% | 1.30% | 1.779 |
| Exact gap | 74 | 100.00% | 90.64% | 1.32% | 1.771 |
| Upper halves differ | 28 | 99.50% | 97.73% | 1.31% | 1.151 |
| Number of neighbors in positions 4–7 | 18 | 99.81% | 98.69% | 1.47% | 1.107 |
| Sorted neighbor pair | 10 | 100.00% | 100.00% | 1.56% | 0.995 |
| Site 1 odd | 74 | 97.44% | 93.07% | 85.77% | 0.593 |
| Site 1 = 0 | 72 | 98.72% | 93.62% | 87.22% | 0.494 |
| Site 1 ≥ 4 | 72 | 98.99% | 95.14% | 88.69% | 0.377 |
| Site 2 ≥ 4 | 72 | 98.99% | 95.14% | 88.69% | 0.377 |
| Named site 1 | 70 | 99.88% | 96.74% | 89.86% | 0.286 |
| Both named sites | 4 | 100.00% | 100.00% | 100.00% | 0.000 |

**The most useful measurement depends on the question.** A clock reading answers the interval question directly. A second site resolves far more physical states than exact timing at one site. Site 0 alone can never tell which of its two neighbors is which. The [exchange-symmetry proof](../theory.md) places a 1.5625% ceiling on unique state identification for passive site-0 protocols, including the timing variants. That ceiling leaves room for ambiguities beyond the exchange symmetry.

At stabilization, every protocol determines the next changed value at site 0. For site 0 alone, histories of 87 readings leave eight entries with uncertain successors. At 88 none remain. A [matched pair of 87-symbol strings](../data/memory_witness.csv) certifies the lower bound. The worst-case length of a raw suffix is not a minimum number of memory bits.

The percentages describe uniquely determined targets under uniform weighting of event entries. A guess can be correct even when other possibilities remain. For example, one sensor uniquely identifies 1.15% of entries but an optimal single guess is correct in 43.85% under this prior. These numbers do not describe the fraction of reality accessible to a human.

## A different failure mode in the lattice gas

The original HPP collision rule exchanges isolated horizontal and vertical opposing pairs and is reversible. A comparison rule at one site always sends an opposing pair out vertically. This destroys the information needed to invert the collision. Everything else is held fixed. Full-state entry into the eventual cycle can now be delayed.

| Periodic grid | Starts per rule | Off-cycle starts with the changed rule | Longest pre-cycle interval | Starts with repeated densities strictly before entry |
|---|---:|---:|---:|---:|
| 3 × 3 | 9,153 | 480 | 9 | 66 |
| 4 × 4 | 94,336 | 4,064 | 20 | 415 |
| 5 × 5 | 570,625 | 6,680 | 15 | 544 |

All three reversible controls have zero off-cycle starts. Across the changed systems, 1,025 of 11,224 off-cycle starts repeat an observed density before entering a physical cycle. An apparent return can precede the physical cycle even when there is no ambiguity about what the instrument measured. Pooling here weights initial states equally, not grid sizes. The longest delay is not monotone. This does not reproduce a turbulence scaling law.
