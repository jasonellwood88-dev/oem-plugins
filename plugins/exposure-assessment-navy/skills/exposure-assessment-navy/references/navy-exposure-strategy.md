# The Navy exposure assessment strategy

Paraphrased from the Navy IH Field Operations Manual (IHFOM), NMCFHPC M-6290.91, Ch. 4 *Exposure Assessment Strategies* (7 Nov 2025), with sampling details from Ch. 3 (7 Nov 2025). Paragraph numbers point the user to the manual; they are not a promise that the numbering is still current. The manual adapts the AIHA strategy (4th edition, 2015), which it cites as the basic reference for anything this chapter does not cover.

## Contents
1. What the strategy is for
2. The five steps
3. Qualitative, semi-quantitative, quantitative
4. The rating scales
5. Judging acceptability
6. What DOEHRS-IH accepts
7. Priorities for more monitoring and for controls
8. Reassessment
9. Where the Navy strategy differs from a compliance-only approach

---

## 1. What the strategy is for

The aim is not to prove compliance sample by sample. It is to sort every similar exposure group (SEG) into **obviously acceptable**, **obviously unacceptable**, or **uncertain**, and then spend the sampling budget on the uncertain ones. That produces a picture of the whole exposure distribution rather than only its top end.

Three consequences the manual draws out:
- A SEG whose exposure is clearly far below the limit does **not** need routine monitoring just to close out the assessment, where the qualitative case is strong (very small quantities, very short duration, work methods that cannot generate much, or low results from similar processes) and confidence in that judgment is high.
- A SEG whose exposure clearly exceeds the limit can be **controlled without more monitoring**, except where a standard requires periodic monitoring, where monitoring is needed to pick a respirator protection factor, or where controls change.
- 6 to 10 samples are usually enough, against the 11 to 29 of older strategies.

Always excepted: initial or periodic monitoring that a substance-specific OSHA standard requires, which happens regardless of the professional judgment.

When monitoring opportunities are too rare, the process too variable, or there is no limit to compare against, the hygienist uses judgment and documents the rationale, and the AIHA strategy offers other approaches (control banding, dermal assessment, mathematical modelling).

## 2. The five steps

1. **Basic characterization** — the walk-through and records review: workplace, workforce, hazards, controls. Observe the process running; do not take the flowchart's word for it. Characterize maintenance and repair work too, which often carries the real exposure.
2. **Exposure assessment** — define SEGs, build an exposure profile for each, judge acceptability, set priorities, recommend controls.
3. **Further information gathering** — more data where the assessment is uncertain, aiming at 6 to 10 samples.
4. **Communication and documentation** — reports and records.
5. **Reassessment**.

Information from any reassessment goes back in at step 1, and every element is updated.

## 3. Qualitative, semi-quantitative, quantitative

| Kind | Basis |
|---|---|
| **Qualitative** | Professional judgment |
| **Semi-quantitative** | Screening samples, Bayesian decision analysis, or fewer than 6 samples |
| **Quantitative** | Statistical analysis of usually at least 6 samples |

All three are legitimate assessments. Label which one you have produced. Early in a program most assessments are qualitative, because the monitoring has not happened yet; keep early estimates conservative so the error runs toward calling something unacceptable rather than the reverse.

Other inputs the manual accepts for an estimate: the hygienist's own knowledge of the same or similar processes, published data, surrogate data from a similar agent or a similar process, and modelling with conservative parameters. All of it needs professional judgment, and models are imperfect.

## 4. The rating scales

All four run 1 to 5 in DOEHRS-IH. **The AIHA versions run 0 to 4**, so a number means different things in the two systems. Name the scale.

**Exposure effect rating (EER)** — from the 95th percentile point estimate, with no credit for respirators. Raise it if skin absorption adds materially to the dose.

| EER | 95th percentile |
|---|---|
| 1 Negligible | No detectable exposure |
| 2 Low | Under 10% of the limit |
| 3 Moderate | 10 to 50% of the limit |
| 4 High | 50% of the limit up to the limit |
| 5 Very high | At or above the limit |

**Health effect rating (HER)** — the health effect expected *if* exposure were at the limit, so it is independent of the actual exposure. 1 nuisance effects; 2 reversible effects of concern; 3 severe but reversible; 4 chronic irreversible; 5 acute life-threatening or disabling. The manual maps these to the OSHA health-effect codes (HE1 to HE20) and includes safety and noise equivalents. Assign it with professional judgment and the agent's own toxicology.

**Health risk rating (HRR)** = EER × HER, 1 to 25. Drives the priority for **instituting controls**.

**Uncertainty rating**, 1 (highest confidence) to 5 (lowest), from two judgments:
- *Confidence in the hazard and exposure characterization*: low where it rests on a qualitative review alone; medium where a detailed review, engineering principles or comparison with similar characterized processes support it, or screening results are acceptable but not conclusive; high where quantitative data settle it or the source cannot generate significant exposure.
- *Confidence in existing controls*: low where controls are inadequate, broken or unused; medium where controls work when used properly (administrative controls, PPE); high where engineering or work-practice controls are in place, fully operational and demonstrated.

**Exposure assessment priority (EAP)** = HRR × uncertainty rating, 1 to 125. Drives the priority for **more monitoring**. Enough monitoring lowers the uncertainty rating and so the priority.

`scripts/exposure_stats.py priority --eer N --her N --uncertainty N` does this arithmetic.

> The manual warns about the EAP directly: a SEG with EER 5 and HER 2 scores the same HRR as one with EER 2 and HER 5, which are not the same situation. Use it conservatively, and never let it displace judgment, experience or the particular case.

## 5. Judging acceptability

The test is whether the confidence interval around the SEG's exposure profile overlaps the one around the limit. No overlap gives a clear answer; overlap gives uncertainty.

| Classification | Statistical test | Rating route |
|---|---|---|
| **Acceptable** | The limit is above both the 95th percentile point estimate and the UTL95%,95% | EER 1 or 2; sometimes 3 or 4 with high confidence in both the profile and the limit |
| **Uncertain** | The 95th percentile is below the limit but the UTL95%,95% is above it | EER 3 or 4 with the upper tail approaching the limit, or information that cannot predict overexposure |
| **Unacceptable** | The 95th percentile point estimate is above the limit | EER 5 |

A qualitative or semi-quantitative assessment can also reach acceptable, with a documented rationale.

**About the limit's own uncertainty:** assume a safety and occupational health standard is correctly set and adequately protective, so its confidence interval is narrow. But consider whether newer science has widened it. A sign of that is a more recent limit from another body being lower than the standard.

## 6. What DOEHRS-IH accepts

- **No "uncertain" option.** The responsible hygienist records acceptable or unacceptable, with **Needs More Data**. Keep the real classification in the report and say which way you recorded it.
- The HRR is calculated but not displayed; it is an intermediate step to the EAP.
- Processes are recorded as a user-defined process name plus the three-tier category, common process and method pick lists, which replaced the old operation codes (OPCODEs). Consistent naming is what makes the data findable later.
- Record the inspirable fraction (respirable, thoracic, inhalable or total) for particulate samples, and pick the limit that matches that fraction.
- All sampling data, blanks included, belong in DOEHRS-IH.

## 7. Priorities for more monitoring and for controls

| Assessment | Monitoring | Controls |
|---|---|---|
| Acceptable, or EER 1 to 2 | None routinely. Keep what a standard requires; occasional validation to confirm the profile holds; a qualitative reassessment at the survey interval | Maintain |
| Uncertain, or EER 3 to 4 | More monitoring or information gathering; at least annually while it stays uncertain | Consider interim controls, more urgently as the HRR rises |
| Unacceptable, or EER 5 | Not routinely. Keep what a standard requires, what validates a respirator protection factor, and what follows a control change | Control the exposure; priority by HRR |

Professional judgment can add SEGs to the monitoring list that this scheme does not pick, and can leave out ones it does.

A quantitative validation programme for 5% to 10% of acceptable SEGs is recommended but not required, and must not crowd out monitoring of uncertain exposures or control of unacceptable ones.

## 8. Reassessment

- Acceptable SEGs still get a **qualitative** reassessment at the periodic survey interval set by OPNAV M-5100.23.
- After new controls are installed, the SEG goes back to **uncertain** and is monitored again.
- Any change in the limit, the workplace or the workforce that could affect exposure is evaluated before or when it happens; other changes to shops, processes, SEGs and controls are picked up at the periodic survey.

## 9. Where the Navy strategy differs from a compliance-only approach

Worth saying out loud in a report, because it changes what a reader expects:
- The target statistic is the **95th percentile point estimate** with its UTL95%,95%, not the arithmetic mean and not a single worst-case result.
- Respirators never make an exposure acceptable.
- Fewer samples, placed where uncertainty is highest, rather than a fixed number everywhere.
- The detailed assessment stays with the hygienist and in DOEHRS-IH. The command gets a summary of SEGs and their classifications, not the statistics (para 4.e.(7)).
- Non-detects are divided by the square root of 2, always. If half or more of the results are non-detects, change the sampling protocol rather than the arithmetic.
