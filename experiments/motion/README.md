# A clock made of coupled rotors
Computational follow-up • December 25, 2026

## Verdict
Two measurable effects approach one relativistic prediction in the smooth regime of a discrete chain. The agreement is approximate, scale dependent, and expected from the chosen forces. The model retains a preferred grid and update order. It is a new model, not a consequence of the HPP recurrence study.

## Reproduction
Use Python 3.10+, NumPy and SciPy. Run python run.py, python probes.py, python compare.py, then python shared.py. Run in this folder. Comparison values are computed after dynamics. The first three scripts overwrite summary.csv, individual tracks, signal.csv, cycles.csv and comparison.csv. The last writes shared.csv and events.csv and prints the results given in shared.txt. No external data are needed.

## Local rule
Each site stores its last and current angle in integer units of 2π/2^36. For the large runs angle is unwrapped with fixed ends. Use s for the site, n for step, u for angle in radians. With K = 0.36 and g = K/L², add this kick rounded to the nearest angle unit to twice the present value minus the previous one.

    K[sin(u_right − u) + sin(u_left − u)] − g[sin u + sin(2u)]

During launch only, add a smooth external push proportional to the local spatial gradient before rounding. It shuts off after 40L updates. No moving width or moving clock period is supplied. The previous angle follows by the same subtraction, so the undriven rule is reversible. This reversibility alone implies no Lorentz symmetry.

The two-harmonic potential was selected because it supports a localized twist with an internal vibration. A related published model is https://doi.org/10.1103/PhysRevE.51.4958 . Here the neighbor torque is sinusoidal. Each run prepares a winding with a relaxed ramp from zero to 2π, perturbs it and launches it. No spontaneous creation from random initial conditions was demonstrated. The sharp 0,π,2π interface is pinned. Its crossing interpolation and nearly zero vibration are not a reliable clock.

## Calibration and interpretation
For each L, probes.py measures small standing waves on a separate 256-site ring using the same force. The zero mode has nonzero frequency. Compute c_eff(k) = sqrt(ω(k)² − ω(0)²)/k and use the smallest nonzero k for all comparisons. This is a long-wave dispersion coefficient, not a direct front velocity. It is not the one-site-per-update bound on causal influence. Choosing this comparison assumes a massive-wave expansion. The measured coefficient varies with wavelength.

Linearization ignoring rounding gives 4 sin²(ω/2) = 3g + 4K sin²(k/2). This is not Lorentz invariant. For smooth, slowly changing fields the leading continuum equation is u_tt = K u_xx − g(sin u + sin 2u), with characteristic speed sqrt(K). This explains why dilation and contraction are expected. Increasing L reduces the on-site force and broadens each twist. This is a family of rules, not a convergence proof for one fixed material. The symmetry is encoded at leading order by the wave-like design. It was not derived from recurrence alone.

## Reading the results
An observer tracks the center crossing at π and width between π/2 and 3π/2. This assumes access to a spatial profile on a lab slice. The clock is the internal oscillation of that same width. The two outcomes are correlated. Samples are every L updates. Fit after 60L until 180L. A linear center fit gives speed. An offset plus sine and cosine with fitted frequency gives width and clock rate relative to rest. compare.py checks peak spacing with quadratic peak interpolation. Frequency estimates with large residual/amplitude or conflicting peak fits should be discarded, especially the strongest drives at L=4 and L=8. At L=32 all four moving peak ratios agree with the fit within 0.0002. At the fastest setting there are only five peaks. Decimal places describe numerical outputs, not physical accuracy.

At L=32, push 1.1, the width and clock ratios are 0.59912 and 0.59696 versus 0.60144. For the same push at L=16 the clock ratio is 0.58620 versus 0.60511. At L=32, push 1.45 the clock ratio is 0.43722 versus 0.45074. No universal exact law follows.

shared.py runs three structures simultaneously at L=16 on 13,441 sites. The outer two travel in opposite directions. They remain separated, so this is a directional control, not a collision test. Each observer records successive local maxima in its own width without timestamps in events.csv. The detector still samples on the grid schedule. For validation the laboratory regresses peak steps on tick number, obtaining periods 231.20, 135.24 and 231.20. Use the ratio of periods, not the raw finite-window counts. Agreement of opposite directions tests reflection symmetry, not equivalence of inertial frames. No synchronization or moving-frame signal isotropy test is implied.

## Exact recurrence control
probes.py separately uses a ring of three sites, eight angle bins per site, g=K/16 and angles reduced modulo one turn. It checks the entire permutation of 8^6 states (two slices), then counts cycles in which the current angle triple appears twice before a complete return. There are 6,736 cycles and 2,250 such early repeats. The longest period is 1,386. Every full state is on a cycle, with no off-cycle transient. These counts do not transfer to the long chain. Its finite launch and settling intervals are not evidence of convergence to an attractor.

A stronger test requires a second independent clock mechanism made from the same dynamics and a moving-frame comparison of signals in both directions. Neither a common limiting speed for all probes nor the full Lorentz transformations have been demonstrated.
