# Recurrence, memory and reconstruction

**Research synthesis · 25 December 2026**  
[Exact event study](../README.md) · [Proofs](../theory.md) · [Evidence map](findings.md) · [Validation](../RELEASE.md)

## A result a reader can check by hand

Record only changes at site 0, without timestamps. One orbit spends 2, 1, 2 and 1 updates at the successive values 1, 0, 7 and 0. Another spends 5, 8, 5 and 8 updates there. The two raw cycles last 6 and 26 updates. Removing consecutive duplicates gives exactly the same infinite periodic record. The raw sample trace and the inverse update are in the [certificate](../data/witness-traces.csv) and [methods](../methods.md).

The first duration need not be guessed from the display. The sample at step zero is an event by construction. The previous gap is the duration of the last zero before the trace wraps. It is one update in the first case, eight in the second. A clock could split this pair. A record of every waiting time still cannot separate reflection partners in the three-site ring. These are different obstructions.

## Reading the results alongside Crutchfield

### Spatial context and observation memory

[J. P. Crutchfield, *Unreconstructible at any radius*, Physics Letters A 171, 52–60 (1992)](https://csc.ucdavis.edu/~cmg/papers/Crutchfield.PhysicsLettersA1992.pdf) considers what happens when a spatial process is reconstructed from patterns produced through a measurement process with memory. A memoryless cellular-automaton description can be inadequate. In the discussion of Fig. 7, the extrapolation from a finite measured plateau to unbounded radius is explicitly conditional. Treating that extrapolation as a proof would misstate the paper.

Our trigger also has memory. It compares the present reading with the preceding value, then discards unchanged updates. The new experiment varies **history length and measurement content**, not an unbounded spatial radius. Because the state graph is finite, equality of successive refinement partitions provides a stopping proof. One-site prediction becomes exact, while state reconstruction remains incomplete. This is a related finite contrast, not a replication or an infinite-radius theorem.

### Physical transients versus inference time

[J. P. Crutchfield and K. Kaneko, *Are Attractors Relevant to Turbulence?*, Physical Review Letters 60, 2715–2718 (1988)](https://doi.org/10.1103/PhysRevLett.60.2715) study spatially extended systems whose approach to asymptotic behavior can take exceptionally long. Their point matters whenever an observer sees a short record and tries to infer the eventual attractor.

Three times in this repository need separate names.

| Quantity | What advances it | Evidence |
|---|---|---|
| Physical transient | Iteration until the first full-state cycle entry | Zero for finite permutations. The one-site defect admits pre-cycle histories as long as 20 updates among the grids tested. |
| Observation history | Number of triggered readings needed to remove remaining prediction ambiguity | The last one-site ambiguity in the next visible symbol disappears at 88 readings. |
| Physical recurrence period | Smallest positive full-state return on a periodic orbit | The 6/26 pair has one common observed event word of length four. |

A physical transient is possible in the altered lattice gas because **two incoming orientations produce one outgoing orientation**. With four particles, changing side length also changes density. Three sizes and a nonmonotone maximum cannot establish growth with volume. An independent test of long-transient scaling would require fixed density, more sizes, an explicit horizon and reporting of right-censored trajectories.

### Predictive states and synchronization

[Shalizi and Crutchfield (2001)](https://arxiv.org/abs/cond-mat/9907176) group pasts by their conditional distributions over futures. In the finite permutation experiment, complete observed histories select a deterministic continuation. Infinite periodic pasts therefore distinguish exactly the primitive observation words with phase. The state counts refer to the specified record, not to the minimum number of bits for a real instrument.

[Travers and Crutchfield](https://arxiv.org/abs/1008.4182) analyze exact synchronization for finite-state sources. The source here is a mixture of closed cycles under a uniform event-entry prior. It need not be ergodic. We compute a finite worst-case suffix length for prediction and do not import asymptotic rates or claim synchronization to the microscopic state.

[Crutchfield and Feldman](https://arxiv.org/abs/cond-mat/0102181) motivate examining how uncertainty changes as observations accumulate. Our [information table](../data/information.csv) separates uncertainty about the next event from uncertainty about the entire physical state. After eight readings at site 0 these are 0.767 and 5.903 bits. At 88 readings they are zero and 1.898 bits. The second number is conditional state entropy. It is neither an entropy production rate nor an estimate of thermodynamic entropy.

## What the rest of the repository establishes

| Claim | Basis and scope | What remains open |
|---|---|---|
| Repetition in finite deterministic dynamics | Pigeonhole principle gives eventual periodicity. Injectivity on a finite space eliminates off-cycle states. | Real-valued fields need not have finite state sets. |
| Exact density ambiguity in HPP | The [existing sector](https://github.com/scottasundy/recurrence-framework/blob/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3/studies/dynamics/data/hpp/README.md) has 9,153 states and 27 permanently paired classes. Nine pairs of period-three cycles merge without shortening those cycles. | Other sensors, sectors or boundary conditions can change the quotient. |
| Period navigation | The original [size and period results](https://github.com/scottasundy/recurrence-framework/blob/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3/docs/results.md) include 94,336 states and 19,448 cycles for the declared 4 × 4 sector. The 5 × 5 reference orbit has period 9,705. | The reference orbit is not every 5 × 5 orbit. The event study uses a separate four-particle sector. |
| Arbitrarily close without exact return | For a unit torus flow with velocities 1 and √2, exact positive return would require a nonzero integer q with q√2 integral. Irrationality forbids this. Rational approximants give [near returns](https://github.com/scottasundy/recurrence-framework/blob/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3/studies/dynamics/data/continuous/torus-returns.csv). | A pass within tolerance need not force indefinite future agreement in other dynamics. |
| Classical recurrence | [Poincaré recurrence](https://encyclopediaofmath.org/wiki/Poincar%C3%A9_return_theorem) applies to a finite invariant measure. Almost every point of a positive-measure set returns to that set. | It does not guarantee exact return of each point or supply a cosmic period. |
| Quantum recurrence | In a closed finite occupied spectrum, all occupied relative phases must realign for exact return up to global phase. Simultaneous approximation allows near returns. See [Wallace](https://philsci-archive.pitt.edu/9838/1/recurrence.pdf). | Neither finite-dimensional Hilbert space nor finite observational precision means finitely many pure states. |
| Measurement design | The [wave identity](../methods.md) excludes distinguishing the selected two networks by coordinate-plane frequencies alone. Nonplanar modes separate them. | These networks are engineered examples. Vacuum optical signals require a separate theory. |
| Approximate Lorentz signatures | [Three-dimensional controls](../experiments/lattice/methods.md) separate directional symmetry, frame consistency and the scale dependence of discrepancies. | The corrected weak-wave and nonlinear wall calculations have different scope. No derivation of relativity from recurrence follows. |
| Cosmic inference | The reference coordinate is a model-dependent description. The [probability bound](https://github.com/scottasundy/recurrence-framework/blob/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3/studies/cosmology/outputs/probability-bound.csv) spans the logical interval [0,1] under the unrestricted modeled alternatives. | No measured cosmic recurrence period, probability, cycle count or phase follows. The interval is not a confidence interval. |

## What is original to this extension?

The returned datasets, two explicit witness pairs, comparison of exact timing with spatial sensing, reflection ceiling, and matched lattice-gas transient control are contributions of this research program. Finite-period arguments, Shannon entropy, predictive equivalence, lattice approximations and symmetry-based indistinguishability are established tools. No claim of publication priority is made. The cited authors did not validate or endorse these calculations.

## What would materially strengthen the result?

1. **Independent replication.** Give another group the rule, trigger, two starting states and target definitions before sharing output tables. Ask for a separate implementation and discrepancies. Two algorithms prepared together are a check on coding, not outside replication.
2. **Robustness.** Hold out new ring sizes, state resolutions and asymmetric neighbor perturbations. Introduce missed triggers and bounded error. Declare success using an out-of-sample risk criterion rather than treating numerical near-equality as exact.
3. **Experimental separation.** For the two-network test, hide the wiring, calibrate on planar modes and reserve nonplanar modes. Reject both candidates if appropriate. For a claim about physical space, first derive a joint response of light, clocks and material rulers, then test a predeclared difference from a competing model with an uncertainty budget. The model-specific 0.513% is not a laboratory threshold.
