# command-risk-brief-navy

Builds a decision or risk brief for a commander or senior leader about a specific threat, event or plan. One SBAR core (Situation, Background, Assessment, Recommendation) is rendered as any of: a timed spoken script, a one-slide `.pptx`, or a BLUF standard naval letter (`.docx`).

**For:** briefing a CO, XO, MTF or installation commander, or director on an outbreak, hazard, incident, exercise or go/no-go.

## What it does
- Rates risk to the mission and to force readiness by likelihood x severity, with actual and perceived risk rated separately.
- Recommends an HPCON or FPCON level with triggers.
- Lists unknowns, likely questions and a verify list.
- Uses bracketed placeholders for facts you haven't given it.

## Try these prompts
- "3-minute brief for the MTF commander on a norovirus cluster in the barracks."
- "One-slider on whether to proceed with the field exercise given the flu cluster."
- "BLUF letter recommending an HPCON level for the measles exposure."

## Requirements
- Python with `python-pptx` for the slide script, and `lxml` for the Army memo script. The spoken script and the naval letter need neither.
- Risk is rated on whichever scale the command uses: the deliberate risk assessment worksheet (Extremely High to Low) or the risk assessment code (RAC 1 to 5, `assets/navy-rac-matrix.json`). Risk management follows OPNAVINST 3058.1, which cancelled OPNAVINST 3500.39.
- The written brief is a standard naval letter per SECNAV M-5216.5, built with the `docx` skill. **The letter structure is there; the page geometry is not verified** — the manual would not serve to an automated fetch, so check the output against the current manual. `scripts/build_memo.py` still renders the Army AR 25-50 memorandum and is kept only for a user who needs that format.

## Not for
Routine status updates, press or public messaging (use `cerc-crisis-communicator`), operation orders, staff studies or data analysis.

## Limits
- Ratings are judgment applied to a matrix, not calculated probabilities. Your unit's own matrix and current directives override this.
- Never put classified or controlled information in it. Handling markings and clearance are left as placeholders for you.
- Verify every fact and any general domain knowledge before briefing.

## Credit
Navy version, adapted from the Army original by [A-Napodano](https://github.com/A-Napodano/oem-plugins). The Army memorandum renderer (`build_memo.py`) is kept as the original author wrote it and is clearly marked as not the Navy path.

## Feedback wanted
- Does the output match how your command wants to be briefed? What would you change?
- Is the risk matrix and HPCON/FPCON logic sound for your setting?
- Did the slide and the letter render cleanly in your Office version, and does the letter match SECNAV M-5216.5?
- Is anything missing or too long for the time given?
