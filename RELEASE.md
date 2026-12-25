# Recurrence and Observability 1.1.0

Local release candidate prepared 25 December 2026. Suggested repository name **recurrence-observability**. No public release, DOI, peer review or independent replication is claimed.

## Changes since 1.0.0

The companion adds a plain-language guide, a printable edition, a self-contained experiment, a map of the three projects, and two new Python tests. The original technical paper remains the version 1.0 working paper. All eleven core tables are unchanged. The interactive search illustrates how the same 44 states can share a visible history across five physical periods. The [offline checks](guide/README.md) cover seven examples, including the two ambiguous 87-reading histories. The guide was checked in Chromium at 380 and 1,200 pixel viewport widths.

## What the original study contributes

The project extends the earlier event-record draft with seven spatial protocols, including a matched comparison of equally balanced binary outputs. The new analysis identifies a reversal in the relative performance of the two sensors when the target changes from labeled state to period. It also gives an example attaining the reflection ceiling with 628 residual four-state classes. The measurements and proofs are conditional on the specific model.

## Where the work comes from

- [Recurrence dynamics study](https://github.com/scottasundy/recurrence-dynamics-study/tree/2ce582bf7c7185a319f4daba7e7e8551db90d669) supplies the research context for the conserved sector and the label-based return question.
- [Recurrence framework](https://github.com/scottasundy/recurrence-framework/tree/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3) provides the broader interpretation. These source revisions identify earlier work. New local results need not be present in either linked tree.
- The five original protocols, baseline proofs, verification tools, wave controls and literature discussion were adapted from the local event-record extension to the framework. The working paper expands the earlier Observation and Recurrence draft. AI was used for implementation, calculations, interpretation and writing. The draft uses Scott A. Sundy's project attribution and proposed licensing conventions for author review.
- Six earlier self-contained computational packages appear under [experiments](experiments). Each includes its original run instructions. Shared files are intentionally repeated where needed to run the original studies separately. The lattice baseline and scale study overlap and must not be counted as independent evidence.
- [Literature discussion](docs/recurrence-evidence.md), [methods references](methods.md) and [lattice background](experiments/lattice/methods.md) distinguish the prior literature from the present calculations. No private correspondence is included.

## Verification record

Python 3.12.16 on Linux. Direct dependencies are pinned in requirements.txt. Run the commands in [README](README.md) from the root. Set OPENBLAS_NUM_THREADS=1 for predictable CPU use.

| Local check | Coverage |
|---|---|
| python -m pytest -q tests | Eleven tests passed. Includes the fixed 72-reading comparison, rounding bounds on 512 local inputs, explicit period and prediction witnesses and class accounting. |
| python verify.py | All 11 core tables rebuilt. Exact string checks on counts and labels. Floating fields use relative tolerance 1e-9 and absolute tolerance 1e-10, raised to 1e-8 for frequency separation and its half-width. |
| src/independent.py inside verify.py | Alternate scalar implementation traversed every cycle and checked stable class totals, gap, state, period and entropy results for all twelve protocols. It checks aggregates, not every class assignment or intermediate memory length. |
| python check_archive.py | Both HPP scripts reproduced the recorded output. The lattice verifier passed its numerical checks against the archived tables. |

The original field, long-chain, signal, traveling-profile and C++ slab trajectories are archived. They were not all regenerated for this release. Run their individual READMEs in disposable copies since the scripts write to the current directory. The 3D study uses C++17. Hosted CI has not run. The workflow uses Node.js for the offline checks. For the reader’s edition see [guide builds](guide/README.md). Optional technical paper rendering uses requirements-paper.txt, Linux DejaVu fonts, python figure.py and python render_paper.py. The paper includes manually written summaries that need review if inputs change.

## Reproducing or reporting discrepancies

Check the distributed snapshot with `sha256sum -c MANIFEST.sha256`. For new results use `python verify.py --out ../fresh-results` with a new path. Keep the original reference data intact. Report the revision, interpreter, library versions, command and smallest failing state or row. Include the sampling rule and target. Read the [independent replication brief](docs/replication-plan.md) before comparing reference answers.

The manifest covers tracked files other than itself. To refresh it after intentional changes, stage the files and run `git ls-files -z -- . ':!MANIFEST.sha256' | xargs -0 sha256sum > MANIFEST.sha256` from the repository root on Linux. Review the scientific changes before updating the expected values.
