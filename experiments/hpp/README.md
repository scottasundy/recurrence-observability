# What can a clock made of changes recover?
Computational research note • 25 December 2026

Run `python study.py` with Python 3.10 or later. Compare stdout with results.txt.
The script uses only the standard library. The calculations exhaust one finite model.
They are not laboratory measurements or estimates for the cosmos.

## Scope and baseline
This extension independently implements the 3×3 periodic HPP lattice in
[Scott Sundy's dynamics study](https://github.com/scottasundy/recurrence-dynamics-study)
and uses the distinction between physical and observational recurrence in the
[larger framework](https://github.com/scottasundy/recurrence-framework).
Four particles occupy distinct directed channels with zero net momentum.
Opposed pairs alone at a site rotate by 90 degrees, then particles move one cell.
The update permutes 9,153 states in 2,061 closed orbits. Each history extends
in both directions with no preferred first state. A finite permutation makes
exact repetition inevitable here. It cannot demonstrate perpetual variation.

## A clock without a numerical time coordinate
Label each state by its nine site counts. Keep vertices entered from a different
label. Connect each retained vertex to the next retained vertex in the oriented
cycle, discarding the intervening durations. The resulting graph has 8,982
vertices and a unique predecessor and successor at each vertex. A memory of
four successive labels can be assigned at every vertex just by following
predecessor links. There is no external clock reading in this description.
The orientation and adjacency are still physical input. A cycle alone has no
absolute lap counter. Reversibility supplies no preferred psychological arrow.
This construction only models ordered records, with no claim about awareness.

Two starts are indistinguishable if their entire forward label sequences agree.
For a periodic sequence its shortest repeating word at the specified start is
an exact key. For arbitrary starts the initial reading counts even inside a run
of unchanged labels. The change-only record collapses adjacent duplicates,
including those across cycle boundaries. Ambiguous means a key is shared.

| Eligible starts | All updates | Changes only |
|---|---:|---:|
| All 9,153 | 54 ambiguous | 360 ambiguous |
| Same 8,982 event entries | 36 ambiguous | 36 ambiguous |

On event entries, the actual sets of indistinguishable states coincide, checked
by assertion. Restricting starts excludes 171 states inside unchanged runs.
The observer does not acquire information for free. Knowing that a change just
occurred supplies a boundary condition. In one three-state orbit all four
particles bunch together, spread to four sites, then occupy those same four
sites with different velocities. An observer joining during the spread cannot
tell how long it will last from the change-only record.

## Detecting a return
In 27, 63 and 9 cycles the update lengths 3, 6 and 12 compress to 2, 4 and 10
events respectively. In the remaining cycles the lengths stay equal. In all
2,061 orbits the shortest repeating event word spans the entire event cycle.
This describes a known periodic model with access to the complete record.
648 orbits repeat a density label at distinct event entries within one circuit.
One familiar image therefore cannot certify a complete return. At one fixed
site, 232 orbits give no ticks at all. Sensor choice matters.

## Backaction experiment
Passive readout copies the nine counts and leaves the physical update untouched.
A second device reads the same counts and once rotates an isolated opposed
pair at the upper left before the regular collision. This deliberately selected
interaction preserves particle number and total momentum and changes 256
starting microstates. There is no effect for the remaining states. A pulse
without recording has exactly the same physical effect. No energy cost,
apparatus dynamics or quantum measurement is modeled.

Compare each treated trajectory with its untreated counterpart. Density distance
is the sum of absolute site count differences divided by eight, ranging from
zero to one. It is the minimum fraction of particle mass requiring relocation
to match snapshots, not a count of identifiable particles. Among the 256
affected states the distance is initially zero, then 0.5 after one update.
After two updates the mean is 0.5703125, with some disjoint maps. At three
updates half have identical densities again while underlying states still differ
by invertibility. These are uniform counts over configurations, not a probability
law for real detectors.

## Relativity check and limitation
Take identical transverse light clocks with mirror separation L, invariant light
speed c, unchanged transverse length and inertial lab geometry. Let h be the
lab light path per moving one-way tick in units of L. Horizontal displacement
is (v/c)h in those units. Pythagoras gives h² = 1 + (v/c)² h². The moving to
lab tick ratio is 1/h. The script solves this geometry numerically and checks
against the special-relativistic formula. See [light clock derivation](https://phys.libretexts.org/Bookshelves/University_Physics/Mechanics_and_Relativity_%28Idema%29/10%3A_Einstein%27s_Postulates/10.02%3A_Consequences_of_Einstein%27s_Postulates).

This is an independent consistency check. The lattice does not yield this law.
A fixed site can show zero changes while a stationary neighboring sensor ticks.
Counting arbitrary changes cannot define universal proper time. A stronger
test would need moving observers and multiple calibrated clocks built from
one dynamics, measuring their ratios without imposing the Lorentz factor.
