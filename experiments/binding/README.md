# Acceleration, clocks and apparent returns
December 25, 2026 • Computational follow-up to Scott Sundy's recurrence studies

Run python field.py, python checks.py, then python transient.py in this directory using Python 3.10+, NumPy and SciPy. The CSV files are included. No network or other input is needed. These are two separate experiments. The lattice does not generate the field theory.

## Experiment 1. What can binding forces explain?
A localized transition between two stable field values acts as an extended object. Its size is the distance between the −0.5 and +0.5 crossings. A small internal vibration changes this width. The clock is the vibration frequency in lab coordinates. It is a field profile, not a rod made of atoms. Both measurements come from the same trace.

The model, in units with wave speed 1, is

    u_tt = u_xx + 2u(1−u²) − a(t)u_x
    a(t) = push × [1−cos(2πt/24)]/24 during 0 to 24, zero thereafter.

The drive is an external forcing choice, not a closed energy-conserving mechanism. Every run starts with the same stationary tanh profile plus 0.012 tanh(x)/cosh(x) and zero initial velocity. No moving profile is initialized. Centered differences in space and time, dt = dx/2, fixed endpoints near −120 and 160. The endpoint distances exceed the observation time in wave travel units. A 0.1 sample spacing records the center and width. The center slope, mean fitted width and angular frequency use 36 ≤ t < 100 after the drive ends. A sinusoidal fit with free offset and frequency approximates the weakly radiating mode. Ratios use the resting run on the same grid. checks.py also fits the spacing of individual maxima. This checks the frequency estimator, not a second independent physical clock.

The final column of field.csv is an after-the-fact prediction from measured speed. At push 1.1 the absolute error in clock ratio decreases from about 0.00269 to 0.00078 to 0.00031 as spacing halves. At the fastest setting the final error is 0.00081. Residual vibration, radiation, finite observation time and discretization limit precision. These are numerical comparisons, not experimental uncertainty estimates.

### Why both ratios track one another
After forcing, the continuum equation uses the Lorentz-invariant wave operator and a local scalar potential. For a traveling profile U((x−vt)/s), substitution gives (1−v²)U''/s² + 2U(1−U²)=0. Matching the stationary shape gives s = sqrt(1−v²). For the vibration the comoving time coordinate is (t−vx)/s, which on x=vt becomes st. Thus both ratios are expected. This explanation uses the symmetry of the equation. Finite grid spacing breaks the exact symmetry. No Lorentz factor sets the numerical motion or vibration. This does not derive relativity from recurrence or eliminate laboratory time.

Newtonian negative control in checks.py uses two unit masses with a spring and equal external drives matched to measured coasting speeds. Subtracting the two equations cancels the drive. Their separation satisfies r'' = −3(r−1), independent of speed. Its measured midpoint and frequency stay fixed. Only the field model has the relevant symmetry.

Background on the wobbling field solution: https://arxiv.org/abs/0907.3611

## Experiment 2. A reversible baseline and a noninvertible variant
Use the four-particle, zero-momentum square lattice gas from https://github.com/scottasundy/recurrence-dynamics-study with periodic boundaries. Enumerate all starts. Normally an isolated opposed pair rotates by 90 degrees before streaming. At one special site in the variant, either orientation exits vertical. Particle count and momentum remain fixed, but the old orientation is lost. This explicitly changes the physics. A globally reversible finite system cannot have an off-cycle transient.

For each start follow directed edges until a known path or repeated complete state is found. The transient length is the number of updates before first entering a cycle. Count a repeated view only when two distinct pre-cycle states share the same nine, sixteen or twenty-five site counts, including multiplicities. All starts are weighted equally. Counts refer to starts, not independent trajectories. The total is L^8 + 2 binomial(L²,2)². The three sizes give 1,025 early repeats among 11,224 transient starts. The maximum transient lengths 9, 20 and 15 give no evidence of monotonic growth. Holding particle number fixed changes density with size. This is not a replication of long transient scaling in turbulence.

Background: https://doi.org/10.1103/PhysRevLett.60.2715

## What would bridge these results?
A candidate microscopic recurrence rule would have to support a persistent moving bound excitation with a measurable internal mode. Estimate propagation speed independently. Measure freely coasting objects at multiple orientations and grid resolutions, including a second type of clock. Compare with a single common speed scale without tuning each clock. A match for one field profile alone cannot establish frame equivalence or a universal time law.
