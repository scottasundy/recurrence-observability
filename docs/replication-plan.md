# What remains to be established

## Before a public scientific release

1. Confirm authorship, AI disclosure, licenses, the proposed tag and the public release date. Preserve the original component acknowledgments. Update citation and archival metadata together at release. Cite an archived version only after it exists.
2. Obtain a clean external replication. Give a reviewer the rule and recording protocol below first. Collect their raw outputs and implementation version before comparing the reference tables. The current independent algorithms are in-house checks.
3. Record any disagreement as an issue with the model, revision, interpreter, seed if applicable, outputs and a minimal counterexample. An incorrect certificate or a mismatch in exact counts is a release blocker for that numerical claim.

## Blind replication brief

Use a periodic three-site ring. Each site is an integer in 0…7. For each old and current triple let S(j) = sin(πj/4). Add the nearest integer to

    1.44/π × [ S(left−center) + S(right−center) − (S(center)+S(2 center))/16 ]

to twice the center minus its previous value, modulo eight. All sites update together. Mark a state only when the first angle changed from the previous slice. At that event, record one of the following twelve outputs.

- First angle alone.
- First and second angle.
- All three angles.
- First angle with an indicator that the immediately preceding event interval exceeded one update.
- First angle with the exact preceding event interval.
- First angle and the two other angles sorted at each trigger.
- First angle and one bit from site 1, separately testing parity, upper half (4 to 7) and equality to zero.
- First angle and the exclusive OR of the two other upper-half bits.
- First angle and the upper-half bit from site 2.
- First angle and the sum of both upper-half bits.

Use all marked states once each. Report the count of complete orbits, the number of marked states, stable history classes, singleton count, number of entries determining the full period, and residual conditional state entropy for each protocol. For the first angle alone, record the smallest suffix length sufficient for exact prediction of the next changed first angle. Supply a pair of states proving any claimed lower bound. Retain a digest of the results before opening the reference tables.

## Next empirical questions

| Question | Required design | Failure criterion |
|---|---|---|
| Does the reflection limit explain most uncertainty elsewhere? | Repeat on other ring sizes and angular resolutions with explicitly symmetric and deliberately asymmetric links. | The numerical 1/64 bound is specific to this ring. A symmetric run exceeding its own fixed-point bound would contradict the implementation. |
| How robust is the result to missed events? | Prespecify drop rates, starts, noise model, fixed data budget and a holdout set of whole orbits. Compare prediction error with posterior calibration. | An exact certificate for noiseless data does not transfer if the noisy protocol can produce conflicting continuations. |
| Do physical transients grow with volume? | Keep density and perturbation protocol fixed. Measure distributions of first cycle entry across sizes and preserve right-censored runs. | The three current maxima alone cannot support a scaling claim. |
| Could a physical measurement separate models? | Freeze competing predictions, calibrate a blind network experiment on independent modes, reserve nonplanar modes for testing. | Reject both if neither predicted interval contains the measurement after calibrated uncertainty. |

A claim about vacuum physics requires an independent map from the microscopic rules to material clocks, rods, electromagnetic modes and laboratory observables. The exact finite observer results do not depend on that physical hypothesis.
