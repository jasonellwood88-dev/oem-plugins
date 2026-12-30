---
name: exposure-assessment-navy
description: >
  Plan and interpret an occupational exposure assessment: define similar exposure groups (SEGs), choose
  a sampling strategy, compare results to occupational exposure limits, categorize exposure, decide what
  to do next, and plan biological monitoring. Use after or alongside an industrial hygiene walk-through
  when the user asks how many samples to take, how to group workers, whether results are acceptable,
  how to compare to a PEL, REL or TLV, how to handle non-detects, TWA or STEL calculations, extended
  work shifts, mixtures, BEI or biological monitoring, or how to write up an exposure assessment.
  Trigger on phrases like "exposure assessment," "SEG," "similar exposure group," "sampling strategy,"
  "compare to the TLV," "95th percentile," "GSD," "non-detects," "is this exposure acceptable,"
  "biological monitoring," "BEI," "exposure profile," "exposure effect rating," "EER," "health risk
  rating," "DOEHRS-IH." Follows the Navy IH Field Operations Manual for Navy and Marine Corps work,
  ashore and afloat. Works from the user's own limit values; it does not supply TLVs or BEIs from memory.
---

# Exposure Assessment

Turns "we walked the shop and there might be a problem" into a defensible exposure decision. It covers the quantitative half of an IH evaluation: who is exposed, how to measure it, what the numbers mean against a limit, and what to do next. It does not replace a qualified industrial hygienist's judgment, and it is a drafting and analysis aid, not official guidance.

Built on the **Navy IH Field Operations Manual (IHFOM), NMCFHPC M-6290.91**: Ch. 3 Sampling Procedures and Ch. 4 Exposure Assessment Strategies (both 7 Nov 2025), which adapt the AIHA strategy for Navy use. The ratings and categories match **DOEHRS-IH**, the system of record. Where the user works outside the Navy, say which rules you are applying and ask.

Paths below are relative to this skill's folder.

## Files in this skill

- `references/navy-exposure-strategy.md`: the Navy strategy end to end: the five steps, the OEL hierarchy, the rating scales (EER, HER, HRR, uncertainty, EAP), the acceptable / uncertain / unacceptable rules, what DOEHRS-IH will and will not accept, and reassessment. Read it for Steps 2, 5 and 7, and before any rating.
- `references/seg-and-sampling.md`: forming SEGs, how many workers and days, working with the lab, sample types, volume and detection limits, measurement error, blanks and labeling, non-detects. Read for Steps 2 and 4.
- `references/interpretation.md`: lognormal statistics, exposure categories, decision logic, TWA, STEL and ceiling, extended shifts, mixtures, skin notations. Read for Step 5.
- `references/biological-monitoring.md`: when biological monitoring helps, timing, interpretation, privacy. Read for Step 6.
- `references/acoem-work-relatedness.md`: summary of ACOEM guidance on exposure evidence for causation opinions (ranking of exposure data, timing of measurements, clusters). Read when results will support a work-relatedness, IME or compensation opinion, and in Step 7 to state the evidence quality.
- `scripts/exposure_stats.py`: the arithmetic. Standard library only. Run it instead of calculating by hand. Subcommands: `stats`, `priority`, `twa`, `mixture`, `adjust`, `noise`, `sampsize`, `minvol`, `pumpcheck`, `sae`, `convert`. Quote non-detects in the shell, for example `"<0.05"`. Give `stats` the results **in the order collected**, so the trend check means something.
- `assets/limits-notes-template.md`: where the user records limits from their own references. Keep the filled copy local.
- `assets/exposure-summary-template.md`: the write-up shape.

## Rules that do not bend

1. **Never state a TLV, BEI, PEL, REL or any exposure limit from memory as the number to use.** Limits change, ACGIH values are updated every year, and a wrong limit makes the whole assessment wrong. Take each limit from the user (their book, their notes, the CFR text they give you) and record **source, edition or year, units, averaging time and notations** next to it. If the user has not supplied one, say "limit not provided" and ask. You may point out that OSHA and NIOSH limits exist and hand off to `osha-standard-referencer-navy` to look them up.
2. **ACGIH material is copyrighted.** Use only the values the user gives you for this assessment. Do not reproduce tables from the user's book, and do not save their notes into any shared or published location. The notes template is for local use only.
3. **Say what is measured and what is assumed.** Every table separates measured results from estimates and assumptions.
4. **The decision belongs to the responsible industrial hygienist.** Offer a rating and next step with reasons. The IHFOM says plainly that statistics aid the decision and that professional judgment, not a number, makes it. Where a substance-specific OSHA standard, a Navy instruction or a local program sets the requirement, theirs overrides this skill.
5. **Keep people out of the data.** Use worker codes. Individual biological monitoring results are medical information: keep them out of IH reports (see Step 6).
6. **Statistics are screening level.** With few samples the numbers are wide. Say so in the output every time.
7. **Rate without respirator credit.** Exposure is what the worker would breathe unprotected; a group is never acceptable because respirators are worn. Note respirator use separately, as a control.
8. **Say which rating scale you are using.** Navy and DOEHRS-IH run 1 to 5 (1 negligible, 5 very high). The AIHA scale runs 0 to 4, so the same number means different things. Never mix them in one report.

## Step 1: Intake (infer first, ask little)

Take what the user gave you (an `ih-site-visit-navy` survey log, a hazard list, sample results). State assumptions in one line. You need:

- Agent(s) and the task or process that produces exposure.
- Who works there: job titles, how many, shift length, days per week.
- Existing controls (and where they fall on the hierarchy).
- Existing results, if any: values, units, sample type (personal or area), duration, method, lab, limit of detection, date.
- Which limit the user wants to compare to, and their source for it.

If a hazard walk-through has not been done, suggest `ih-site-visit-navy` first (if installed). Basic characterization comes before sampling.

## Step 2: Similar exposure groups

Group workers who should have the same exposure profile because of the same agent, task, frequency, duration and controls. Use `references/seg-and-sampling.md`. Produce a SEG table: group name, job titles or codes, headcount, tasks, agents, controls, schedule, basis for grouping. Flag any group that looks mixed (very different tasks or locations lumped together); later data can confirm or split it.

## Step 3: Limits

For each agent in each SEG, fill the limit table from what the user supplies:

| Agent | Limit type (PEL / REL / TLV-TWA / STEL / C) | Value and units | Source and edition | Notations (skin, sensitizer, etc.) | Which applies and why |
|---|---|---|---|---|---|

- **Navy hierarchy of limits** (IHFOM Ch. 3 para 2.g and Ch. 4 para 2.q; OPNAV M-5100.23 para B0104b), in order:
  1. The OSHA PEL.
  2. A Navy-developed or Navy-adopted limit. Where OSHA and the Navy both have one, use the stricter.
  3. The ACGIH TLV where neither exists, as best practice, not as a legal limit.
  4. Professional judgment may add others: Cal/OSHA PELs, NIOSH RELs or risk management limits for carcinogens, OARS WEELs.
- Where the PEL is less strict than the TLV, report the TLV alongside it for context, and say that the PEL remains the legally binding standard.
- **Action level**: half the 8-hour TWA limit, unless the standard sets its own (for inorganic lead it is 60% of the PEL). It can trigger periodic monitoring, training or medical surveillance where a Navy or OSHA standard says so.
- Ask the user to read the value, the units and any footnote from their book. Ask for the skin and sensitizer notations, ceiling or STEL values, and BEI if biological monitoring is planned. If the user has an agent-specific note on basis (the critical effect), record it.
- For OSHA and NIOSH limits and the medical surveillance triggers, offer `osha-standard-referencer-navy`.
- `assets/limits-notes-template.md` is a ready form for the user's notes.

## Step 4: Sampling strategy

Read `references/seg-and-sampling.md`. Recommend, per SEG: personal sampling of the highest-risk or randomly selected workers, number of workers (`scripts/exposure_stats.py sampsize N`), number of days and shifts, full-shift versus task or short-term sampling, method and analytical lab (the user's lab confirms method, flow rate, limit of detection and quantitation), and field blanks. Check the minimum air volume against the limit of quantitation (`minvol`) and give the SAE for the method (`sae`). Tell the user to contact the laboratory's IH consultant before collecting. Give a simple plan table. Mark sampling of contractor employees as the contractor's responsibility where the user's program says so.

## Step 5: Interpret results

Read `references/interpretation.md` and `references/navy-exposure-strategy.md`. Run, with the results in collection order:

```
python3 scripts/exposure_stats.py stats --oel <limit> <result> <result> "<nondetect>" ...
```

Report the range, GM, GSD, the MVUE arithmetic mean, the 95th percentile point estimate, the UTL95%,95%, the exceedance fraction with its upper confidence limit, and the exposure effect rating (1 to 5). Then classify the SEG:

| Classification | Test |
|---|---|
| **Acceptable** | Both the 95th percentile point estimate and the UTL95%,95% are below the OEL (or EER 1 to 2, and sometimes 3 to 4 with high confidence) |
| **Uncertain** | The 95th percentile is below the OEL but the UTL95%,95% is above it, or confidence is too low to predict overexposure |
| **Unacceptable** | The 95th percentile point estimate is above the OEL, or EER 5 |

Check the groundwork before trusting the numbers: lognormality, a trend over collection order, and a GSD above 3 (which suggests the SEG needs splitting). The script flags all three.

Then set the next step: controls for unacceptable exposures, more monitoring for uncertain ones, and for acceptable ones a qualitative reassessment at the survey interval. Use `priority` for the health risk rating and the exposure assessment priority when the user is scheduling work across several SEGs. Flag any single result at or above the limit, and any IDLH condition, **immediately**, not only in routine findings. Run `twa`, `mixture`, `adjust` and `noise` where they apply.

## Step 6: Biological monitoring (only when it adds something)

Read `references/biological-monitoring.md` first. Biological monitoring complements air monitoring; it does not replace it. Use the BEI or other biological limit the user supplies, with its sampling time and determinant. Plan it with the occupational medicine provider, and keep individual results out of the IH report.

## Step 7: Document and set reassessment

Fill `assets/exposure-summary-template.md`: purpose, SEGs, limits table, sampling summary, results table, statistics, rating and decision, controls, recommendations, reassessment triggers (process change, new agent, complaint or symptoms, new limit, control failure, results near the limit), and who was notified.

**What the customer gets** (IHFOM Ch. 4 para 4.e.(7)): the full assessment stays in the hygienist's files and in DOEHRS-IH. The command gets a summary of the SEGs and the rating assigned to each, not the statistics. Survey reports follow IHFOM Ch. 2, which `ih-site-visit-navy` covers. Put assumptions and limitations in the report itself. If the assessment will support a clinician's causation or work-relatedness opinion, read `references/acoem-work-relatedness.md` and add the exposure-data level, whether the measurements match the period when the disease developed, and known gaps. Leave the causation conclusion to the clinician.

## Handoffs

- `ih-site-visit-navy`: the walk-through and the IH survey report. This skill supplies the quantitative section. The survey's health risk rating and the safety RAC are different scales; do not mix them.
- `osha-standard-referencer-navy`: OSHA and NIOSH limits, surveillance triggers and medical removal. Do the clinical translation there.
- `rca`: when a result or an exceedance needs a cause analysis.
- `command-risk-brief-navy`: when leaders need a decision brief on a significant exposure.
- `field-epi-investigation-navy`: when the exposure question is tied to a cluster of illness.
- `oem-clinical-evaluation`: when the exposure evidence feeds a causation opinion, IME or fitness-for-duty evaluation of an individual worker.

## Output style

Lead with the decision and the reason in two or three sentences, then the tables. Put the script output in a table, not a code dump. Always end with a short "assumptions and limits" list and "needs from you" list (missing limits, missing LODs, missing sample details).
