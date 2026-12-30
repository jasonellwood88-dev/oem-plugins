# Format templates

Render each format from the SBAR core (see SKILL.md Step 2). Bracketed text is a placeholder or a stage direction. Keep ratings, unknowns and the decision identical across formats.

## 1. Spoken script (SBAR order)

Header (not spoken): `[DTG] | [handling marking per local policy] | [briefer] | [audience] | [time] | Cleared by: [ ]`
First spoken line carries the full as-of stamp in words ("as of zero nine two one one eight Zulu, December twenty twenty-six").

```
SITUATION. BLUF: as of [DTG], [one-sentence situation]. I assess [mission risk]
and [force readiness risk]. I recommend [recommendation], and I need [decision]
by [time]. What we know: [2-4 confirmed facts, each with source and date].

BACKGROUND. [Only what the commander needs to interpret the facts: how the hazard
or event works, trend, and the exercise or mission context.]

ASSESSMENT.
Mission: actual risk is [rating], because it is [likelihood] that [event] and the
effect would be [severity]. [Confidence.] Perceived risk is [level] among [who];
that is [above/below] the actual risk, [one line on why].
Force readiness: actual risk is [rating], because [likelihood] and [severity].
Perceived risk is [level] among [who].
Already in place: [mitigations]. Proposed: [mitigations]. With these, residual
risk is [rating].
What we expect next: most likely [x]; worst plausible [y]; best plausible [z].
I will know which by watching [indicator].
What we don't yet know: [unknown 1], which moves [rating]; [unknown 2], which moves [rating]; [unknown 3], which moves [rating or decision].

RECOMMENDATION. [N] actions. One, [action, owner]. Two, [action, owner]. Three, [...].
I recommend [HPCON/FPCON] [level]; we are currently at [level or unknown]. That fits
because [descriptor words and facts]. I would raise it to [next level] if [trigger],
and lower it to [level] if [trigger]. At [level] the measures are [short list].
I will re-brief you if [triggers]. These ratings are my judgment applied to a
risk matrix, not calculated probabilities, and [current guidance from X]
overrides my recommendations.
Decision requested: [exact ask].
```

Spoken-delivery rules, each with its reason:
- Lead with the answer; a commander who is interrupted at minute one should already have the decision.
- One idea per sentence, and say numbers as you would speak them ("eight of thirteen"), because listeners cannot re-read.
- Say "I don't know yet" plainly and then say what is being done to find out; over-confidence is what costs trust.
- Say actual and perceived risk in separate sentences so the commander hears the gap.
- Spell out acronyms the audience does not use daily.

## 2. One slide (.pptx, built by script)

Deliver a `.pptx` file. Fill `core.json` from the core and run `scripts/build_slide.py core.json brief.pptx` (`--example` prints the JSON shape). The slide lays out as:

| Zone | Content |
|---|---|
| Header bar | Title; DTG and handling marking placeholder |
| BLUF banner | The BLUF |
| Left column | S Situation, B Background |
| Center | A Assessment table: one row per risk (Mission and Force readiness required, up to four), with Actual (likelihood x severity, rating), Perceived (level, who, above/below actual), and Mitigation then residual |
| Right column | R Recommendation (numbered), the recommended protection condition (level, current level, one-line rationale; optional), and the Decision requested |
| Bottom strip | Unknown variables, Anticipated developments, Triggers to re-brief |
| Footer | Cleared-by and verify placeholders; optional speaker notes carry the script |

Template: the zones are drawn inside whatever template is used (default `assets/slide-template.pptx`), scaled to its slide size and to `--margins`; theme fonts and colors carry through, and the Low/Medium/High/Extremely High rating colors never change. To adopt an organization's template, replace the asset or pass `--template`; see `assets/README.md`.

Rules: color shows rating only and is always paired with the rating word, so it survives a grayscale print; no paragraphs; every cell short enough to read from the back of a room. Check the output for text fit; the builder warns on likely overflow but is an estimate, so view the slide before presenting.

## 3. SBAR written brief (standard naval letter, built as .docx)

Default: deliver a Word file, not text. Build it with the `docx` skill from the same core.

> **State of this section.** The structure below is the standard naval letter as commonly used, and it is what the skill renders. The page geometry (margins, the exact placement of the SSIC block, line spacing, how far the signature sits below the text) has **not** been verified against SECNAV M-5216.5 for this skill: the manual is published but the three hosts tried would not serve it to an automated fetch. Tell the user to check the output against the current manual, and say that you did. If the user supplies the manual or a command letter template, this section and a renderer can be finished properly.

Elements, in order:
- **Letterhead**: DEPARTMENT OF THE NAVY, the command name and address. Bracketed placeholders unless supplied.
- **Sender's symbols block**, upper right below the letterhead: the standard subject identification code (SSIC), the originator's code, the serial if one is assigned, and the date. Bracketed placeholders unless supplied.
- **From:** the command or officer sending it. **To:** the addressee. **Via:** each intermediate addressee, numbered (1), (2) when there is more than one. Omit Via entirely when there is none.
- **Subj:** the subject in ALL CAPITALS, as short as it can be and still say what the letter is about.
- **Ref:** references lettered (a), (b), (c), each on its own line.
- **Encl:** enclosures numbered (1), (2), each on its own line. Omit either line when there is none.
- **Body**, numbered paragraphs: `1.`, then subparagraphs `a.`, then `(1)`, then `(a)`. A paragraph that is subdivided needs at least two subparagraphs — never a lone "a." without "b.". Single-spaced, with a blank line between paragraphs. No tables in the body: carry the risk rows as subparagraphs.
- **Point of contact** as the last numbered paragraph.
- **Signature block**, below the text on the right. Bracketed placeholder unless supplied.
- **Copy to:** block at the bottom left, where there are copy addressees.
- Later pages carry the **Subj:** continuation line and the page number.

Handling and classification markings are applied in Word per local policy, never generated here.

`scripts/build_memo.py` builds an **Army AR 25-50 memorandum** (office symbol and date, MEMORANDUM FOR, SUBJECT, numbered paragraphs, signature block) into `assets/AR25-50-memo-template.dotx`. It is kept for a user who needs that format, or who passes a template of their own with `--template`. It is not the Navy path: do not use it for Navy correspondence.

SBAR mapping (paragraph lead-ins in bold), numbered as a naval letter:

```
1. Situation. BLUF: [assessment, recommendation, decision requested]. Confirmed: [facts, source, as-of DTG].
2. Background. [One or two sentences of context.]
3. Assessment.
   a. Mission. [Likelihood x severity = rating; confidence; perceived (who); mitigations in place / proposed; residual.]
   b. Force readiness. [Same fields.]
   c. Anticipated developments. [Most likely; worst plausible; best plausible; indicators.]
   d. Unknown variables. [Each moves a rating; who resolves it; by when.]
4. Recommendation.
   a. [Action, owner, timing.]
   b. [Action, owner, timing.]
   c. Recommended HPCON [level] (current: [level]). Why: [descriptor words, source]. Raise to [level] if [trigger]; lower to [level] if [trigger]. Measures: [official / proposed].
   d. Decision requested: [exact ask, decision-by time].
5. Items to verify. [One line naming each item.]
6. POC. The point of contact for this letter is [Rank Last, First] at [phone or email].
```

Rules specific to this skill: the matrix word for severity (Moderate) and risk (Medium) stay distinct; ratings stay on one scale throughout (worksheet or RAC, never both); handling and classification markings are placed in Word per local policy, not generated; letterhead, SSIC, serial and signature fields stay as bracketed placeholders until the user supplies them. Length: about 400 words, cap 450. Shrink Background to one or two sentences first (keep every SBAR paragraph), then perceived-risk detail, then secondary actions. Keep a one-line verify list that names the items.

If the command prescribes a different format, use its template or map these fields into it by hand; do not invent a format that conflicts with local policy. A command's own letter template beats anything reconstructed here.

## 4. Likely-questions block

Five questions, 15-second answers, in the commander's likely order of concern. Always include: the hardest "why proceed / why not wait" question, a "what is the worst case" question, and a "what do you need from me" question. Answers state ratings and unknowns the same way the brief does.
