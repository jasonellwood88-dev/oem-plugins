---
name: oem-clinical-evaluation
description: >
  Structure an occupational medicine evaluation of one worker: a first injury or illness visit (history,
  red flags, diagnosis wording, initial treatment, work status), a work-relatedness (causation) opinion, an
  independent medical examination (IME) or consultation, fitness for duty, return to work, and work
  disability prevention. Built on summaries of ACOEM practice guidelines. Trigger on "new work injury,"
  "first visit," "is this work-related," "causation opinion," "IME," "MMI," "impairment rating,"
  "apportionment," "aggravation," "fitness for duty," "return to work," "work restrictions," "modified
  duty," "light duty," "delayed recovery," "symptom magnification," "malingering," "Waddell," "workers'
  comp," occupational asthma, dermatitis or hearing loss in one worker, or a request to write up an
  examinee or claimant. Not for workplace surveys (ih-site-visit-navy), sampling (exposure-assessment-navy), or
  finding the OSHA standard and surveillance requirements for a hazard (osha-standard-referencer-navy).
---

# OEM Clinical Evaluation

Helps an occupational medicine physician reason through and document an evaluation of **one worker**: what to ask, examine and start at the first visit, whether a condition is work-related, what an IME should answer, whether the worker can do the job, and how to keep them at or get them back to work. It is a drafting and reasoning aid. The examining physician forms and signs every opinion.

The method follows ACOEM practice guidelines, summarized in this skill's reference files in our own words. The guidelines themselves, and the law of the controlling jurisdiction, govern. Paths below are relative to this skill's folder.

## Files in this skill

- `references/initial-visit.md`: the first injury or illness visit: red flags, diagnostic labels, symptom, job and exposure history, early disability risk, exam, work limits, what the employer gets, recordability, minimum note content. Read for any new injury or illness.
- `references/condition-criteria.md`: history and work-relatedness criteria for hearing loss, asthma, contact dermatitis, abnormal liver tests, hernia, cardiovascular, stress-related and eye complaints. Read when one of these is in question, at a first visit or in a causation opinion.
- `references/initial-treatment.md`: urgent referrals, setting expectations, activity, medication principles, therapy in short blocks, stalled recovery, telehealth and home health. Read for early treatment, or to judge whether early care was appropriate.
- `references/causation-method.md`: medical vs legal causation, general vs specific causation, combined vs competing causes, provisional vs definitive analysis, the six-step work-relatedness method, weighing the epidemiology, aggravation vs recurrence. Read for any causation or apportionment question.
- `references/ime-practice.md`: consultation vs IME, independence and dual agency, qualifications, history, exam and record-review checklists, video surveillance, required report elements, MMI, impairment, apportionment, prognosis. Read for any IME or consultation.
- `references/atypical-presentations.md`: coherence analysis (the "seven C's"), the gradient from medical disorder to malingering, symptom amplification, somatization, malingering indicators, response-bias testing. Read when the presentation is atypical, inconsistent or out of proportion.
- `references/work-disability.md`: impairment vs disability, risk factors, the general approach, restriction framing, return-to-work goals, ACOEM's graded recommendations (screening, education, exercise, CBT, case management, workplace interventions, vocational rehabilitation), passive treatments, audit targets. Read for fitness-for-duty, return-to-work and delayed recovery.
- `assets/evaluation-report-template.md`: report skeleton for an IME, consultation or causation opinion.
- `assets/causation-worksheet.md`: one-page worksheet for the six-step analysis.

## Rules that do not bend

1. **No identifiable patient information.** Work from de-identified facts (age band, job, dates relative to injury). If the user pastes names, record numbers, SSNs or dates of birth, tell them to remove them and do not repeat them. Never save examinee details into this repository or any shared location.
2. **The physician decides.** Offer structure, questions, the evidence and a draft. State each opinion as the examiner's to confirm. Never present a conclusion as settled when key records or exposure data are missing: call it **provisional** and list what would make it definitive.
3. **Medical causation is not legal causation.** Give the medical probability on its own. Use legal terms ("more likely than not," "aggravation," "acceleration," "substantial contributing factor," "apportionment") only as the controlling jurisdiction defines them, and ask the user which one applies.
4. **No impairment ratings from memory.** Ratings must use the rating system and edition the jurisdiction requires (often not the latest AMA Guides edition, or a state schedule). Do not reproduce rating tables. Lay out the inputs and show the calculation steps the user performs from their own copy.
5. **Never label malingering from a screen.** Non-organic signs (for example, Waddell signs) screen for distress; they do not prove malingering. Keep observations factual, consider the full gradient in `references/atypical-presentations.md`, and recommend formal response-bias testing by a psychologist when it matters.
6. **Facts, then opinions.** Every output separates what was reported, what was observed, what records show, and what the examiner concludes. Cite the record for each fact used in an opinion.
7. **Exposure numbers come from the user.** Do not supply exposure limits or measurements from memory. Hand off to `exposure-assessment-navy` or `osha-standard-referencer-navy` when they are needed.

## Step 0: Frame the evaluation (always first)

Settle these before any analysis. Infer what you can and ask only for the rest.

- **Type of evaluation**: first visit for a new injury or illness; causation opinion; IME; consultation; fitness-for-duty; return-to-work or work restrictions; delayed-recovery review; MMI or impairment; or a combination.
- **The examiner's role**: treating physician, consultant, or independent examiner. If the user is treating *and* asked to give an independent opinion (dual agency), flag the conflict and suggest an independent examiner. See `references/ime-practice.md`.
- **Requester and the exact questions** to be answered. An IME answers the referral questions; list them verbatim and number them.
- **Jurisdiction and system**: state workers' compensation, federal civilian (FECA), longshore or maritime (Jones Act), railroad (FELA), military (line-of-duty, limited duty, medical board), disability insurance, or employer fitness-for-duty program. Each has its own causation standard, MMI definition and rating method.
- **Population**: civilian employee (ADA and EEOC rules apply to medical inquiries and restrictions) or uniformed service member (service fitness standards apply; use the service overlay in `osha-standard-referencer-navy` if installed).

## First-visit path (new injury or illness)

For a treating clinician seeing a new case, use this shorter path in place of Steps 1-5. It needs no referral questions, and only the jurisdiction facts that affect reporting.

1. **Safety first.** Check red flags and urgent surgical or eye conditions (`references/initial-visit.md` section 1, `references/initial-treatment.md` section 1). If any is present or cannot be excluded, say so at the top and stop there until it is dealt with.
2. **History and exam** from `references/initial-visit.md`, plus `references/condition-criteria.md` where it applies. Ask only for what is missing and would change the plan.
3. **Diagnosis** as precise as the findings allow, otherwise descriptive, with no cause built into the label.
4. **Work-relatedness: provisional.** Say what supports it and what would settle it. Move to the full causation method only if asked or if the case is disputed.
5. **Treatment options** from `references/initial-treatment.md`, for the clinician to choose from. No doses. Point to the ACOEM body-part guideline that governs.
6. **Work status**: specific, time-limited limits with a review date; modified duty before time off.
7. **Output**: a draft note (section 10 of `references/initial-visit.md`) and, separately, an employer work-status statement without diagnosis or findings unless the user confirms they may be released.

If recovery stalls, go to `references/work-disability.md`. If a formal opinion is requested, return to Step 0.

## Step 1: Gather the record

Use the checklists in `references/ime-practice.md`. Build a dated chronology from the records, with the earliest records nearest the event given the most weight. Note records known to exist but not yet provided; opinions that depend on them stay provisional. Ask for exposure evidence (IH sampling, ergonomic evaluations, job descriptions with quantified demands, video of tasks) and rate its quality with `exposure-assessment-navy` if available.

## Step 2: History and examination

Draft or review the history and exam against `references/ime-practice.md`: mechanism and timeline, occupational and claim history, pre-injury health and function, current function by specific activity, treatment and response, psychosocial history, and a focused but complete exam including non-physiologic findings and behavior. Let the examinee tell the history without interruption; note it.

## Step 3: Analyze

- **Diagnosis first.** Confirm it against accepted case criteria, or say what testing is needed. Address alternative diagnoses. Replace labels that assume a cause ("cumulative trauma," "overuse") with a descriptive or specific diagnosis, quoting the record where it uses them.
- **Coherence.** Apply continuity, consistency, congruence, compliance, causation, comorbidity and culture. If the picture is atypical, work through `references/atypical-presentations.md`.
- **Causation** (if asked). Run the six steps in `references/causation-method.md` and fill `assets/causation-worksheet.md`. Decide whether causation is direct, combined (several contributing factors) or competing (a non-work factor alone better explains it), and whether the condition is new, a recurrence or an aggravation. For hearing loss, asthma, dermatitis or abnormal liver tests, also use `references/condition-criteria.md`.
- **Treatment.** Compare the care received with evidence-based guidance (`references/initial-treatment.md` for early care; the condition-specific guideline governs). Note deviations, and whether the record justifies them.
- **Function and work.** Compare capacity with the job's essential functions. Frame restrictions per `references/work-disability.md`.

## Step 4: Opinions

Answer each referral question, in order, with the reasoning and the evidence behind it. Typical opinions: diagnosis; causation and apportionment; MMI (or projected date); impairment (inputs and method only, per Rule 4); work capacity and restrictions, saying whether each is based on **capacity, risk or tolerance**, and that tolerance is not a medical determination; temporary vs permanent restrictions; prognosis against the natural history; appropriateness of current care; reasonably required future care. State the certainty of each opinion and what would change it.

For return-to-work or delayed recovery, add a plan from `references/work-disability.md`: function-based goals, modified duty, screening for disability risk, education, an exercise prescription, work-focused CBT where indicated, case management and workplace interventions.

## Step 5: Write it up

Use `assets/evaluation-report-template.md`. Plain language: lawyers, adjusters, commanders and judges will read it. No boilerplate. Show every calculation. State conflicts of interest and any incidental findings the examinee should be told about. Deliver as Markdown, or as a .docx through the `docx` skill if the user wants a Word file. The report stays the user's: do not save it into this repository.

## Handoffs

- `exposure-assessment-navy`: quantifying the worker's exposure and rating the quality of exposure evidence for a causation opinion.
- `osha-standard-referencer-navy`: the OSHA standard, exposure limits, surveillance and medical removal rules behind an exam, OSHA recordability, and the service overlay for uniformed members.
- `ih-site-visit-navy`: a worksite visit to see the job and its demands.
- `field-epi-investigation-navy`: when several similar cases suggest a cluster.
- `rca`: when the injury needs a root cause analysis to prevent the next one.
- `command-risk-brief-navy`: when leaders need a decision brief about a worker's duty status or a workplace hazard.

## Output style

Short headed sections. Number the referral questions and answer them in that order. Mark each opinion with its certainty (provisional or definitive) and the evidence it rests on. End with open items: records requested, tests recommended, and who should do them.
