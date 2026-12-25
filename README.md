# Recurrence and observability
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25635938.svg)](https://doi.org/10.5281/zenodo.25635938)

**If you see the same thing twice, how do you know the whole world repeated?**

Imagine three numbered dials. You can see only one. Every time its number changes, you write down the new number. Two different starting arrangements give you this same repeating notebook entry.

**1 → 0 → 7 → 0 → 1 → …**

One system takes six steps to get back to the start. The other takes 26. Your notebook leaves out the waiting times, so the two records agree forever.

![The same four changes take six updates in one cycle and 26 in another.](event-cycles.png)

In this particular example, even a perfect prediction of the next number leaves **44 possible states and five possible cycle lengths**. Add a clock to the short cycle and 24 states still fit, but they all agree on the cycle length. You can know how long a cycle lasts without knowing exactly what is happening inside it.

## Start here

| If you want to… | Open |
|---|---|
| Understand the whole idea without equations | [Plain-language walkthrough](docs/start-here.md) or [12-page illustrated guide](A-Guide-to-Recurrence.pdf) |
| Try the experiment yourself | [Download the offline experiment](Explore-Recurrence.html) and open it in a browser. On GitHub use **Download raw file**. No installation or connection needed after download. |
| See how the three repositories fit together | [Project guide](docs/projects.md) |
| Follow a claim to its data | [Study-by-study results](docs/findings.md) and [all 12 recording methods](docs/measurements.md) |
| Review the science | [Technical paper](Recurrence-and-Observability.pdf) · [Proofs](theory.md) · [Methods](methods.md) · [Literature](docs/recurrence-evidence.md) |

## Three experiments to try

1. **Hide the clock.** Compare changes only with every update. Where did the extra 20 steps go?
2. **Predict the next number.** In the live search, choose C with nothing extra. After 87 readings, both 0 and 6 are possible. At 88, only 0 is possible. Two complete states still fit.
3. **Change the question.** In the all-cases comparison, change the extra yes-or-no question. Which one tells you more about the cycle length? Which one tells you more about the full state?

[Instructions and expected answers](guide/README.md)

## Two observers with the same amount of storage

Both observers record the same 72 changes and one extra yes-or-no answer at each change. We tried every possible starting state where the watched dial just changed. Each column shows how often only one answer was possible.

| Extra question | Which complete state is it? | How long is the cycle? |
|---|---:|---:|
| Are the two neighbors in different halves of their dials? | 1.31% | **97.73%** |
| Is dial 1 in positions 4 through 7? | **88.69%** | 95.14% |

The first question hides which neighbor is which. The second keeps that distinction. Both answers have the same balance of yes and no across the 229,376 eligible starts. Neither question wins at everything. [How the comparison works](docs/sensors.md)

## What else did we investigate?

- **What counts as a clock?** An observer can count changes without timestamps. The rule still supplies an order, and some observers see no ticks while others see motion. [Read the clock example](docs/start-here.md#3-could-change-itself-be-a-clock)
- **Can observation change the surroundings?** A passive recorder does nothing in this simulation. A detector that turns two particles can change the future while leaving the immediate picture unchanged. [See the paired experiment](experiments/hpp/Findings.md)
- **Can a familiar picture come back before a cycle begins?** Yes. We found 1,025 examples among 11,224 starts that took time to enter a cycle. [See the comparison](docs/measurements.md)
- **Could a grid hide from its inhabitants?** Some moving structures approximate relativistic predictions. Other clocks and signals reveal differences. The result depends on the force law and what the observer can measure. [Explore the physical tests](docs/findings.md)

## Where this fits

This is the experimental companion to Scott A. Sundy’s [recurrence dynamics study](https://github.com/scottasundy/recurrence-dynamics-study/tree/2ce582bf7c7185a319f4daba7e7e8551db90d669) and [recurrence framework](https://github.com/scottasundy/recurrence-framework/tree/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3). The dynamics study classifies returns. The framework asks what they imply. Here we change what the instrument can record while keeping the same underlying histories.

An exact calculation about a model is a conditional answer. The model supplies no proof of eternal cosmic recurrence, subjective time or a discrete universe. The moving clocks do not derive relativity from recurrence.

## Reproduce

From the repository root with Python 3.12 and NumPy installed:

```sh
python -m pip install -r requirements.txt
python verify.py
python -m pytest -q tests
# Optional offline page checks with Node.js 20 or newer
node guide/check.mjs
```

The verifier generates 11 tables in a temporary folder, checks them against the packaged results, and runs two distinct implementations on the full event space. For a retained copy add `--out ../event-records-run` with a new path. Run `python check_archive.py` for the HPP reruns and archived 3D checks. See [validation scope](RELEASE.md). No network access is needed after dependencies are installed.

1. [events.py](src/events.py) constructs the permutation and its return map. [measure.py](src/measure.py) refines histories and tabulates inference by target.
2. [independent.py](src/independent.py) implements each update with scalar arithmetic, traverses 6,736 complete cycles and groups primitive observation words. It verifies stable totals and state entropies for all twelve protocols. It does not share the vectorized state generator.
3. [transient.py](src/transient.py) classifies cycles and incoming paths of both HPP rules. [waves.py](src/waves.py) and [speeds.py](src/speeds.py) reproduce the separate wave-law examples in the [methods](methods.md).
4. [Tests](tests/test_event_records.py) include executable certificates for the 6/26 periods, the 87-event collision, the symmetry bound, class statistics, pre-cycle counts and planar wave degeneracy.

## Research status

Working paper prepared with AI assistance. The project includes numerical benchmarks, analytic arguments and exhaustive finite results. It supplies no laboratory measurement, cosmic recurrence period or derivation of special relativity. The [replication brief](docs/replication-plan.md) lists ways to challenge the results.

[Release notes](RELEASE.md) · [Citation](CITATION.cff) · [Licensing](LICENSE.md) · [Methods](methods.md)
