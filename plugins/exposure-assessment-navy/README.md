# exposure-assessment-navy

Plans and interprets an occupational exposure assessment the Navy way: group workers into similar exposure groups (SEGs), plan sampling, compare results to a limit, rate the exposure, and decide what to do next. Built on the Navy IH Field Operations Manual (NMCFHPC M-6290.91) Ch. 3 and 4, with ratings that match DOEHRS-IH. Includes biological monitoring planning and a calculation script.

**For:** OEM residents and IH staff after a walk-through (see `ih-site-visit-navy`) who need to turn hazards into an exposure decision.

## Your limits stay yours
The skill **does not contain TLVs, BEIs, PELs or RELs**. You give it the values from your own references (your ACGIH book, the CFR, NIOSH) and it records the source, edition, units and notations next to each. ACGIH material is copyrighted, so this plugin never bundles it. `assets/limits-notes-template.md` is a form for your notes. Save your filled copy as `*.local.md`; the repo's `.gitignore` excludes those files.

## Try these prompts
- "I walked a welding shop. Help me set up SEGs and a sampling plan for manganese."
- "Here are 8 personal results and my PEL. Is this SEG acceptable, and what EER does it get?"
- "How many samples do I need for this SEG?"
- "12-hour shifts, 60 hours a week: how do I adjust the limit?"
- "What do I record in DOEHRS-IH when the assessment is uncertain?"
- "Should I add biological monitoring for this solvent exposure?"

## What's inside
- Step-by-step workflow: intake, SEGs, limits, sampling, interpretation, biological monitoring, write-up.
- The Navy strategy in full: the acceptable / uncertain / unacceptable rules, the 1-to-5 rating scales (exposure effect, health effect, health risk, uncertainty, assessment priority), and what DOEHRS-IH will and will not accept.
- `scripts/exposure_stats.py` (Python standard library): lognormal statistics, 95th percentile and UTL95%,95%, exceedance fraction, MVUE arithmetic mean, lognormality and trend checks, exposure effect rating, priority ratings, TWA, mixtures, extended-shift adjustment (Brief and Scala and the OSHA models), noise dose conversion, sample size, minimum volume, pump calibration check.
- Templates: limits notes (local only) and an exposure summary.

## Works with
`ih-site-visit-navy` (hands off here for the quantitative section), `osha-standard-referencer-navy` (OSHA and NIOSH limits and surveillance triggers), `rca`, `command-risk-brief-navy`.

## Limits
- Navy version, adapted from the Army original by A-Napodano. Checked against IHFOM Ch. 3 and 4 (7 Nov 2025) in December 2026.
- Screening-level statistics; the responsible industrial hygienist decides, and DOEHRS-IH is the system of record. A substance-specific OSHA standard or your own program overrides this skill.
- The Shapiro-Wilk test is not implemented: the script gives a rough probability-plot indicator and sends you to DOEHRS-IH or a statistics package.
- Individual biological monitoring results are medical information and stay out of IH reports.
- A drafting and analysis aid, not official guidance. Verify every limit against its source.

## Feedback wanted
- Does the SEG and sampling guidance match what you'd do in the field?
- Is the acceptable / unacceptable / uncertain logic sound? Do the 1-to-5 ratings match what DOEHRS-IH gives you?
- Is entering limits from your book smooth, or would another form work better?
- What agents or situations should it handle that it doesn't?
