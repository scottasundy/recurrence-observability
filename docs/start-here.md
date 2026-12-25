# Did everything repeat, or just the part you saw?

Imagine walking past a clock with only a minute hand. You go away, come back, and the hand is pointing straight up again. You know the hand has returned to the same position. How many hours went by? Did the clock stop? The hand alone cannot tell you.

That is the starting point of Scott A. Sundy’s three recurrence projects. **Recurrence** means a return. The hard part is saying exactly what returned and what evidence could settle it.

[Back to the project](../README.md) · [Try the offline experiment](../Explore-Recurrence.html) · [Technical paper](../Recurrence-and-Observability.pdf) · [Evidence for each claim](findings.md)

## 1. Three kinds of return

| What came back? | Everyday example | What you can conclude |
|---|---|---|
| A reading | The minute hand points up again. | The instrument shows the same thing. |
| Almost the same arrangement | Two hands come within a hair of their starting marks. | The difference is below the tolerance you chose. |
| The complete state | Every detail needed to compute the next step is restored. | With the same deterministic rule and inputs, the entire future repeats. |

A **state** is the information the rule needs to keep going. A photograph of a ball halfway up a hill might look the same as a photograph of it halfway down. Its direction matters. The complete state in our main experiment includes two consecutive pictures for a similar reason.

What about an eternal universe where every cycle is slightly different? That idea fits *near* returns, or a repeating visible pattern with hidden differences. Exact return of the complete state under an unchanged deterministic rule would force the same next step. Repeat that argument and every later step matches too.

## 2. Try the smallest example on paper

Draw three dials labeled 0, 1 and 2. Each points to one of eight numbers, 0 through 7. The dials influence one another. You can see only dial 0. A computer updates all three together. Your notebook has one rule. Write down a number only when it changes.

![Two physical cycles with different waiting times](../event-cycles.png)

Here is the first cycle in slow motion.

| Computer update | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Visible number | 1 | 1 | 0 | 7 | 7 | 0 |
| Notebook | 1 | — | 0 | 7 | — | 0 |

The second cycle holds 1 for five updates, 0 for eight, 7 for five and 0 for eight. Cross out the repeated numbers. Both notebooks now say **1, 0, 7, 0**. The first full system returns after six updates. The second takes 26. In each case the same four notebook entries repeat forever.

Why can we say *forever*? We checked that the previous and current positions of all three dials returned together. The rule then gives exactly the same future. Anyone with the two notebooks alone could keep reading indefinitely without telling which cycle was which.

**Try the search.** In the offline experiment choose A and 88 readings. With no extra information, 44 states fit, spanning periods of 6, 8, 20, 26 and 34. With exact waiting times, 24 fit. All 24 have period six. You can know the period without knowing which state you are in.

[Check every update](../data/witness-traces.csv) · [See the rule](../methods.md)

## 3. Could change itself be a clock?

Imagine a room with no watch and a dripping tap. You can say “the light came on after the fifth drip.” In that sense you have measured one process against another. If the tap slows, five drips need not represent the same duration as before. If the tap stops, other things in the room can keep changing.

In the particle experiment, an observer at one particular square gets no ticks at all on 232 of 2,061 cycles. An observer who watches the entire board can still see changes. That is a concrete reason to ask which physical process supplies a clock.

### A clock you can make at home

Draw five marks on paper while someone taps a table five times. Ask them to do it again, pausing longer between taps. Both pages have five marks. A second recorder that counts heartbeats between taps can tell the performances apart. A heartbeat also varies, so the new record tells you about the taps relative to a second process.

The experiments show how an ordered record can be built without writing down a time coordinate. They still assume a rule that connects one configuration to the next. Replacing the letter *t* with a count does not explain where that order comes from, why we remember one direction, or whether time exists independently of observers.

## 4. Why knowing when a change began matters

Imagine turning on a camera and seeing a green light. Did it just turn green? A previous image showing red would help. If the last red image was at 10:00 and the first green one at 10:01, you have bracketed a transition. The exact instant and any extra changes inside that minute are still unknown.

We tested this on a board with nine squares and four moving particles. A camera counts particles in each square but cannot see direction. The edges wrap around. Particles leaving one side reappear on the other. Opposing pairs can turn at a collision.

| What the recorder keeps | Starts that still have at least one indistinguishable partner |
|---|---:|
| Every image, starting anywhere | 54 out of 9,153 |
| Only changes, starting anywhere | 360 out of 9,153 |
| Only changes plus one initial yes/no answer to “Did the image just change?” | 54 out of 9,153 |
| Only changes, starting at a confirmed change | 36 out of 8,982 |

The last row changes who is eligible. It excludes 171 starts inside unchanged runs. Comparing only the same 8,982 starts, both recording methods leave the very same 36 ambiguous cases. Knowing you began at a change supplied information.

Why did one initial flag work so well? Here an unchanged image lasts at most two updates. In a run of three identical images, both the second and third might answer “no.” That one answer would no longer distinguish them.

[Original particle experiment](../experiments/hpp/README.md) · [Onset and detector tests](../experiments/hpp/Findings.md)

## 5. Does observing something change it?

Reading the computer’s saved pictures has no effect on the simulated world. We also tried a detector that gives a pair of particles a physical turn. This is an intervention. We kept an untouched copy and compared the two futures.

The turn changed 256 starting arrangements without changing any immediate particle counts. One step later a neighboring square detected the difference in all 256 cases. At the square where we acted, 120 of those differences were invisible forever to a particle counter at that square. A sensor that measured directions could see the turn immediately.

**What you change and what you can detect are separate questions.** The experiment measures one specified interaction. It says nothing about thoughts changing matter. For a real instrument we would need to describe exactly how it exchanges energy or momentum with its surroundings.

### Why keep an untouched copy?

If you saw only the treated board, you could watch the particles move but would not know what they would have done without the turn. A simulation lets us start two copies in precisely the same state. We change one detail in one copy. Any later difference between the copies follows from that intervention. That is stronger evidence about cause than simply noticing that one event followed another.

[Recorded effects of the pulse](../experiments/hpp/results.txt) · [Detection delays](../experiments/hpp/followup-results.txt)

## 6. How much can a perfect observer know?

Go back to the three dials. Each of six positions across two pictures has eight possibilities. That gives 8⁶ = 262,144 complete states. Our recorder wakes when dial 0 changes. Of the eight possible new values, seven differ from the old one. That leaves 229,376 eligible states. We give each one equal weight.

Think of every eligible state as a card. Cross out any card that disagrees with your notebook. Then ask a question.

- **What number comes next?** Look at the next changed number on every surviving card.
- **How long is the cycle?** Look at the number of updates before each complete state returns.
- **Which card is mine?** Check whether exactly one card survives.

If every surviving card gives the same answer, you can be certain about that question. If they disagree, the available record cannot settle it.

With 87 readings from one dial, eight possible starts still have conflicting next numbers. Two have [identical 87-number histories](../data/memory_witness.csv), but one gives 0 next and the other gives 6. At 88 readings, every next number is certain. Only 2,636 of the 229,376 starts have a unique full state. That is about 1.15%.

This does not mean the observer knows 1.15% of reality. It counts the fraction of starts for which **every last detail** is pinned down. A best guess at the whole state succeeds about 43.85% of the time under this sampling rule. Guessing and being certain are different.

## 7. The one-bit surprise

One bit is a yes-or-no answer. Give two observers the same 72 changes of dial 0. Each gets one extra answer per change. For both questions, yes and no occur equally often across the starting states.

| Question asked at every change | Can identify the full state | Can identify the period |
|---|---:|---:|
| Are the two neighbors in different halves of their dials? | 1.31% | 97.73% |
| Is dial 1 in positions 4 to 7? | 88.69% | 95.14% |

Which is better? It depends on what you want to know. The first question identifies the cycle length more often. The second identifies the complete state far more often.

Imagine swapping the two neighboring dials. The first observer cannot tell that they were switched. Neither can any instrument that measures only dial 0, even with perfect timestamps. The second observer knows which dial is which.

For the swap to leave the complete state unchanged, the neighbors must have matched in both pictures. They match in one out of eight arrangements per picture. Across the two pictures that gives 1 in 64. This is why even a recorder that sees both neighbor values but discards their names can identify at most **1.5625%** of the labeled states. It actually reaches that limit here and identifies every period.

[See the matched comparison](sensors.md) · [Check the proof](../theory.md)

## 8. Why a repeated image can be misleading

Imagine a ball rolling down a spiral track before it reaches a circular groove. A camera looking from one side might see it pass the same marker repeatedly before it ever settles into the groove. The opening stretch before a repeating cycle is called a **transient**.

The original particle rule can be run backward. Every arrangement in this finite model is already on a cycle. We changed the collision rule at one square so two different incoming arrangements could produce the same outgoing one. Now some starts take a while to enter a cycle.

Across three board sizes, 11,224 starts had an opening stretch. In 1,025 of those, an image repeated before the complete system entered its cycle. The longest opening stretches were 9, 20 and 15 updates. There is no clear trend with board size.

James Crutchfield’s work asks what can be reconstructed from observations. His work with Kunihiko Kaneko also raises the problem of systems that take exceptionally long to settle. Our tests separate **how long the system takes to settle** from **how long the observer takes to learn**. The dials need zero settling time, yet one observer may need 88 readings.

[Comparison with the two papers and related sources](recurrence-evidence.md) · [Counts by board size](../data/transient.csv)

## 9. Can moving clocks slow down on their own?

We used separate simulations for this question. The three little dials do not turn into a universe simply by adding more of them.

1. **A signal clock.** Imagine a pulse bouncing between mirrors in a moving train. A pulse crossing the train follows a diagonal path as seen from the ground. At 80% of the assumed signal speed, the crosswise clock runs at 60% of its resting rate. A lengthwise clock with unchanged ground-measured spacing gives 36%. The disagreement tells us that the geometry of the clock matters.
2. **An object held together by forces.** We pushed a localized twist in a chain of linked rotors. After the push, we measured its width and how fast its width vibrated. In one run the width was 59.91% of its resting value and the vibration rate was 59.70%. The relativistic comparison predicted 60.14% for each. We compared with that prediction after measuring the motion. The chosen forces already favor wave behavior at large scales.
3. **A second clock.** In another run an internal vibration ran at 79.30% of its resting rate. A clock based on returning signals at a higher frequency gave 67.80%. The disagreement would let a sufficiently equipped observer tell the clocks apart.

Matching one prediction is encouraging, but a full theory must explain how different clocks, rulers and signals agree for observers moving relative to one another. These simulations have a preferred grid. They do not establish a preferred grid in nature.

[Geometry](../experiments/hpp/Findings.md) · [Bound fields](../experiments/binding/README.md) · [Moving rotors](../experiments/motion/README.md) · [Signal tests](../experiments/signals/README.md)

## 10. Could the grid be too fine to see?

Think about a photograph on a screen. Making the screen wider does not make its pixels smaller. A smooth circle looks smoother when more pixels span the circle. A magnifier can still reveal individual pixels.

Enlarging our simulated box eightfold left the measured local traces unchanged over the test window. Changing how many grid sites spanned the structure and which wavelengths the observer could use mattered far more. At one large scale, a directional difference was about 0.00248% with signals scaled to the object. Keeping a fixed probe band left about 5.43%.

The much-discussed **0.51%** came from a different experiment with a wave spanning about 6.28 grid sites. It belongs to that wave and that rule. It gives no threshold for a laboratory search for a real grid. The idea of an atom spanning trillions of sites remains speculation.

An instrument can also miss a difference because it looks in the wrong direction. Two simulated networks give exactly the same frequencies for waves confined to any coordinate plane. A wave pointing along all three dimensions can separate them. One proposed test would hide the wiring and ask an experimenter to identify the network. That would test the method. Testing real space would additionally require predictions for light, material rulers and clocks, calibration and independent replication.

[Scale tests](../experiments/scale/README.md) · [Three-dimensional work](../experiments/lattice/README.md) · [Proposed tests in the paper](../Recurrence-and-Observability.pdf)

## 11. What can we say about the universe?

A finite set of possible states and an unchanging deterministic rule guarantee eventual repetition. Keep visiting states and eventually you must run out of new ones. If every step can also be reversed, the starting state itself lies on a cycle. The universe has not been shown to meet those conditions.

For a different example, picture two hands on separate clocks turning at one and √2 revolutions per minute. The first hand returns to its mark at whole minutes. The second never lands exactly on its mark at any positive whole minute, because no positive integer times √2 is an integer. Both can get arbitrarily close together to their starting marks. An imperfect camera may report a return.

The framework also explores possible cosmic futures. A number describing where we are in a chosen model of expansion is not a percentage of the universe’s lifetime. Even repeated expansion and contraction would not show that the internal contents returned. A prediction about cosmic recurrence needs a law for what happens across cycles and evidence that the law applies.

One last difficulty involves memory. If an entire world returned exactly, every notebook and every memory inside it would also return to its earlier state. A surviving tally of earlier laps would itself be a difference. An observer might infer a period from a known rule while having no record of how many identical laps have elapsed.

**The strongest result here is about the limits of evidence.** Once you know what an instrument records, you can sometimes prove exactly which questions it can settle and which ones it cannot.

[How the three projects connect](projects.md) · [Numbers and limitations](findings.md) · [Ways to challenge the findings](replication-plan.md)
