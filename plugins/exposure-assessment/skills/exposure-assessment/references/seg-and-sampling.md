# Similar exposure groups and sampling

## Contents
1. Forming SEGs
2. Checking a SEG
3. How many workers
4. How many samples and when
5. Random versus worst-case
6. Talk to the laboratory first
7. Sample types and methods
8. Sampling volume, detection limits and measurement error
9. Non-detects
10. Quality control
11. Sources

Navy practice here follows the IH Field Operations Manual Ch. 3 and 4, with some general sampling practice from the DCPH-A *Industrial Hygiene Sample Analysis Guide* (see Sources). Analyte-by-analyte media, flow rates and volumes are not reproduced here because they change; use the laboratory's current sampling guide.

## 1. Forming SEGs

A similar exposure group is a set of workers whose exposures are so similar that sampling one of them predicts the others. **For Navy use, start from a shop plus a process** (IHFOM Ch. 4 para 2.w), then refine. A SEG can span more than one shop or process, and every SEG definition also names one or more hazards, each usually assessed separately. Group on:

- **Task and process** (what they do, with what).
- **Location and environment** (same room, bay, ventilation, outdoor versus indoor).
- **Agent and form** (chemical, mixture, particle or vapor, how it is generated).
- **Frequency and duration** (hours per day, days per week, task share of the shift).
- **Controls and PPE** (local exhaust, enclosure, respirator use).

Group by job title only when titles really match tasks. Titles often hide very different exposures (the welder whose exposure depends entirely on which process they run). Use observation and worker interviews, not the roster.

A worker may belong to different SEGs for different agents.

**The six Navy ways to define a SEG** (IHFOM Ch. 4 para 4.e.(3)(a)), from coarse to fine: shop and process; plus job title; plus job title and work task; shop, process and work task where job titles do not distinguish anything; by work team, substituting team for job title (and position for task where members hold one position all day); and by location or by work shift where either changes the exposure.

**Three ways to arrive at the grouping:**
- **By observation.** The usual way, since there is rarely enough monitoring data to do otherwise.
- **By sampling.** Accurate but expensive: it needs many samples, several per worker, to separate within-worker from between-worker variation. The rule of thumb is that inside a properly defined SEG the 97.5th percentile is about twice the 2.5th, and that spread matters less the further the group sits below the limit.
- **Combined**, which the manual recommends: define by observation, then sample to confirm the grouping and to find critical SEGs.

**Non-repetitive work** (batch work, projects, research) resists grouping. Either assess worst-case exposures, or treat each project as its own process with its own SEG, and lean on experienced professional judgment.

## 2. Checking a SEG

After data exist, test the grouping:

- **Spread.** A GSD above 3 flags that the group may be wrongly defined or the process out of control (IHFOM Ch. 4 para 4.e.(5)(b)7.b). Review the grouping and, if it is wrong, regroup the data into two or more SEGs and collect what each then needs. It is a prompt to look, not a proof.
- **Distribution shape.** Air data for a properly defined SEG should be lognormal. If it is not, either the SEG is wrong or the exposure population was not stationary. Regroup the data; do not discard it.
- **Critical SEGs.** A group whose profile is near but below the limit is the most likely to be misclassified. Target it for more monitoring.
- **Between-worker differences.** If one worker's results sit well above the rest, ask why (task, habit, location, control not used) and consider splitting.
- **Day-to-day variation.** Large swings may reflect production cycles; sample across them.

Split, merge, or keep the group and note why.

## 3. How many workers

If the SEG is small, sample all of them. For larger groups use the chance of missing the highest-exposed workers:

```
python3 scripts/exposure_stats.py sampsize 20
```

This gives the number of randomly chosen workers that gives 90% confidence of including at least one of the top 10% (adjust with `--top` and `--confidence`). Small groups need most or all workers sampled.

## 4. How many samples and when

- Aim for **6 to 10** results per SEG and agent (IHFOM Ch. 4 para 4.e.(4)(b)2.b). Six is the minimum for reasonable certainty; beyond ten, each extra sample adds little. Fewer than six is a semi-quantitative assessment, which is legitimate if labelled as one. A SEG needing far more than ten probably needs splitting instead. Samples can be built up over time rather than collected at once.
- **Randomize properly** for a profiling campaign: choose the sampling dates at random from a window long enough to show real variation but short enough that the process does not change, then the shift, then the worker, within a few days of each date because rosters move. For a process that runs rarely, sample every time it runs.
- **Compliance and diagnostic monitoring are different jobs.** Profiling uses random sampling; compliance monitoring targets the worst case; diagnostic monitoring hunts hot spots. Say which one produced the data. Where possible, arrange sampling so one set of samples serves both a regulatory requirement and the random data you need.
- Spread samples over **different days, shifts, workers and production conditions**, including the busiest. One good day is not a profile.
- Include the task times that matter. For agents with a short-term limit (STEL or ceiling) add task-based or short-duration samples.
- Repeat after any process, control or staffing change.
- The number of samples should rest on a statistical evaluation of the exposure, not a habit. The IHFOM builds on the AIHA strategy (4th ed., 2015); the NIOSH *Occupational Exposure Sampling Strategy Manual* (1977) is still cited for sampling statistics.
- Sampling during sanding, grinding and similar operations can load a filter in minutes; plan shorter samples or a lower total volume rather than risk overload.

## 5. Random versus worst-case

- **Random sampling** of workers and days supports estimating the group's distribution and a 95th percentile. Use it for routine compliance and SEG characterization.
- **Worst-case (maximum-risk) sampling** targets the worker and day expected to be highest. It is efficient for a first look: if the worst case is well below the limit, the rest of the group is likely lower too. It cannot give a distribution, so say which approach produced the data.

## 6. Talk to the laboratory first

The Navy's comprehensive IH laboratories (CIHLs) publish the *Industrial Hygiene Sampling Guide for Comprehensive Industrial Hygiene Laboratories*, which holds the media, flow rates, volumes and handling for each analyte. Use the current edition; do not work from memory. Contact the laboratory's industrial hygiene consultant **before** you collect, from the first planning step through the final report. Settle:

- Which analytes and methods fit the project, and whether the lab offers them.
- The sampler, flow rate and air volume recommended for each analyte (from the lab's procedure list).
- Special collection, handling and shipping requirements, and whether analytes can share one sampler.
- The lab's limit of quantitation (LOQ) and analytical coefficient of variation for your method.
- **Turnaround.** Routine priority is the default; faster turnaround needs advance approval and a justification tied to an immediate worker health threat or a work stoppage, and a short holding time alone is not enough. Plan routine work around the standard turnaround.
- Whether any samples are known or suspected to hold hazardous chemical or biological material. Tell the lab before shipping and mark the samples and paperwork.

## 7. Sample types and methods

- **Personal** samples in the breathing zone represent a worker's inhaled exposure and are what limits are compared against. The breathing zone is the hemisphere forward of the shoulders, centred at the nose, roughly 6 to 9 inches in radius; for welding, the cassette goes **inside** the helmet.
- **General area** samples may not be used to judge a worker's exposure or to decide compliance, except in the rare case where no personal method exists. They are for finding sources, checking whether neighbouring areas are contaminated, deciding on re-entry, or verifying a negative-pressure enclosure (IHFOM Ch. 3 para 3.b).
- Use a **validated method** (NIOSH, OSHA, EPA, ASTM, or the media manufacturer's method) with an accredited laboratory. Do not guess media or flow rates from memory.
- **Filters** collect dusts, fumes, mists and aerosols. Choose the collection device for the size fraction the limit names: inhalable, thoracic or respirable (the three ACGIH particle-size criteria have 50% cut points of about 100, 10 and 4 micrometers). A cassette, cyclone or inhalable sampler is chosen to match. For metals and oil mist, use a flow rate that meets the minimum recommended volume, and prevent overload.
- **Solid sorbent tubes** collect gases and vapors. The tube has a front section and a backup section, and the lab analyzes them separately to detect **breakthrough** into the backup. High humidity with high temperature, or very high humidity at normal temperature, lowers sorbent capacity; when conditions are like that, do not exceed about half the recommended maximum volume.
- **Passive monitors (badges)** collect by diffusion with no pump. Follow the manufacturer's manual and record the make, model, series and serial number so the right uptake rate is used. They are meant for full-shift sampling of gases and vapors, usually not for ceiling or short-term sampling, and not for unknown organic vapors. Dust can coat the membrane, high humidity can bias organic vapor badges low, a torn membrane or a covered face invalidates the sample, and some need a minimum air movement across the membrane.
- **Wipe samples** estimate surface contamination (metals, pesticides, explosives, hazardous drugs). Use a template of known area made of material that will not contaminate the sample, the media specified for the analyte, and a validated procedure. Wipe results show contamination, not inhaled exposure, so say what question they answer.
- **Multiple analytes on one sampler** can interfere or overload it; ask the lab before combining.
- **Fiber counts (asbestos by phase contrast microscopy)** need the sampling time and flow chosen so the filter ends with an optimal fiber density. This has its own formulas and loading limits; get the details from the lab's guidance and the method.
- Noise, heat and ionizing radiation use direct-reading or dosimetry methods and their own criteria under their own programs.
- Record for every sample: worker code, SEG, date, start and stop times, task, controls in use, pump calibration before and after, sample ID, lab ID.

## 8. Sampling volume, detection limits and measurement error

**Target the right concentration range.** Recommended flow rates and volumes are set so that, under normal conditions, the result is accurate, the LOQ can be met, breakthrough is unlikely, and the final concentration usually lands between about 0.1 and 2 times the limit. Use the recommended parameters whenever possible.

**Departures need a reason and an approved plan.** Go to the low end of the recommended volume range when you expect a high concentration or are sampling in a dusty area (to avoid overload). Go to the high end when you expect the level to be much lower than the limit. Higher than recommended volumes risk breakthrough or overload and should come from an approved sampling plan.

**Make sure the LOQ is low enough.** The sampling plan should give a volume such that the concentration LOQ is about one-tenth of the exposure limit. The minimum volume for the expected exposure is:

```
minimum volume (L) = LOQ (ug) / ( limit (mg/m3) x F )
```

where F is your estimate of the work-area level as a fraction of the limit (0.1 for 10%). Run it with `scripts/exposure_stats.py minvol --loq <ug> --oel <mg/m3> --fraction <F>`. If the volume you need is above the sampler's maximum, use a more sensitive method or a different approach, do not just pump longer.

**Measurement error.** The sum of absolute error (SAE) combines analytical and pump variability: `sqrt(CVa^2 + CVp^2) x 1.645`. The lab supplies the analytical CV for your method; the person collecting is responsible for the pump CV (use 0.05 if you don't know it). `scripts/exposure_stats.py sae --cv-analytical <CVa> --result <value> --oel <limit>` prints the SAE and where a single result sits against the limit once the error is applied. Confirm with your program how SAE is used for compliance decisions.

**Element to compound.** When a lab reports an element but the limit is for a compound, convert with the molecular weight ratio: result as compound equals reported result times (compound MW divided by element MW). `scripts/exposure_stats.py convert` does it. Check which form the limit applies to.

## 9. Non-detects

A "less than the LOD or LOQ" result is real information: the value is somewhere below that limit.

- If all results are non-detects, report them as below the detection limit and compare the **limit of quantitation itself** to the exposure limit. If it is not well below the limit, the method was not sensitive enough: resample with a more sensitive method or a larger volume (within the sampler's capacity).
- With some non-detects, divide the detection limit by **the square root of 2**, always: that is the Navy convention (IHFOM Ch. 4 paras 2.d and 4.e.(5)(b)3.c), and the script does it. Once adjusted, the value is no longer a "less than" value, and neither is a TWA calculated from it.
- Adjust non-detects **before** calculating the TWA, not after.
- **If half or more of the results are non-detects, fix the sampling**, not the statistics: get results above the detection limit if you can, with a more sensitive method or a larger volume. Ch. 4 says so explicitly.
- Never treat a non-detect as zero.
- A "less than" result for an analyte the process does not use (a metal that came along in an ICP scan) says nothing about exposure to it. Do not report it as an exposure finding.

## 10. Quality control

- **Field blanks.** Same lot as the samplers you used. Open it briefly at the sampling site, reseal it at once, draw no air through it, and label it clearly as a field blank with the sample numbers it belongs to. How many depends on whose method you are following: OSHA methods, generally at least one per 20 samples; NIOSH methods, at least 2 per set of each sample type, or 10% once a set passes 20 samples, never more than 10. The Navy laboratory asks for at least one field blank per batch, where a batch is one sample type for one location, process and hazard.
- **Media blanks.** New, unopened samplers from the same lot, sent to the lab with the samples; the lab opens them. Never open one yourself. The Navy laboratory asks for at least one per batch, and some methods want more, so read the method.
- **Blank correction.** If a field blank comes back at or above the limit of quantitation, the contaminant mass on the blank may be subtracted from the sample, using the formula in the analytical method, but only where the method says to. If subtracting leaves the sample below the quantitation limit, report it as a "less than" value.
- **Pump calibration.** Calibrate before and after each sampling day, at the same temperature and pressure as the sampling. If the two flows differ by 5% or less, calculate the volume from the lower flow. More than 5% means checking the battery and then repairing the pump; the sample may still be usable for screening if the added error keeps the method within about 25% accuracy at the limit. `scripts/exposure_stats.py pumpcheck` does the arithmetic. During sampling, check the flow after the first half hour, after an hour, and every two hours after that, watching for filter loading.
- **Enter everything in DOEHRS-IH,** blanks included.
- **Labeling.** Give every sample a unique ID (the lab's limit is 15 characters), number consecutively, mark samples, field blanks and media blanks so they can't be confused, and make the label match the paperwork exactly. Include the date, and the sample time or volume where applicable. Use permanent waterproof ink.
- **Calibration and validity.** Check pump calibration records, chain of custody, holding times and lab flags before using a result. Exclude invalid samples (pump failure, overloaded media, torn badge) and say so.
- **Rejection.** The lab can reject a sample that fails its acceptance criteria and will contact you; the report is qualified if a questionable sample is run. Ask before shipping if you are unsure.
- Keep raw data and the lab report with the assessment.

## 11. Sources

- Navy and Marine Corps Force Health Protection Command. *Industrial Hygiene Field Operations Manual*, NMCFHPC M-6290.91, Ch. 3 Sampling Procedures and Ch. 4 Exposure Assessment Strategies, both dated 7 Nov 2025 (3rd edition, June 2026). The governing source for Navy work; this file paraphrases it and does not replace it.
- NMCFHPC. *Industrial Hygiene Sampling Guide for Comprehensive Industrial Hygiene Laboratories*, latest edition: the analyte-by-analyte media, flow rates, volumes and handling.
- Defense Centers for Public Health–Aberdeen, Laboratory Sciences. *Industrial Hygiene Sample Analysis Guide*, Technical Guide 141 (October 2026), published on the DCPH-A public website; an earlier posting is at [ph.health.mil](https://ph.health.mil/PHC%20Resource%20Library/ls-lsm-tg141-sample-analysis-guide.pdf). An Army source, kept here because its general sampling practice is sound and it is more detailed in places; where the two differ for Navy work, the IHFOM governs.
- AIHA. *A Strategy for Assessing and Managing Occupational Exposures*, 4th ed. (2015), which the IHFOM adapts; NIOSH. *Occupational Exposure Sampling Strategy Manual* (1977); OSHA Technical Manual, Section II Ch. 1.
