# Three-dimensional rotor study | Technical notes

## What was tested
A real-valued, local, reversible, second-order scalar update on a cubic lattice. All results are for selected rules. This is a construction of approximate symmetry, not a derivation of physical spacetime from recurrence. In contrast to the tiny integer ring, the state space here is continuous. An exact return of the full system was neither assumed nor observed. Reversibility alone does not ensure a return in this model.

The reference calculation in baseline/ reproduces the previous traveling-profile sweep. For the extension, the squared wave speed K changes from 0.36 to 0.16. With the old value a 3D nearest-neighbor alternating wave would give A = 0.36(12 + 3/L²) > 4, outside the linear stability interval. The comparison uses a speed scaled to c = sqrt(K) = 0.4, except where explicitly swept. The new coupling, real-valued angles and continuously interpolated wall approximation are substantive choices. Precision tests of this model do not constrain actual space.

## Local forces and sufficient conditions
Write b for one member of each pair of opposite bonds. At each update take twice the current angle minus the previous angle and add

    K sum_b w_b [F(u(x+b)−u(x)) + F(u(x−b)−u(x))]
    − K/L² [sin(u) + sin(2u)].

Use F(z)=sin(z) unless noted. No drive is present in this equation. The linear-link control changes only F to z. The on-site term is still nonlinear. In the weak-wave calculations all links linearize to the same slope, and the vacuum curvature is 3. L controls the number of sites per characteristic length, not total box size. Increasing L weakens the on-site force. This is a family of rules.

For these centered pair rules with smooth fields in X=x/L and T=n/L, let M=sum w_b b bᵀ. The leading PDE is

    u_TT = K M_ij u_ij − K [sin(u)+sin(2u)].

Opposite links remove first derivatives. The same centered update cancels odd time terms. Equal eigenvalues of M give one isotropic leading wave speed in the specified coordinates. A scalar on-site potential is compatible with transforming the field as a Lorentz scalar. A common speed across interacting sectors is required for a common ordinary Lorentz transformation in these coordinates. A lone constant anisotropic metric can be rescaled, so comparison to a reference sector or fixed lab convention matters. These are sufficient conditions within this class, not a uniquely minimal list across all physics. Uniformly biased couplings, distinct characteristic cones, damping or derivative couplings can spoil the conclusion. Spatial isotropy and Lorentz covariance are different tests.

## Six weak-wave rules
Weights are per bond, with both signs included in the update.
- axis uses 6 axial neighbors with weight 1.
- face uses the 6 axial neighbors with weight 1/3 and 12 face diagonals with 1/6.
- cube uses 6 axial neighbors with 4/9, 12 face diagonals with 1/9 and 8 body diagonals with 1/36.
- space4 uses 6 axial neighbors at distance one with 4/3 and 6 axial neighbors at distance two with −1/12.
- both4 applies the space4 linear operator A and changes the kick from −Au to −Au + A(Au)/12. This is a deliberate space and time discretization correction. The extra operator enlarges the local neighborhood. It has only been tested in the weak-wave sector.
- biased uses axis but multiplies the z weight by 1.1. This is an intentionally broken control.

The frequency in radians per update obeys 4 sin²(ω/2)=A, with

    A = K [3/L² + 4 sum_b w_b sin²(k·b/2)].

For both4 replace A on the right by A−A²/12. All rules stay within the linear stability interval on the tested range. For signed space4 bonds each axis contributes 4s²(1+s²/3), s=sin(k_i/2), ensuring nonnegativity. moments.csv gives conservative upper bounds before temporal correction. Uniform stability of the vacuum does not prove stability of every nonlinear configuration.

For q=Lk fixed and W=Lω, Taylor expansion gives

    W² = R + [R² − K sum_b w_b (q·b)^4] / (12L²) + O(L^−4)
    R = K(3 + qᵀ M q).

For cubic symmetry the spatial fourth moment is isotropic if Mxxxx = 3 Mxxyy. Face and cube meet that condition without cancelling the entire correction. Space4 sets that spatial moment to zero but leaves the time error R². Both4 cancels both leading terms. This explains the observed powers. The central differences and tuned corrections are design choices, not evidence of new fundamental laws.

## Wave tests
waves.py samples 4,096 Fibonacci sphere directions and five named directions. It sweeps seven L values, q magnitudes 2, 4, 8, and frame speeds 0.3, 0.6, 0.8 times c along x, y and z. The 378 summary rows include repeated angular and frequency tests across boosts. Maxima refer to sampled points. For a boost in direction j,

    W' = γ (W − β c q_j),   q'_j = γ (q_j − β W/c).

The remaining components are unchanged. The reported boost residual is max |W_rule(q')/W' − 1|. The Lorentz formula is used only as a diagnostic after solving the rule. Frequency spread is (max W − min W)/sqrt(K(3+|q|²)). Frequency error is the maximum absolute relative error against this same continuum reference. The fixed-k control uses |k|=1 radian per site regardless of L. No measure here is an experimental bound. Wave powers use q=4, β=0.6 and L=64,128,256,512 to avoid small-L corrections and the smallest numerical differences.

An independent full-volume check advances seeded random real amplitudes in a 40³ periodic box for 64 steps using neighbor shifts. It compares the resulting field at four times to exact discrete Fourier propagation for the same initial two slices. This checks coding and signs, not the validity of the physical model. controls.py couples two scalar fields by the mass matrix [[0.48,0.13],[0.13,0.92]] in scaled coordinates, with equal or unequal gradient speeds. It compares both branches with one reference boost for q=4, β=0.6.

## Nonlinear checks
walls.py considers plane-parallel twists normal to (1,0,0), (1,1,0) and (1,1,1), labeled d=1,2,3. For planar data the projected links are exactly b·n with n a unit normal. Continuously interpolate y=(n·x−v step)/L, solve the nonlinear difference equation for its moving profile and find the localized vibration by linearization. See baseline/study.py for the 1D precursor. The profile is held fixed outside |y|=14, centered at π. Width is the distance between π/2 and 3π/2 crossings. The vibration is a pole in the response to an odd probe. The normalized residual is checked directly. A smooth traveling ansatz misses radiative tails or instabilities. Width and vibration are related properties of one structure.

The echo calculation uses plane waves normal to these high-symmetry planes. Solve ω−s v k = m f/L, s=±1, m=2 or 6, f the scaled vibration frequency. Use inverse relative group speeds as leg times per length. The sixth-harmonic ideal echo uses an arm proportional to wall width. The signed disagreement is 1 minus its rate ratio divided by the vibration rate ratio. The mixed trip uses 6 out, 2 back. Asymmetry is twice the right-minus-left difference divided by the sum. No independent physical relay or internal synchronization was built. Fits use absolute errors over L=128 to 1024. A negative result indicates a reversed sign. The .05 mesh cross-checks .025 at L=32,128,1024. The fourth-order combined rule is not used for these nonlinear tests.

The slab simulations use integer coordinates (j,y,z), j=x+[d≥2]y+[d≥3]z, periodic transversely at constant j and fixed at the two longitudinal ends. Sites update separately with independent initial perturbations. The center is the transverse mean π crossing. Width is the mean separation of the outer thresholds. Resting and launched walls begin from the same relaxed ramp with a small internal perturbation. An external gradient push acts for 60L updates, with no prescribed contraction. Analysis starts at 90L. The sinusoidal fit uses measured coasting speed and compares against a separate profile calculation at that speed. A narrow periodic slab cannot test all transverse perturbations, finite particles, rotation or complex apparatuses.

## Context
The weak-wave designs are related to established work on isotropic lattice Laplacians and discretization improvement. The nonlinear wall is related to discrete double sine-Gordon models. The particular comparisons here are computational exercises without a claim of priority.
- https://arxiv.org/abs/1202.3299
- https://arxiv.org/abs/hep-lat/9611010
- https://doi.org/10.1103/PhysRevE.51.4958
