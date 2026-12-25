# Technical supplement

## 1. A precise question

Let H be the allowed histories or models and O the full accessible record under the specified protocol. For a measured record y, let C(y) = {h in H such that O(h)=y}. A quantity Q is uniquely identifiable for y exactly when C(y) is nonempty and Q is constant on C(y). Necessity follows because any algorithm receiving the same y must give the same output. Sufficiency follows by evaluating Q on any consistent candidate, subject to finding one. This criterion does not guarantee a computationally efficient procedure. With bounded errors replace equality by consistency with the error bounds. Empty sets reject all candidates under those assumptions.

This is a standard identifiability argument. The contribution of this package is its worked examples and exact counts. Unlike statistical prediction on noisy observations, the ring uses a known finite deterministic map and exact observations. A selection of protocols can identify a property if their joint records distinguish all pairs with differing property values.

## 2. Hidden durations in a ring

Site indices are modulo three. Each site angle x is an integer from 0 to 7. Write S(x)=sin(πx/4). For previous triple p and current triple x, the next triple is

    y_i = [2x_i − p_i + round((1.44/π) ×
           (S(x_left−x_i)+S(x_right−x_i)−(S(x_i)+S(2x_i))/16))] mod 8.

The next complete state is (x,y). The same formula recovers p given x,y, so all states lie on cycles. A six-digit octal label gives p then x. State 64 decimal is 000100 in octal. State 5231 is 012157. The CSV columns old and now contain three digits each, including leading zeros. The single site gives the same primitive event word 1,0,7,0 from either state, including the current event. Both forward and backward records therefore agree. The physical periods are the shortest full-state returns. Timestamps would distinguish these states.

An event is p_0 different from x_0. All instruments read at this trigger only. Additional sensors are sampled at exactly the same entries. The target next value is the next changed symbol at site 0, not its next per-update value. Entries are weighted equally, not orbits. A site that never changes produces no entries. There are 229,376 event entries out of 262,144 complete states.

src/measure.py groups entries by their current symbol vector. Each refinement appends one previous event, combining the current observation with the predecessor's previous class. This nested partition stabilizes when the class count stops growing. Equal classes then have equal predecessor classes forever. Since the event map permutes a finite set, its backward histories repeat and determine the entire forward observed word too. Stable agreement need not imply the same elapsed gaps. The column hidden_total counts gaps greater than one. gap_known includes all uniquely determined gaps, including one. No assumptions about uniform probabilities in nature are made.

independent.py implements the update in scalar Python, traverses all 6,736 physical cycles and assigns each event its forward primitive periodic word, retaining phase. On periodic streams equality of infinite forward observations and equality of infinite backward observations at the same entry are equivalent, by their common period. This independent computation also checks the prior gap, singletons and observable class counts. A full period is resolved if every member of a class lies on a physical orbit of the same length.

## 3. When measuring more precisely cannot help

Write a_i = 1 − cos(k_i), with k in radians per site. In the two periodic scalar networks, K=0.16, L=32 and A = 4 sin²(ω/2) = K(3/L² + D). Use the stable positive-frequency branch. For network 18 the individual axial and face-diagonal neighbor weights are 1/3 and 1/6. For network 26 the axial, face and body weights are 4/9, 1/9 and 1/36. Summing w_b [1 − cos(k·b)] over signed neighbors gives

    D18 = 2 sum_i a_i − (2/3) sum_{i<j} a_i a_j
    D26 = 6[1 − product_i (1−a_i/3)]
        = D18 + (2/9) a_1 a_2 a_3.

This proves exact agreement for modes confined to any coordinate plane. It does not assert equivalence for arbitrary spatial observations, finite boundaries or nonlinear disturbances. waves.py checks the identity at 1,000 wave vectors. In the proposed blind experiment use periodic modes (2,2,1) and (3,0,0) multiplied by 2π/N. At N=36 the ratio difference is 0.00002274594. For symmetric bounded error e on each predicted outcome the possible results cannot overlap if 2e is less than this gap. Do not interpret a one-standard-deviation error as a hard bound. Validate on other modes and allow neither fit.

The separate 0.513% control uses axial k=1, L=1024, spatial weights 4/3 for nearest and −1/12 for second axial neighbors, then A→A−A²/12. It compares |ω / sqrt(K(1+3/L²)) − 1|. There is no calibration to atoms, meters or optical frequencies.

## 4. Common limiting speed

The linear two-field calculation uses q=Lk and X=4L² sum_i sin²(q_i/(2L)). Use the eigenvalues λ of

    [ 0.16 X + 0.48       0.13          ]
    [ 0.13                c₂² X + 0.92  ]

and positive W=2L asin(sqrt(λ)/(2L)). Test c₂=0.4 or 0.404. Sample 4,096 Fibonacci directions and five reference directions at |q|=4. Transform W'=(W−0.6×0.4 q_x)/0.8 and q'_x=(q_x−0.6 W/0.4)/0.8. Retain transverse components. Tabulate the sampled maximum |W_rule(q')/W'−1| for each sorted branch. These reproduce the earlier fields.csv control. Equal gradient speeds permit simultaneous rotation to mass modes at leading order. Unequal gradient speeds leave different characteristic cones even with mass mixing. Other interaction models can have scale-dependent speeds. This example does not demonstrate their convergence. See [Anber and Donoghue](https://arxiv.org/abs/1102.0789).

## 5. Interpretation and prior work

The programmable network tests the inference protocol. For a vacuum test, specify the photon, ruler and reference-clock response, predict the orientation and time harmonics, then compare calibrated data under reversal and controlled rotations. The scalar simulations supply none of those physical calibration parameters. A null result constrains the tested response. Deviations require checking ordinary dispersion, anisotropic materials, drift, temperature, tilt, rotation and frequency conversion before proposing new physics.

- [Shalizi and Crutchfield, Computational Mechanics](https://arxiv.org/abs/cond-mat/9907176)
- [Crutchfield, Unreconstructible at any radius](https://www.sciencedirect.com/science/article/abs/pii/0375960192901326)
- [Thampi et al., Isotropic discrete Laplacian operators](https://arxiv.org/abs/1202.3299)
- [Nagel et al., Direct terrestrial test of Lorentz symmetry](https://doi.org/10.1038/ncomms9174)
- [Baynes et al., Odd-parity optical resonator test](https://doi.org/10.1103/PhysRevD.84.081101)

## 6. Expanded protocol and transient checks

The timing flag records whether the immediately preceding gap exceeded one at every trigger. The exact-gap protocol stores that count itself. The independent enumerator compares phase-aligned periodic words including those tags. See [theory.md](theory.md) for entropy, synchronization and reflection results. Decimal probabilities refer to uniform event-entry sampling.

For the HPP comparison, enumerate four distinct directed channels on a periodic square grid with net momentum zero. With N sites there are N⁴ configurations with one particle in each direction, plus two choices of axis with two particles per sign, contributing 2 binomial(N,2)². At an ordinary site an isolated opposed pair switches axes, then every particle streams one step. At site zero in the defect case an isolated opposed pair always exits vertically. Following each path until a repeated complete state or a classified path gives its transient length and terminal period. A repeated visible pattern counts only if the full site multiplicity vector repeats at two indices both strictly less than the transient length.

For an account of the literature and the difference between physical transients and inference time, see [the comparative review](docs/recurrence-evidence.md).
