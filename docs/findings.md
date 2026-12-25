# Evidence map

The common question is what an observer can infer from a specified record. The models below have different equations. Results from one cannot be substituted into another without a derivation. Each linked experiment directory includes its own source and measurements.

## Exact finite calculations

| Question | Observation | What limits the conclusion |
|---|---|---|
| Can event order replace a clock? | [Four-particle lattice gas](../experiments/hpp/README.md) has 9,153 states. With an arbitrary start, 54 states remain ambiguous with every density sample retained and 360 with consecutive duplicates discarded. Adding the initial change flag restores the original partition. | The detector compares two maps. The flag preserves information about timing. Event order alone loses dwell time. |
| When did change begin? | [Onset experiment](../experiments/hpp/Findings.md) finds 4,104 initial states whose current density map cannot fix the previous boundary crossing. Four successive event maps suffice for next-map prediction on the 8,982 event entries. | A trigger detects the first sampled difference. Physical onset can precede detection. Without a prior reading even the first flag is undefined. |
| Can looking change the system? | [Paired intervention](../experiments/hpp/results.txt) rotates an opposing pair at site 0 in 256 starts. All 256 density maps differ from the untreated copies one step later. The pulse site alone never detects 120 of those disturbances. | Passive readout has zero back-action by construction. The pulse deliberately changes dynamics. No universal power of observation follows. |
| Can the same record hide different physical periods? | [Witness](../data/witness-traces.csv) gives one visible word for periods 6 and 26. [Prediction certificate](../data/memory_witness.csv) shows why 87 readings can fail. At 88 every one-site next event is determined. | This requires the known noiseless model and complete trigger detection. No externally supplied starting phase is needed. |
| Which measurement is best? | [Twelve protocols](sensors.md) compare interval, position and direction information. A symmetric sensor can recover every period while resolving only 1.5625% of labeled states. | The target matters. Knowing an orbit length does not specify the current point. |
| Can a return precede a cycle? | [Noninvertible collision](../data/transient.csv) produces 1,025 early density repeats in 11,224 transient starts. The paired reversible controls have zero off-cycle starts. | The three maximum delays are 9, 20 and 15. No growth law follows. |

## Numerical experiments on clocks and waves

| Study | Measured or calculated result | What was built in |
|---|---|---|
| [Signal geometry](../experiments/hpp/followup-results.txt) | At 0.8 of the signal speed the transverse clock ticks at 60% of rest. A fixed longitudinal separation yields 36%. | Prescribed signal speed, geometry and motion. The lattice gas did not produce these clocks. |
| [Accelerated bound profile](../experiments/binding/README.md) | At push 1.1 the absolute error in the clock ratio falls from about 0.00269 to 0.00031 with refinement. | A wave equation with relativistic continuum symmetry after forcing. Width and frequency come from one extended field. |
| [Rotor clocks](../experiments/motion/README.md) | At L = 32 and push 1.1, width and clock ratios are 0.59912 and 0.59696 against 0.60144. Three structures on a shared grid give fitted periods 231.20, 135.24 and 231.20. | The smooth force law supports waves. Matching opposite directions tests reflection. The grid still supplies a preferred update schedule. |
| [Internal signal comparisons](../experiments/signals/README.md) | Enlarging the domain eightfold leaves all 180 sampled widths and centers unchanged in the size test. At speed +0.36180 the vibration ratio is 0.79298 and the sixth-harmonic echo ratio is 0.67799. | Virtual moving receivers and a calibrated ruler are assumed. Total box size differs from the local resolution of an object. |
| [Fixed-speed scaling](../experiments/scale/README.md) | At L = 1,024, mixed-direction asymmetry is about 0.00248% for signals scaled with the object and 5.43% at fixed band. | An unrounded traveling profile and group delay approximation. Higher accessible frequencies can expose discrepancies. |
| [Three-dimensional symmetry](../experiments/lattice/README.md) | At L = 1,024 the combined correction has worst sampled boost residual 1.75 × 10⁻⁹. The biased rule retains about 0.267. Separate driven walls have small nonzero clock errors. | Linear corrections do not automatically apply to nonlinear walls. The latter use the six-neighbor rule. Narrow slabs cannot represent general three-dimensional matter. |
| [Network discrimination](../methods.md) | The two dispersion laws coincide on coordinate planes. At N = 36 the nonplanar ratio difference is 22.746 parts per million. Symmetric hard errors below 11.373 ppm per prediction keep the intervals disjoint. | A design for a blind test of specified simulated networks. An actual laboratory must calibrate hardware and allow rejection of both models. |
| [Two wave speeds](../data/speeds.csv) | At L = 1,024 the largest sampled residual is below 3 × 10⁻⁶ with matched speeds. Changing the second from 0.4 to 0.404 leaves a branch near 1.57%. | A common speed matters for this family. Recurrence alone imposes no universal speed. |

**Why 0.51% is not a target.** The [fixed wave number check](../src/waves.py) gives 0.513043% for one corrected axial mode at one radian per site. That keeps the wavelength near 6.28 sites even as L grows. A long-wavelength test and a test at fixed grid frequency probe different scales.

## What this leaves open

Event counting gives a relational clock under a specified trigger. None of these calculations removes succession from the dynamics or models subjective experience. Exact recurrence of a complete deterministic state forces an identical future. Slightly different returns require a weaker recurrence criterion, omitted variables or another law. A finite observation record by itself cannot decide whether physical existence is eternal.

The [literature review](recurrence-evidence.md) covers the original dynamics, continuous and quantum examples and limits on cosmological inference. The [replication plan](replication-plan.md) separates external validation, noise tests and physical hypotheses.
