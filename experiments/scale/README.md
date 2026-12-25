# How well can a grid hide?
25 December 2026 • Numerical follow-up to Inside the Rotor Grid

## Scope and reproduction
Run python study.py then python check.py with NumPy and SciPy. scales.csv includes all three interpolation spacings. Use the last seven rows for the reported estimates. limits.csv contains the fixed-band control and precision diagnostic. This is a traveling-profile calculation for the unrounded rotor rule, not a time march of the original integer chain. The sweep holds speed fixed instead of holding launch strength fixed. It probes a family of local force strengths. Its extrapolations are not bounds on physical space.

## Local recurrence
With angle u, neighbor differences d+ and d− (neighbor minus center), K=0.36 and scale L, the forward angle plus the previous angle minus twice the present angle equals

    K [sin(d+) + sin(d−)] − K/L² [sin(u) + sin(2u)].

For a smooth profile in y=(site−v step)/L the left side is a centered second difference with shifts ±v/L. Spatial shifts are ±1/L. We solve this equation for a stationary and a coasting twist using Newton iteration, fixing the center at π and clamping the tails beyond |y|=14. Width is between π/2 and 3π/2 crossings. The smooth ansatz omits launch transients, possible radiative tails, lattice-scale resonances and any stability test. It does not assume a Lorentz contraction.

An infinitesimal vibration with dependence exp(i f step/L) multiplies the two time-shifted perturbations by exp(±i f/L). Linearizing the same recurrence gives a frequency-dependent banded matrix. Locate its internal mode by the zero of the inverse projected response to an odd probe. Check the residual directly. The numerical mesh dx interpolates this profile, distinct from the physical grid. The two finest interpolation meshes agree within 1e−8 in reported ratios. This checks discretization of the solver only.

## Observable tests
Use v=0.36 sites/update, 60% of the continuum speed sqrt(K)=0.6. Special relativity predicts a ratio of 0.8 for both width and clock rate. For small signals about a constant vacuum the exact unrounded dispersion law is

    4 sin²(ω/2) = 3K/L² + 4K sin²(k/2).

Use positive wave number magnitudes for the two directions s = ±1, solving ω(k) − s v k = m f/L with m=2 or 6. Group delay per lab distance is 1/(dω/dk − s v). Each idealized same-frequency echo period is the sum of the two delays times an arm length proportional to the measured width. Compare its rate with its stationary value. Clock disagreement is one minus the sixth-harmonic echo rate ratio divided by the vibration rate ratio. The mixed trip uses 6 out and 2 back. Directional asymmetry is twice the right-minus-left difference divided by the sum. Both use ideal comoving pickups and instantaneous relay. These are narrowband group-delay estimates, not a self-contained apparatus. At L=16 the calculated 14.09% asymmetry is close to the earlier 14.31% packet experiment at a slightly different speed and amplitude.

## Why the errors shrink
In scaled coordinates q=Lk and W=Lω, expand the sines with bounded q. Then

    W² = K(q²+3) + [K²(q²+3)² − Kq⁴]/(12L²) + O(L⁻⁴).

The leading wave equation has Lorentz symmetry. Higher terms keep information about the grid. The same even-power expansion applies to the centered differences of smooth twists. This explains why a leading inverse-square discrepancy is plausible for isolated smooth modes away from thresholds. It is not a theorem about all observers.

On L=128 to 1024, logarithmic slopes for directional and clock discrepancies are −2.002 and −2.002. The largest L gives coefficients near 26 and 28. A planning estimate for these two specific errors below a fractional tolerance e is L roughly sqrt(28/e), with rest width about 1.52 L sites. This is an extrapolation beyond the tested range for small e and cannot be converted to meters without a physical calibration. The prior 36-bit angular step divided by K/L² grows with L. It reaches 0.000266 at L=1024. This is a scale comparison, not an error bar. Fixed rounding eventually suppresses weak kicks and makes indefinite extrapolation invalid.

For the control hold the two encounter frequencies fixed at 2 and 6 times 0.7459/32 radians per grid update instead of reducing them with L. The signal then resolves more of the grid relative to the object. Run from L=32 because the lower fixed frequency is below the stationary gap at 16. At L=1024 directional asymmetry remains 5.43%. This test requires increasing bandwidth relative to the internal clock. A sufficiently precise or high-bandwidth observer and an observer limited to low frequencies are different experimental scenarios.

## Laboratory interpretation
A possible null experiment compares opposite equal vacuum arms from a common oscillator with two phase-coherent frequencies and local return-phase detection. Interchange the outbound and return frequencies, swap converters and arms, rotate the apparatus, and monitor daily and annual orientation dependence. Model ordinary dispersion, converter delay, drift, motion and rotation before attributing a residual. A quantitative prediction first needs a three-dimensional electromagnetic theory, matter clocks and rulers derived from the same rules, and a proposed preferred-frame velocity. Reproducing these tests alone would not establish gravitational or quantum physics.

Real-world comparisons with different observables:
- https://arxiv.org/abs/1409.7951
- https://arxiv.org/abs/1412.6954
- https://doi.org/10.1103/PhysRevD.84.081101
- https://doi.org/10.1038/s41586-019-0972-2
