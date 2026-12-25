# When does a change become observable?
25 December 2026 • Follow-up to Scott Sundy's recurrence study

Run python followup.py from this directory with Python 3.10 or later. The script loads the original study.py, which runs its baseline assertions. Compare with followup-results.txt. README.md and results.txt describe the earlier work. This is an exhaustive finite-model study plus a separate signal calculation. No experimental data or new cosmological measurements enter.

## 1. Can a detector know it just crossed a boundary?
Keep the last nine-site density map in a buffer. On each update compare it with the new one, emit a flag if any count differs, then replace the buffer. Treat the first reading as unknown unless there is a prior sample. A detector watching continuously can trigger on this comparison. A recorder that wakes at an arbitrary point cannot generally reconstruct that flag. For 4,104 of 9,153 starts, both answers are compatible with the current map. Reading every other update misses at least one transition in 8,811 of 9,153 two-update windows. In a real instrument, specify noise thresholds, cadence and latency. A detected onset between samples is at best bracketed without additional assumptions.

Let F be the reversible update and D the map. Set b(x) = 1 if D(x) differs from D(F⁻¹x), zero otherwise. The inverse is for validation. A real detector uses its stored previous reading. Let R be the infinite forward map word with consecutive duplicates collapsed, keeping the current value. Let W retain every update. On this sector, exhaustively,

    W(x) = W(y) if and only if (b(x),R(x)) = (b(y),R(y)).

We grouped all states by each key and compared sets of sets. Periodic words were reduced to their shortest repeating blocks with starting phase preserved. This establishes equality of partitions, stronger than matching totals. It does not mean one flag identifies a state. The observer needs the change record too. The flag is one bit of output, not the entire storage cost. In a run A,B,B,A the two B positions have the same collapsed future, but different flags. No run lasts longer than two updates here. A run of three can defeat this method if the second and third positions have identical collapsed futures and both flags are zero.

## 2. Detecting a specific physical disturbance
Compare the original intervention at site zero with an untreated copy. The pulse rotates an isolated opposite pair while preserving all densities. For all 256 affected starts, an adjacent detector first distinguishes the copies one update later. At the pulse site the first difference occurs after 2 (68 starts), 3 (60), or 5 (8) updates, or never (120). The pair of microscopic states eventually repeats, proving the last case for this measurement. A passive observer without the untreated reference cannot automatically attribute a change to a pulse. A detector of direction could see it immediately.

## 3. Learning a recurrent pattern
There are 8,982 event entries. Group them by the last m consecutive event maps including the current reading. Count starts whose group has multiple possible next changed maps. For m = 1,2,3,4 the counts are 8,973, 3,744, 72, 0. Matching only four readings therefore suffices for exact next-event prediction under the enumerated model. Thirty-six entries still have a microscopic partner. There is no guarantee of predicting duration, identifying a unique state or certifying cosmic recurrence.

Crutchfield (1992) shows how spatial observations can fail to reconstruct a deterministic process and why memory matters. Our finite example quantifies how much history solves one prediction problem. Crutchfield and Kaneko (1988) describe long physical transients before asymptotic behavior. Here F is a finite permutation, so every state is already on a cycle. The observer's learning period is a different phenomenon. To test their transient mechanism one would need dynamics admitting off-cycle states and a size series.

## 4. Simultaneous moving sensors
For each initial state, evolve one gas for 36 updates. Five noninteracting probes start together and read site floor(v k) modulo 3 along row zero at update k. The fractional speeds describe discrete scanning, not continuously boosted material clocks. Both sensors register a tick only on a change. One sees local count and the other sees occupied versus empty. Normalize pooled ticks to the corresponding resting total. A single resting trajectory can give zero ticks, so this is not the mean of individual ratios.

Uniform enumeration and invertibility preserve the state distribution at each update. Translation symmetry makes all sites equivalent. A probe stays for fraction 1−v and advances for fraction v. Therefore its pooled tick rate is exactly (1−v)r_stay + v r_move. The script checks this identity at all five speeds. The resulting line cannot equal the Lorentz square root over an interval for any fixed speed scale. A lattice step per update is a benchmark propagation speed, not an established invariant speed. Sampling uses a preferred update order.

## 5. Separate pulse-clock control
In a shared lab geometry, signals spread at unit speed. For each flight solve |d + vt| = t by bisection for initial receiver displacement d of unit length. The clock registers round trips. No Lorentz factor sets a tick. A transverse arm gives 2/sqrt(1−v²) for the period. A parallel arm gives 1/(1−v) + 1/(1+v) = 2/(1−v²). Equal lab lengths make the periods disagree. To match, the moving parallel arm would need lab length sqrt(1−v²) relative to the unit transverse arm. Imposing this would assume the missing behavior. The next discriminating test is a bound moving object whose length follows from its internal dynamics, with two orientations and an independent oscillator. A relativity claim also requires frame reciprocity and transformation of simultaneity.

## Sources
- https://github.com/scottasundy/recurrence-dynamics-study
- https://github.com/scottasundy/recurrence-framework
- https://csc.ucdavis.edu/~cmg/papers/Crutchfield.PhysicsLettersA1992.pdf
- https://doi.org/10.1103/PhysRevLett.60.2715
- https://www.einstein-online.info/en/spotlight/light-clocks-time-dilation/
