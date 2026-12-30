# Risk rating: likelihood x severity, actual vs perceived

Read this when filling the Assessment. The default matrix is the one on the DD 2977 deliberate risk assessment worksheet, a DoD form used across the services (copied from a screenshot the user supplied; check it against the current form). It lives in `scripts/build_slide.py`; print it with `python3 scripts/build_slide.py --print-matrix`. Keeping it in one place means the slide, script and memo cannot quote different ratings.

**Ask which scale the command uses before you rate anything.** The Navy runs two, and they are not interchangeable (see "The Navy scale" below).

## The matrix

Rows are probability (likelihood), columns are severity. EH = Extremely High, H = High, M = Medium, L = Low.

| Probability | I Catastrophic | II Critical | III Moderate | IV Negligible |
|---|---|---|---|---|
| A Frequent | EH | EH | H | M |
| B Likely | EH | H | M | L |
| C Occasional | H | H | M | L |
| D Seldom | H | M | L | L |
| E Unlikely | M | L | L | L |

Take the rating from the table, never from feel, and never from memory: a plausible-looking but wrong cell (for example Occasional x Critical is High, not Medium) is easy to write from memory and has happened. If you cannot run the script, copy the cell from the table above.

## Choosing the inputs

**Probability** (expected frequency):
- Frequent: continuous, regular, or inevitable occurrences
- Likely: several or numerous occurrences
- Occasional: sporadic or intermittent occurrences
- Seldom: infrequent occurrences
- Unlikely: possible occurrences but improbable

State the period it applies to (the exercise, the deployment, the decision window), given the mitigations actually in place. "Unlikely" over two weeks is not "unlikely" over a year.

**Severity** (expected consequence). The worksheet defines it in terms of people, equipment, and the two things every brief rates, mission and unit readiness:
- Catastrophic: death, unacceptable loss or damage, mission failure, or unit readiness eliminated
- Critical: severe injury, illness, loss, or damage; significantly degraded unit readiness or mission capability
- Moderate: minor injury, illness, loss, or damage; somewhat degraded unit readiness or mission capability
- Negligible: minimal injury, loss, or damage; little or no impact to unit readiness or mission capability

For the **Mission** row use the mission-capability wording; for the **Force readiness** row use the unit-readiness wording. Rate the outcome that is plausible, not the most dramatic one; cover the dramatic one as "worst plausible" under Anticipated developments.

**Unknown input.** If probability or severity cannot be judged, enter `unknown`. The rating becomes "Not yet assessable", and the reason belongs on the Unknown variables list. Do not guess to fill the cell.

**Confidence** is separate from the rating: how sure you are of the two inputs (Low / Medium / High). A Low rating with Low confidence is a different message from a Low rating with High confidence; say which. Note that "Moderate" is a severity name and "Medium" is a risk rating name; keep them distinct in speech and on paper.

## Actual vs perceived

- **Actual**: what the evidence supports (matrix output).
- **Perceived**: how concerned the relevant people are. Name who (command, troops, families, host nation, media) and the basis (what they have seen or heard). Rate Low / Medium / High.
- **Gap**: perceived above actual means rumor, morale and decision pressure are the problem and a communication task follows; perceived below actual means complacency and a reminder task follows. The slide builder prints "above actual" or "below actual" automatically.
- Perceived risk is itself a mission and readiness risk (a worried force or host nation changes behavior). Say so when the gap is large, but do not raise the actual rating because of it.

## Mitigation and residual risk

For each row list mitigations and mark each **in place** or **proposed**, then give the residual rating assuming proposed items are adopted. Show the commander both ("Medium now; Low if recommendations 1 to 4 are adopted"), because the decision is whether to adopt them.

## The Navy scale

Navy risk management is governed by **OPNAVINST 3058.1, Navy Risk Control System**, which **cancelled OPNAVINST 3500.39** and with it the ORM manager and periodic training requirements — risk management is now treated as a day-to-day, all-hands activity rather than a program with appointed managers. The *Department of the Navy Risk Management Guide* (2026) is the public compendium that augments it.

**Three levels of risk management**, and a brief should say which one it represents:

| Level | When | Method |
|---|---|---|
| **In-depth** | Time is not limiting and accuracy is crucial to the mission | Thorough analysis, testing, long-term tracking |
| **Deliberate** | Ample time to plan; the usual level for a decision brief | The five steps below, best done as a group |
| **Time critical** | At or during execution, little or no time to plan | The ABCD model: Assess, Balance, Communicate, Do and Debrief |

**The five steps of deliberate risk management:** identify hazards; assess hazards; make risk decisions; implement controls; supervise and evaluate. A decision brief is normally the "make risk decisions" step presented to the person who owns the decision — say so, and say which controls are already implemented.

**Two rating scales.** Ask which one the command expects, and use that one throughout:

| Scale | Shape | Output | Where it comes from |
|---|---|---|---|
| Deliberate risk assessment worksheet (the default here) | Probability A to E x severity I to IV | Extremely High / High / Medium / Low | DD 2977 |
| **Risk assessment code (RAC)** | Hazard severity I to IV x mishap probability A to D | RAC 1 Critical, 2 Serious, 3 Moderate, 4 Minor, 5 Negligible | DoDI 6055.01, reproduced in the DON Risk Management Guide Table 1; the scale OPNAV M-5100.23 Ch. 12 uses for hazard abatement |

The two share the severity names but **not the probability scale** (five levels against four), so do not translate a rating from one into the other cell by cell. If the command wants a RAC, compute it from the RAC matrix:

| Severity \ Probability | A Likely to occur immediately | B Probably will occur in time | C Possibly will occur in time | D Unlikely to occur |
|---|---|---|---|---|
| **I** Death, permanent total disability, or loss of a facility or asset | 1 Critical | 1 Critical | 2 Serious | 4 Minor |
| **II** Permanent partial disability or major property damage | 1 Critical | 2 Serious | 3 Moderate | 4 Minor |
| **III** Lost workday or compensable injury, or minor property damage | 2 Serious | 3 Moderate | 4 Minor | 5 Negligible |
| **IV** First aid or minor treatment, minimal threat, or a violation of a standard | 4 Minor | 4 Minor | 5 Negligible | 5 Negligible |

To put RACs on the slide, pass the RAC matrix with `--matrix assets/navy-rac-matrix.json` (see below) and write the RAC wording in the script and letter: "RAC 2 (Serious)". The slide's colors only know four names, so RAC 4 and RAC 5 share a color; the words carry the distinction.

**A health hazard is different again.** An occupational exposure is rated by the IHFOM exposure effect rating and health risk rating, not by either scale above — see the `exposure-assessment-navy` and `ih-site-visit-navy` skills. If a brief covers an occupational exposure, carry the health risk rating as its own row and say which scale it is on, rather than converting it into a RAC.

## Using a different matrix

If the unit uses a different matrix, save it as JSON with the same shape as the default and pass `--matrix`:

```json
{
  "severity":   ["Catastrophic", "Critical", "Moderate", "Negligible"],
  "likelihood": ["Frequent", "Likely", "Occasional", "Seldom", "Unlikely"],
  "ratings": [["Extremely High", "Extremely High", "High", "Medium"], ...]
}
```

`ratings` has one row per likelihood (in order) and one column per severity (in order). Rating names must be among Low, Medium, High, Extremely High to get colors. If the unit uses different names, map them to these four in the file and keep the unit's wording in the memo and script.
