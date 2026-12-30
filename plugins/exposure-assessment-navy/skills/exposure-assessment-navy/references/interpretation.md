# Interpreting exposure results

## Contents
1. Which statistic answers which question
2. Lognormal screening statistics
3. Exposure categories
4. Acceptable, unacceptable, uncertain
5. TWA, STEL and ceiling
6. Extended work schedules
7. Mixtures
8. Skin and other notations
9. Reporting numbers honestly

## 1. Which statistic answers which question

| Question | Use |
|---|---|
| Is one worker's full-shift result over a limit? | That result against the 8-hour TWA limit |
| What does a typical shift look like in this group? | Geometric mean (GM) |
| How variable is exposure? | Geometric standard deviation (GSD) |
| How bad is the high end? | 95th percentile (X0.95) and the share of shifts over the limit |
| Can I be confident the group is under the limit? | Upper tolerance limit (95% confidence the 95th percentile is below it) |
| Long-term (chronic) risk from cumulative dose? | Arithmetic mean, compared to the limit when the limit is a long-term average |

Occupational exposure data are usually close to lognormal, so a few high days sit well above the typical day. Judging a group by its average alone hides those days.

## 2. Lognormal screening statistics

`scripts/exposure_stats.py stats` takes the natural log of the results, then reports the range, GM, GSD, the MVUE arithmetic mean, the 95th percentile point estimate, the UTL95%,95%, the exceedance fraction with a 95% upper confidence limit, and the exposure effect rating.

Treat output as **screening**. It assumes results are lognormal, representative and randomly drawn. With small n the intervals are wide: three results cannot show a group is safe. The Navy target is 6 to 10 random samples per SEG; six is the minimum for a quantitative assessment, and above ten each extra sample adds little. Fewer than six makes it a semi-quantitative assessment, which is a legitimate category in the Navy strategy as long as it is labelled as one.

**Three checks before the numbers mean anything** (IHFOM Ch. 4 para 4.e.(5)(b)):
1. **Same averaging time.** Never mix 8-hour TWA results with STEL results in one data set.
2. **Lognormality.** Run the Shapiro-Wilk (W) test, or a log probability plot, in DOEHRS-IH or a statistics package. The script reports a probability-plot correlation as a rough indicator only, not a test. If the data are not lognormal, the SEG is probably wrong or the population was not stationary: regroup the data, do not discard it.
3. **A stationary population.** Plot the results in the order collected and look for a trend. A trend means conditions changed during the campaign, so split the data at the change and assess the periods separately. The script's trend check needs the results **in collection order**.

**Arithmetic mean:** use the minimum variance unbiased estimate (MVUE), which the script reports. The simple `exp(mean + variance/2)` estimate runs high, by a third or more when variability is high and the sample small. The arithmetic mean is the right average for cumulative exposure; the geometric mean is not.

**Noise:** dose in percent is lognormal, but levels in dBA are normal, so these statistics do not apply to dBA values (IHFOM Ch. 4 para 4.e.(5)(b)4). Use `scripts/exposure_stats.py noise` to convert a dose to a TWA. For impulse noise, report the range, mean, standard deviation and 95th percentile, and compare the 95th percentile with the limit (Ch. 5 App. 5-A).

## 3. Exposure effect rating

Rate each SEG by where its 95th percentile point estimate falls against the limit, with no credit for respirators (IHFOM Ch. 4 Table 4.2, matching DOEHRS-IH):

| Rating | 95th percentile | Category |
|---|---|---|
| 1 | No detectable exposure | Negligible |
| 2 | Under 10% of the OEL | Low |
| 3 | 10 to 50% of the OEL | Moderate |
| 4 | 50% of the OEL up to the OEL | High |
| 5 | At or above the OEL | Very high |

> **The AIHA scale is 0 to 4 and the Navy scale is 1 to 5.** A "category 3" means different things in the two systems. Name the scale whenever you give a number. The script uses the Navy scale.

The rating drives what happens next: 1 to 2 needs no routine monitoring, 3 to 4 needs more information, 5 needs control. It also feeds the health risk rating and the monitoring priority; see `navy-exposure-strategy.md`. Where skin absorption adds materially to the dose, adjust the rating upward.

## 4. Acceptable, unacceptable, uncertain

Decide, then state the reason and the next step:

- **Acceptable**: the 95th percentile point estimate **and** the UTL95%,95% are both under the limit, so the two confidence intervals do not overlap; or an EER of 1 or 2, and sometimes 3 or 4 where confidence in both the profile and the limit is high. Next step: no routine profiling monitoring is generally needed, but keep the qualitative reassessment at the survey interval, and keep any monitoring a substance-specific standard requires.
- **Unacceptable**: the 95th percentile point estimate is over the limit, or an EER of 5, or any result at or above a ceiling, or a short-term limit exceeded. Next step: control the exposure (hierarchy of controls, PPE only as a stopgap), notify the people your program requires, review medical surveillance. Routine profiling monitoring usually stops, but keep what a standard requires, what is needed to pick a respirator protection factor, and what is needed after controls change.
- **Uncertain**: the 95th percentile is under the limit but the tolerance limit is over it, so the intervals overlap; or an EER of 3 or 4 with the upper tail approaching the limit; or the available information cannot predict whether overexposure will happen. Next step: gather more data, and consider interim controls meanwhile. Uncertain SEGs are monitored at least annually.

**Entering it in DOEHRS-IH:** there is no "uncertain" option. Record acceptable or unacceptable and mark **Needs More Data**. Say in the report which you chose and why.

**After new controls go in,** the SEG returns to uncertain until monitoring confirms the new profile.

Do not call a group acceptable on three results, and do not call it unacceptable on one result without checking sample validity (calibration, blanks, lab flags) first. A single result at or above the limit still gets flagged immediately and acted on while it is being verified.

**Critical SEGs** are those whose profile sits near but below the limit. They are the most likely to be misclassified, because a few higher-exposed workers can hide inside a group that looks acceptable. Target them for more sampling rather than treating them as settled.

## 5. TWA, STEL and ceiling

- **TWA** limits are averaged over the stated period (usually 8 hours). Add up concentration times minutes across the shift and divide by the reference period (`scripts/exposure_stats.py twa 0.8:240 0.2:180`). State what you assumed for unsampled time (zero, or the sampled average) and justify it; the script prints both. A full-shift sample should miss no more than about an hour of the shift.
- **STEL** is a 15-minute average that must not be exceeded even if the TWA is fine. Take the samples deliberately during the highest-exposure tasks, not at random. Excursions into the range between the 8-hour limit and the STEL should last no more than 15 minutes, happen no more than four times a day, and be at least 60 minutes apart.
- **Ceiling (C)** limits are never to be exceeded. Use direct-reading instruments, or a series of 15-minute samples during the periods of highest expected exposure, at least three per shift, taking the highest result as the estimate. Do not average a ceiling result into a TWA.
- **Excursion limit (EL)** is a 30-minute average; asbestos is the only agent that currently has one. Where an agent has an 8-hour limit but no STEL, excursions may go above three times the 8-hour limit for no more than 30 minutes in a day, and never above five times it, provided the 8-hour average stays within the limit.
- Take the averaging time, the STEL period and the excursion rules from the user's limit source, not from memory.

## 6. Extended work schedules

Limits assume an 8-hour day and 40-hour week. For long shifts a reduction factor adjusts the limit: `scripts/exposure_stats.py adjust --hours-day 12 --hours-week 60 --oel <limit>` prints both models the IHFOM gives (Ch. 3 para 5.b).

- **Brief and Scala** (Eq. 3-2, 3-3) accounts for the longer shift and the shorter recovery. Use the 7-day form only for a schedule that really covers all seven days.
- **The OSHA model** (Eq. 3-4, 3-5) accounts for the longer shift only, and is mandated in some standards, such as lead. It has an acute form and a cumulative form; where an agent is both, apply the more protective result.

Rules on any adjustment:
- **Never adjust a limit upward** for a short day or week.
- Never for a STEL, ceiling or excursion limit, and never for 24-hour continuous exposure.
- Not for a primary irritant: the irritation threshold does not depend on how long the shift is.
- Brief and Scala needs a systemic effect, and is skipped where the biological half-life is under about 3 hours or over 400.
- For a shift over 8 hours, the Navy samples the first 8 hours for comparison with the 8-hour limit and samples the extra time separately (Ch. 3 para 4.e).

Check what the limit source says about unusual schedules, and have the user confirm the approach with their IH program.

## 7. Mixtures

For several agents acting on the same organ or system, the additive index is the sum of each concentration over its limit (`scripts/exposure_stats.py mixture 20:100 5:50`). A sum over 1 means the mixture limit is exceeded. Check the limit source for each agent: some are not additive, some have synergy notes, and independent effects are compared separately.

## 8. Skin and other notations

A skin notation means dermal absorption can add to the dose: air monitoring alone can understate it, and biological monitoring (if a determinant exists) may be the better measure. Sensitizer and carcinogen notations change how low exposure should be kept and which program applies. Record each notation next to the limit and carry it into the recommendations.

## 9. Reporting numbers honestly

- Give units and the averaging time with every number.
- Give n and the date range of the data.
- State the limit used, its source and edition.
- Say "screening-level" wherever the statistics are.
- Never present an estimate (for example the unsampled period) as a measurement.
