"""Optional paper rendering. Run from repository root with ReportLab and DejaVu fonts."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
import pandas as pd, numpy as np

for name, f in [("R", "Sans"), ("B", "Sans-Bold"), ("S", "Serif")]:
    pdfmetrics.registerFont(
        TTFont(name, "/usr/share/fonts/truetype/dejavu/DejaVu" + f + ".ttf")
    )
c = canvas.Canvas(
    str(HERE / "Recurrence-and-Observability.pdf"),
    pagesize=(612, 792),
)
c.setTitle("What can an observer establish?")
ink = "#142d3e"
teal = "#00756c"
gray = "#4b6171"
orange = "#b74c25"
blue = "#315bb1"


def text(x, y, s, sz=10, font="R", color=ink, right=False):
    c.setFont(font, sz)
    c.setFillColor(HexColor(color))
    assert pdfmetrics.stringWidth(s, font, sz) < (x - 35 if right else 578 - x), s
    (c.drawRightString if right else c.drawString)(x, 792 - y, s)


def line(x, y, r, b, color="#d6e1e3", lw=0.65):
    c.setLineWidth(lw)
    c.setStrokeColor(HexColor(color))
    c.line(x, 792 - y, r, 792 - b)


def para(y, s, sz=10.6, color=ink):
    for a in simpleSplit(s, "R", sz, 512):
        text(49, y, a, sz, "R", color)
        y += sz * 1.48
    return y


def head(i, lab, title):
    if i > 1:
        c.showPage()
    text(49, 43, "RECURRENCE STUDY     /     " + lab.upper(), 9, "B", teal)
    text(563, 43, "25 DEC 2026", 9, "B", gray, True)
    line(49, 57, 563, 57, teal, 1.2)
    text(49, 99, title, 23, "S")
    line(49, 744, 563, 744)
    text(
        49,
        763,
        "SCOTT A. SUNDY    /    RECURRENCE AND OBSERVABILITY     •     WORKING PAPER     •     V1.0",
        8,
        "B",
        gray,
    )
    text(563, 763, str(i) + "   /   8", 9, "B", teal, True)


def sub(y, s):
    text(49, y, s, 13, "B", teal)


def table(y, rows, cols, h=26):
    for i, row in enumerate(rows):
        if i % 2 == 0:
            c.setFillColor(HexColor("#e9f3f2" if i == 0 else "#f3f6f7"))
            c.rect(48, 792 - y - h, 516, h, fill=1, stroke=0)
        for j, (v, x) in enumerate(zip(row, cols)):
            text(
                x,
                y + h * 0.65,
                v,
                9.0 if not i else 9.6,
                "B" if not i or not j else "R",
                teal if not i else ink,
                j > 0,
            )
        y += h
    return y


c.setAuthor("Scott A. Sundy • AI-assisted research draft")
head(1, "Observer information", "What can an observer establish?")
para(
    131,
    "Two physical cycles can give the same visible history forever. In a small reversible model, an observer could predict the next visible change in every case and still identify the full state in only 1.15% of cases.",
    12,
)
sub(220, "One sensor, two different periods")
para(
    246,
    "Three rotors each have eight angle values. A recorder watches the first rotor and logs a value only when it changes. Each block below shows how long a value lasts. Both rows begin on a change to 1.",
)
colors = ["#00756c", "#3e5974", "#b74c25", "#3e5974"]
for y, tag, spans in [
    (329, "A    /    6 updates", [2, 1, 2, 1]),
    (387, "B    /    26 updates", [5, 8, 5, 8]),
]:
    text(49, y, tag, 10, "B")
    x = 186
    for j, length in enumerate(spans):
        c.setFillColor(HexColor(colors[j]))
        c.rect(x, 792 - y - 11, 14 * length - 1, 30, fill=1, stroke=0)
        text(x + 7 * length - 4, y + 8, str([1, 0, 7, 0][j]), 10, "B", "#ffffff")
        x += 14 * length
para(
    434,
    "The first pattern lasts 2, 1, 2 and 1 updates. The second lasts 5, 8, 5 and 8. Without timestamps both records read 1, 0, 7, 0 and repeat. The preceding gap at the first 1 was one update in A and eight in B.",
    10,
    gray,
)
sub(518, "The criterion")
para(
    545,
    "List every candidate state or law consistent with the accessible record. A quantity is identifiable exactly when it has the same value for every remaining candidate. If two candidates yield the same record and disagree on the quantity, every estimator using that record must fail on at least one.",
)
para(
    637,
    "This is an exact criterion for specified deterministic candidates. A real experiment must also account for uncertainty, unknown apparatus parameters and alternative explanations. These computations do not establish that physical spacetime is discrete.",
    10.2,
    gray,
)
head(2, "Exact enumeration", "What a second sensor adds")
para(
    131,
    "We enumerated all 262,144 pairs of consecutive three-rotor configurations. The comparison uses the same 229,376 states entered when rotor 0 changed. Extra sensors read other rotors at precisely those events. They never supply a timestamp.",
)
sub(216, "Share of event entries uniquely resolved")
table(
    233,
    [
        ["Sites read", "Next value", "Prior gap", "Full period", "Full state"],
        ["First", "100%", "95.81%", "88.23%", "1.15%"],
        ["First two", "100%", "99.88%", "96.74%", "89.86%"],
        ["All three", "100%", "100%", "100%", "100%"],
    ],
    [56, 234, 337, 449, 554],
    28,
)
para(
    370,
    "Next value refers to the next changed value of rotor 0. Prior gap counts underlying updates since its previous change. Full period counts updates for the entire two-slice state to return. Each event entry has equal weight. These are identification fractions, not success rates for guessed answers.",
    9.9,
    gray,
)
sub(463, "When does more history stop helping?")
para(
    489,
    "For one, two and three sensors respectively, the record partitions stabilized at 88, 70 and 4 readings including the current event. With one sensor, 100,570 distinguishable classes remain. Just 2,636 classes have one member.",
)
para(
    562,
    "Among the 9,728 entries preceded by more than one update, a single sensor determined the exact gap in 8,320 cases (85.53%). The other 1,408 were still ambiguous after stabilization. The result is conditional on knowing the update law.",
)
sub(650, "Independent check")
para(
    675,
    "A second implementation traversed 6,736 complete cycles and compared their shortest repeating observation words. It reproduced the class totals, gap counts and unique-state counts. Code and all event-count tables accompany this paper.",
    10,
)
head(3, "Matched instruments", "Which extra bit should we keep?")
para(
    130,
    "Both recorders store the new first angle and one extra bit on every change. One asks whether neighbor 1 is in positions 4 through 7. The other asks whether exactly one neighbor is in that half. For each first angle both answers split the entries equally. We compare the same 72 readings, including the present one.",
)
sub(223, "A better state estimate can give a worse period estimate")
d = pd.read_csv(HERE / "data/protocols.csv").set_index("protocol")
labels = [
    ("site0_plus_gap", "Exact interval"),
    ("high_xor", "Different halves"),
    ("left_high", "Neighbor 1 high"),
    ("right_high", "Neighbor 2 high"),
    ("sorted_neighbors", "Sorted pair"),
    ("sites01", "Full neighbor 1"),
]
rows = [["Extra reading", "Stable by", "State known", "Period known", "Bits left"]]
for key, label in labels:
    r = d.loc[key]
    rows.append(
        [
            label,
            str(int(r.memory)),
            f"{r.exact_state / r.entries:.2%}",
            f"{r.exact_period / r.entries:.2%}",
            f"{r.state_bits_left:.3f}",
        ]
    )
table(241, rows, [55, 246, 350, 465, 553], 24)
para(
    435,
    "The interval row needs 74 readings and is shown at its own stable length. Bits left means average uncertainty about the full state under equal event weights. The matched binary sensors have the same raw storage cost. They differ in which distinctions they retain and how many sensors they access.",
    9.8,
    gray,
)
sub(526, "Why the sorted pair cannot reveal the whole state")
para(
    554,
    "Exchange the two neighbors on both slices. The rule and trigger are unchanged. Any symmetric record therefore keeps each state and its mirror together. A unique state must be its own mirror. There are 8 × 7 center transitions and 8 choices for the shared neighbor value on each slice, giving 3,584 possible singletons out of 229,376 entries.",
)
para(
    658,
    "The sorted pair attains this ceiling of 1/64 and resolves every period. Its 628 groups of four each contain two mirror pairs. The remaining ambiguity therefore extends beyond reflection alone.",
    10,
    gray,
)
head(4, "Time and inference", "When did the change start?")
sub(140, "A detector needs a previous reading")
para(
    168,
    "In a periodic 3 × 3 lattice gas with four particles, compare the nine current site counts with their previous values. Among 9,153 initial states, 4,104 have a current map compatible with either answer about a change. If we keep only changes, 360 starts remain ambiguous. An initial boundary flag restores the full sampled partition, with 54 starts still ambiguous.",
)
sub(285, "Seeing a disturbance depends on where you look")
para(
    312,
    "A separate intervention rotates an opposing pair at one site and preserves the initial density. Across 256 affected starts, an adjacent detector distinguishes the treated and untreated copies one update later. The pulse site itself never distinguishes 120 pairs. Passive observation alone has no effect in this model.",
)
sub(423, "Three meanings of time")
para(
    450,
    "A physical transient ends when the full state enters a cycle. A recurrence period measures the return around that cycle. An observer may also need a history to predict the next event. The reversible rotor needs 88 one-site readings in the worst case, even though every physical state is already on a cycle.",
)
para(
    552,
    "With one irreversible collision site in the lattice gas, 1,025 of 11,224 off-cycle starts repeat a density map before cycle entry. Maximum delays across three sizes are 9, 20 and 15 updates. This addresses the concern about slow transients in Crutchfield and Kaneko without establishing a scaling law.",
)
para(
    659,
    "J. P. Crutchfield and K. Kaneko, Are Attractors Relevant to Turbulence? Physical Review Letters 60, 2715–2718 (1988). DOI 10.1103/PhysRevLett.60.2715. See docs/recurrence-evidence.md for the separate comparison with reconstruction from spatial patterns [2].",
    9.5,
    gray,
)
head(5, "Moving structures", "What changes with speed?")
para(
    132,
    "A useful test accelerates a localized twist with an external force, lets it coast and measures its width and vibration rate. The moving profile receives no prescribed contraction. Both estimates come from the same width trace. They are correlated.",
)
sub(222, "Clock and width ratios relative to rest")
table(
    243,
    [
        ["Rotor scale", "Push", "Width", "Rate", "Reference"],
        ["32", "1.10", "0.59912", "0.59696", "0.60144"],
        ["32", "1.45", "0.44501", "0.43722", "0.45074"],
    ],
    [56, 219, 327, 433, 552],
)
para(
    350,
    "The reference uses the measured speed and the characteristic speed of the smooth wave equation. Three separated structures on a shared grid give periods of 231.20, 135.24 and 231.20 updates. The agreement of opposite directions checks reflection symmetry.",
    10,
    gray,
)
sub(452, "Another timing mechanism exposes the grid")
para(
    480,
    "At scale 16 and speed 0.36180 sites per update, a vibration clock gives a ratio of 0.79298. A sixth-harmonic echo instead gives 0.67799. The virtual receivers and calibrated lengths are idealizations. Increasing the length of the whole grid eightfold leaves the local size-test traces unchanged.",
)
para(
    582,
    "In a separate traveling-profile calculation, scaling wavelengths with object size reduces directional asymmetry to about 0.00248% at scale 1,024. Holding the probe band fixed leaves 5.43%. Which probes are accessible matters as much as the object size.",
)
para(
    678,
    "The wave-like continuum behavior comes from the chosen forces. These calculations retain an update order. They do not derive Lorentz symmetry from recurrence.",
    10,
    gray,
)

head(6, "Distinguishing laws", "Where to point the probe")
para(
    130,
    "Consider two linear scalar networks on a cubic grid. One connects each site to 18 neighbors and the other to 26. For the chosen weights their wave frequencies agree exactly whenever any component of the wave vector is zero. Increasing precision in those planes cannot distinguish them.",
)
sub(226, "The missing information is geometric")
para(
    253,
    "Let A = 4 sin²(ω/2), where ω is frequency in radians per update. Subtracting the two candidate wave laws gives the exact identity",
)
text(
    61,
    312,
    "A₂₆ − A₁₈ = (2K/9) (1 − cos k[1]) (1 − cos k[2]) (1 − cos k[3])",
    13,
    "S",
    teal,
)
para(
    350,
    "All three factors must be nonzero. In a periodic cube of side N, compare modes (2, 2, 1) and (3, 0, 0) in units of 2π/N. Their wavelengths match. Dividing their frequencies removes a common time unit. These predictions use K = 0.16 and L = 32.",
)
table(
    427,
    [["N", "18-link ratio", "26-link ratio", "Gap in ppm"]]
    + [
        [
            str(int(a.N)),
            f"{a.face_ratio:.9f}",
            f"{a.cube_ratio:.9f}",
            f"{a.gap_ppm:.3f}",
        ]
        for a in pd.read_csv(HERE / "data" / "frequencies.csv").itertuples()
        if a.N in (18, 36, 72, 144)
    ],
    [60, 239, 399, 550],
    25,
)
sub(588, "What precision would decide the comparison?")
para(
    615,
    "At N = 36 the predicted separation is 22.746 parts per million of a unit ratio. Equal bounded uncertainty intervals are disjoint for half-widths below 11.37 ppm. This is a two-model design calculation. Bias, uncertain couplings and other candidate models could erase the distinction.",
)
para(
    702,
    "The observable is a frequency ratio in an engineered network. It is not a forecast for vacuum light.",
    9.5,
    gray,
)
head(7, "Physical interpretation", "Is a shared wave speed fatal?")
para(
    130,
    "A common speed can be built into a model. The harder question is whether it follows from a physical mechanism and survives interactions. Different frequencies and different group velocities alone are compatible with relativity.",
)
sub(216, "A controlled two-field comparison")
para(
    242,
    "Two scalar fields share a mass coupling but have independently adjustable gradient terms. For 4,101 sampled directions, transform the frequency and wave vector of each mode to a frame moving at 60% of the reference speed. Evaluate the transformed pair against the same dispersion law.",
)
table(
    320,
    [
        ["Gradient speeds", "Branch 1 error", "Branch 2 error"],
        ["0.400 and 0.400", "2.04 ppm", "2.07 ppm"],
        ["0.400 and 0.404", "0.139%", "1.566%"],
    ],
    [57, 363, 552],
    28,
)
para(
    430,
    "Values are maximum fractional frequency mismatches at scaled wave number 4 and L = 1,024. Matching the speeds was a model choice. Mass mixing alone did not force them together in the tested case. Some other theories allow low-energy convergence through interactions [4].",
    10,
    gray,
)
sub(521, "Why 0.51% is not a target")
para(
    548,
    "The earlier 0.513% came from comparing one corrected lattice wave with a continuum reference at one radian per site. Its wavelength spans about 6.28 sites. That probe still resolves the grid. Changing the wavelength, interaction rule or measured quantity changes the discrepancy.",
)
para(
    641,
    "The earlier test used a scalar model. It predicts no universal threshold, no lattice size in meters and no 0.51% optical signal. A measurable departure from one reference law would not uniquely identify its cause.",
    10.4,
    gray,
)
head(8, "Experimental plan", "Two tests with different claims")
sub(136, "1    Validate the model in an engineered network")
para(
    161,
    "Implement the periodic scalar update in programmable hardware. Blind the analyst to the link rule. Calibrate the gain and timing on axis modes, then measure the two frequencies on page 6. Use reserved three-component modes to check the prediction. Include a same-rule repeat and maps of component variation. If neither candidate fits, reject the pair rather than picking the closer one.",
)
sub(282, "2    Test a physical preferred direction")
para(
    307,
    "Compare two perpendicular resonators against a common oscillator while rotating their axes. Track fractional beat frequency against turntable angle and sidereal time. Record tilt, vibration, temperature and magnetic fields. Swap resonators, use stationary control runs and predefine harmonics before unblinding. For direction reversal, an asymmetric ring with counterpropagating modes offers a separate test [5, 6].",
)
para(
    419,
    "A credible residual would need independent replication. Translating it into a grid constraint first requires a theory coupling photons, material lengths and the reference clock to the same proposed background. No laboratory data were collected here.",
    10,
    gray,
)
sub(508, "References and provenance")
for i, t in enumerate(
    [
        "1   Shalizi & Crutchfield. Computational mechanics and prediction. arXiv:cond-mat/9907176.",
        "2   Crutchfield. Unreconstructible at any radius. Physics Letters A 171, 52–60 (1992).",
        "3   Thampi et al. Isotropic discrete Laplacian operators. arXiv:1202.3299.",
        "4   Anber & Donoghue. The emergence of a universal limiting speed. arXiv:1102.0789.",
        "5   Nagel et al. Direct terrestrial test of Lorentz symmetry. DOI 10.1038/ncomms9174.",
        "6   Baynes et al. Odd-parity asymmetric optical resonator. DOI 10.1103/PhysRevD.84.081101.",
    ]
):
    text(49, 534 + 18 * i, t, 9.2)
para(
    665,
    "Working paper prepared for Scott A. Sundy’s recurrence project with AI-assisted code, analysis and drafting. No peer review or independent laboratory validation is claimed. The release includes derivations, simulation inputs and reproducibility checks.",
    9.6,
    gray,
)
c.save()
