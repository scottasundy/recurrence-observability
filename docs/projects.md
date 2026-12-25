# One question across three projects

## 1. What repeats?

[Recurrence Dynamics](https://github.com/scottasundy/recurrence-dynamics-study/tree/2ce582bf7c7185a319f4daba7e7e8551db90d669) starts with the complete motion and asks what a camera can recover. Its simplest board has four particles. A particle can travel north, south, east or west. Counting how many are in a square hides their directions.

In the 3 × 3 example, 9,153 possible starts produce 495 different first images. Keep watching and you can distinguish 9,126 different streams of images. Of those streams, 9,099 fit just one starting state and 27 fit two. Check the arithmetic yourself. Counting streams gives 9,099 + 27 = 9,126. Counting physical states gives 9,099 + 2 × 27 = 9,153.

Those 27 pairs correspond to nine pairs of three-step cycles, seen at three possible points in each cycle. The two members run with different microscopic directions. Even perfect observation of counts can hide their difference. In this example seeing counts preserves cycle lengths. That last result need not survive a different recorder.

## 2. What would it mean for the world?

[Recurrence Framework](https://github.com/scottasundy/recurrence-framework/tree/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3) extends this logic to larger examples, continuous motion, quantum systems and cosmic models. The following examples are taken from its [original results](https://github.com/scottasundy/recurrence-framework/blob/c2a66aac983facc7ff1eb85d03fb58bc0e0d36e3/docs/results.md). They are context for the companion, outside its local test suite.

| Earlier finding | How to read it |
|---|---|
| On the 3 × 3 board, three carefully placed sensors reading exact directional occupancy suffice in four pictures. Five sensors measuring local momentum suffice in seven. | What a sensor measures can matter as much as how many sensors there are. The minimum applies to the tested fixed layouts. |
| A 4 × 4 sector has 94,336 states and 19,448 cycles. Four density images determine period in that sector. | Knowing how long a cycle lasts can be easier than knowing where you are in it. |
| One 5 × 5 example has period 9,705, made of factors 5 and 1,941. | A cycle length belongs to a particular trajectory. That example has 14 particles. The new transient study keeps only four. |
| Two revolving hands with speeds 1 and √2 come very close but never return together exactly. | Finite precision can turn a near miss into an apparent match. |
| In a closed quantum system with finitely many occupied energies, relative phases matter. | Picture several clock hands. Returning close to alignment is a different demand from exact alignment. A finite number of components does not force a finite number of possible phase settings. |
| The reference cosmic coordinate is labeled M3 with Φ = 0.7376. | This labels a particular model of expansion. It does not say that 73.76% of cosmic history has passed or predict the next cycle. |
| The framework considers several possible long-term futures. | Predictions conditional on a chosen future depend on assumptions about the future. The unrestricted range from 0 to 1 for recurrence probability expresses missing constraints. It is not a measured probability or a 50/50 estimate. |

## 3. What could somebody inside the model know?

[Recurrence and Observability](../README.md) changes the recorder while leaving the same physical histories in place. In the original board experiment, some identical records leave the period unchanged. In the dial experiment, one identical record spans **five different periods**. This is why the companion treats learning a period and recovering a state as separate tasks.

Every claim needs four pieces of information.

1. Which worlds or starting states are allowed?
2. Exactly what can the instrument record, and when?
3. What question must the record answer?
4. Can two allowed cases produce the same record and disagree on that answer?

A yes to question four gives a concrete reason why certainty fails. A no, proved for every allowed pair, gives a guarantee within the model. Trying a few examples cannot substitute for that proof.

[Walk through the experiments](start-here.md) · [How the studies relate to prior research](recurrence-evidence.md) · [Validation scope](../RELEASE.md)
