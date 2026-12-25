# Using and maintaining the offline guide

Download the [self-contained page](../Explore-Recurrence.html) and open it in a browser with JavaScript enabled. GitHub displays source code when viewing an HTML file. No server, login or network connection is needed after download. For a text alternative see [Start here](../docs/start-here.md).

## Three things to try

1. Compare cycle A and B under changes only, then every update. The same four written numbers cover six and 26 updates.
2. Select A, 88 readings and nothing extra. The 44 possibilities span five periods. Add the exact waiting time. The 24 remaining states all have period six. Switch to B with the same sensor and only two states survive, both with period 26.
3. Select C and reset the extra recording to nothing. At 87 readings the next value can be 0 or 6. At 88 it must be 0. Two states still survive. Try D for the other continuation.

## What runs locally

Section 1 displays the saved traces. Section 2 creates all 262,144 states in JavaScript, finds every cycle, and follows the previous visible changes to filter candidates by the requested history. Sections 3 and 4 display the verified population tables. Moving a slider changes the information available to the observer, never the physical rule.

The browser precomputes the update for every possible present triple with the previous triple set to zero. For an arbitrary previous triple, subtract each old digit from the corresponding output digit modulo eight. This works because only the negative previous position in the [equation](../methods.md) depends on the old triple.

From the root run `python guide/build.py` after changing the template or tables. Run `node guide/check.mjs` with Node 20 or newer for the offline search checks and `python -m pytest -q tests` for comparison with the Python model. The template is a build input. Open the generated HTML file for the working experiment.

The printable guide is rendered from docs/start-here.md. Install requirements-guide.txt and run `python -m playwright install chromium`, then `python guide/print_guide.py`. Set CHROMIUM_PATH to use an existing Chromium executable. Fonts and pagination can vary. Check the output before release.
