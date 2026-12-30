#!/usr/bin/env python3
"""Exposure assessment arithmetic, Navy method. Python standard library only.

Follows the Navy IH Field Operations Manual (NMCFHPC M-6290.91), Ch. 3 Sampling
Procedures (7 Nov 25) and Ch. 4 Exposure Assessment Strategies (7 Nov 25).

Subcommands
  stats     lognormal summary of a SEG's results versus an OEL: 95th percentile point
            estimate, UTL95%,95%, exceedance fraction and its UCL, MVUE arithmetic mean,
            lognormality and trend checks, and the DOEHRS-IH exposure effect rating (1-5)
  priority  exposure effect rating x health effect rating -> health risk rating, then
            x uncertainty rating -> exposure assessment priority (1-125)
  twa       time-weighted average from (concentration, minutes) pairs
  mixture   additive-effects index for several agents (sum of C/OEL)
  adjust    OEL adjustment for an extended work schedule (Brief and Scala, and the OSHA
            acute and cumulative models)
  noise     noise dose to 8-hour TWA and continuous equivalent level; allowed exposure time
  sampsize  how many workers to sample from a group of N (chance of catching a high-exposure
            worker); the Navy target is 6 to 10 random samples per SEG
  minvol    minimum air volume and sample time so the lab's quantitation limit is small
            enough relative to the OEL
  pumpcheck pre- and post-calibration flow difference, and the adjusted overall precision
  sae       sampling and analytical error from analytical and pump coefficients of variation
  convert   convert a result reported as an element to the compound (molecular-weight ratio)

The OEL you pass in must come from the user's own current source, chosen by the Navy
hierarchy (OSHA PEL, then a Navy limit, then the ACGIH TLV where neither exists).
This script never supplies a limit.
Screening-level statistics: the industrial hygienist's professional judgment decides, and
DOEHRS-IH is the system of record. Say so in the report.
"""
import argparse, math, sys
from math import comb
from statistics import NormalDist, mean, stdev

N = NormalDist()
ND_DIVISOR = math.sqrt(2)  # IHFOM Ch. 4 para 2.d and 4.e.(5)(b)3.c: always divide by sqrt(2)

EER_TABLE = [
    (5, "Very High", "at or above the OEL"),
    (4, "High", "50% of the OEL up to the OEL"),
    (3, "Moderate", "10 to 50% of the OEL"),
    (2, "Low", "under 10% of the OEL"),
    (1, "Negligible", "no detectable exposure"),
]


def parse_results(tokens):
    """Tokens like 0.42 or <0.05 (non-detect at that limit). Returns [(value, is_nondetect)]."""
    vals = []
    for t in tokens:
        t = t.strip().rstrip(",")
        if not t:
            continue
        if t.startswith("<"):
            vals.append((float(t[1:]), True))
        else:
            vals.append((float(t), False))
    return vals


def eer(x95, oel, all_nondetect=False):
    """DOEHRS-IH exposure effect rating, 1 to 5, from the 95th percentile point estimate.

    IHFOM Ch. 4 Table 4.2. Rated without credit for respirators.
    """
    if all_nondetect:
        return 1, "Negligible", "no detectable exposure"
    r = x95 / oel
    if r >= 1.0:
        return EER_TABLE[0]
    if r >= 0.5:
        return EER_TABLE[1]
    if r >= 0.10:
        return EER_TABLE[2]
    return EER_TABLE[3]


def mvue_mean(mu, s2, n):
    """Minimum variance unbiased estimate of the arithmetic mean of a lognormal distribution.

    exp(mean of logs) x psi_m(s^2 / 2), Finney's series with m = n - 1.
    IHFOM Ch. 4 para 2.p: the MVUE is the preferred estimate of the arithmetic mean, which is
    the right average for cumulative exposure.
    """
    m = n - 1
    t = s2 / 2.0
    term = 1.0
    total = 1.0
    for j in range(1, 60):
        denom = m ** j * math.factorial(j)
        for i in range(1, j):
            denom *= (m + 2 * i)
        term = (m - 1) ** (2 * j - 1) * t ** j / denom
        total += term
        if abs(term) < 1e-12 * abs(total):
            break
    return math.exp(mu) * total


def utl(mu, sd, n, p=0.95, conf=0.95):
    """Upper tolerance limit on the lognormal p-th percentile (Natrella approximation)."""
    zp, zg = N.inv_cdf(p), N.inv_cdf(conf)
    a = 1 - zg ** 2 / (2 * (n - 1))
    b = zp ** 2 - zg ** 2 / n
    k = (zp + math.sqrt(zp ** 2 - a * b)) / a
    return math.exp(mu + k * sd), k


def normal_scores(n):
    """Blom plotting positions as normal scores, for a probability-plot correlation."""
    return [N.inv_cdf((i + 1 - 0.375) / (n + 0.25)) for i in range(n)]


def pearson(xs, ys):
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else float("nan")


def lognormality_r(ln_values):
    """Probability-plot correlation of the log-transformed data (descriptive, not a test)."""
    s = sorted(ln_values)
    return pearson(s, normal_scores(len(s)))


def trend_check(values):
    """Spearman rank correlation of result against collection order, with a t approximation.

    IHFOM Ch. 4 para 4.e.(5)(b)5: plot results in the order taken and look for a trend; a
    trend means the exposure population was not stationary and the data cannot be pooled.
    """
    n = len(values)
    order = list(range(1, n + 1))
    ranks = [0.0] * n
    for rank, idx in enumerate(sorted(range(n), key=lambda i: values[i]), start=1):
        ranks[idx] = float(rank)
    rs = pearson([float(o) for o in order], ranks)
    if n > 2 and abs(rs) < 1:
        t = rs * math.sqrt((n - 2) / (1 - rs ** 2))
    else:
        t = float("nan")
    return rs, t


def cmd_stats(a):
    vals = parse_results(a.results)
    n = len(vals)
    nd = sum(1 for _, is_nd in vals if is_nd)
    if n < 3:
        sys.exit("Need at least 3 results for any statistics. The Navy target is 6 to 10 random samples per SEG (IHFOM Ch. 4 para 4.e.(4)(b)2.b).")
    if any(v <= 0 for v, _ in vals):
        sys.exit("Results must be positive numbers.")
    if a.dba:
        sys.exit("Noise levels in dBA are normally distributed, not lognormal (IHFOM Ch. 4 para 4.e.(5)(b)4). Do not run this subcommand on dBA values. Noise dose in percent is lognormal, so run that instead, or use the 'noise' subcommand to convert.")
    plain = [v for v, is_nd in vals]
    if not a.dba and all(60 <= v <= 140 for v in plain) and 80 <= a.oel <= 140:
        print("WARNING: these look like noise levels in dBA. dBA values are normally distributed, not lognormal, so this subcommand does not apply to them (IHFOM Ch. 4 para 4.e.(5)(b)4). Use percent dose, or the 'noise' subcommand. Continuing in case the units are something else.\n")

    if nd == n:
        print(f"All {n} results are non-detects. Report as below the limit of detection and compare the LOQ itself with the OEL; no statistics.")
        print("If the concentration LOQ is not well below the OEL, the method was not sensitive enough: resample with a more sensitive method or a larger volume (IHFOM Ch. 3 para 7).")
        print("Exposure effect rating 1 (Negligible), if the LOQ supports it.")
        return

    xs = [v / ND_DIVISOR if is_nd else v for v, is_nd in vals]
    ln = [math.log(x) for x in xs]
    mu, sd = mean(ln), stdev(ln)
    gm, gsd = math.exp(mu), math.exp(sd)
    x95 = math.exp(mu + N.inv_cdf(0.95) * sd)
    am = mvue_mean(mu, sd ** 2, n)
    u, k = utl(mu, sd, n)
    # Exceedance fraction and a one-sided 95% upper confidence limit (delta-method approximation).
    z = (math.log(a.oel) - mu) / sd if sd > 0 else float("inf")
    exceed = 1 - N.cdf(z)
    se_z = math.sqrt(1.0 / n + z ** 2 / (2 * (n - 1)))
    exceed_ucl = 1 - N.cdf(z - N.inv_cdf(0.95) * se_z)
    rating, label, desc = eer(x95, a.oel)
    r_ln = lognormality_r(ln)
    rs, t_trend = trend_check(xs)

    print(f"n = {n}  ({nd} non-detect{'s' if nd != 1 else ''})   units as entered;  OEL = {a.oel:g}")
    if nd:
        print(f"Non-detects divided by sqrt(2) per IHFOM Ch. 4; the adjusted values are no longer 'less than' values")
    print(f"Range                         {min(x for x in xs):.4g} to {max(x for x in xs):.4g}")
    print(f"Geometric mean (GM)           {gm:.4g}")
    print(f"Geometric std dev (GSD)       {gsd:.3g}")
    print(f"Arithmetic mean (MVUE)        {am:.4g}   (use for cumulative exposure)")
    print(f"95th percentile point est.    {x95:.4g}   = {x95 / a.oel * 100:.0f}% of OEL")
    print(f"UTL 95%,95%                   {u:.4g}   = {u / a.oel * 100:.0f}% of OEL   (k = {k:.2f})")
    print(f"Exceedance fraction           {exceed * 100:.1f}% of shifts above the OEL  (95% UCL {exceed_ucl * 100:.1f}%)")
    print(f"Exposure effect rating (EER)  {rating} ({label}): {desc}")
    print(f"Lognormality check            probability-plot r = {r_ln:.3f}")
    print(f"Trend check (order collected) Spearman rs = {rs:.2f}" + (f", t = {t_trend:.2f}" if t_trend == t_trend else ""))

    # Assessment, IHFOM Ch. 4 para 4.e.(5)(c)
    if x95 > a.oel:
        verdict = "UNACCEPTABLE: the 95th percentile point estimate exceeds the OEL. Control the exposure."
    elif u > a.oel:
        verdict = "UNCERTAIN: the 95th percentile is under the OEL but the UTL95%,95% is over it. In DOEHRS-IH there is no 'uncertain' choice: record acceptable or unacceptable with Needs More Data."
    else:
        verdict = "ACCEPTABLE: both the 95th percentile point estimate and the UTL95%,95% are under the OEL."
    print("ASSESSMENT:", verdict)

    notes = []
    if nd / n >= 0.5:
        notes.append("Half or more of the results are non-detects: adjust the sampling protocol to get results above the LOD if possible (IHFOM Ch. 4 para 4.e.(5)(b)3.c).")
    if n < 6:
        notes.append("n < 6: this is a semi-quantitative assessment, not a quantitative one. Six samples is the Navy minimum for reasonable certainty.")
    if n > 10:
        notes.append("n > 10: more than 10 samples adds little certainty per sample. If the data are very variable, check whether the SEG needs splitting instead.")
    if gsd > 3:
        notes.append("GSD > 3: the SEG may be wrongly defined or the process out of control. Review the grouping; if appropriate, regroup the data into two or more SEGs and collect what each then needs (IHFOM Ch. 4 para 4.e.(5)(b)7.b).")
    if r_ln < 0.95:
        notes.append(f"Probability-plot r = {r_ln:.3f} is on the low side, so the data may not be lognormal (a small sample often gives a lower r, so this is weaker evidence at n = {n}). Run the Shapiro-Wilk (W) test in DOEHRS-IH or a statistics package for a real answer. If it fails, the SEG is probably wrongly defined or the population was not stationary: regroup the data, do not discard it.")
    if abs(rs) >= 0.6 and n >= 6:
        notes.append("The results trend with collection order: the exposure population may not have been stationary. Split the data at the change and assess the periods separately (IHFOM Ch. 4 para 4.e.(5)(b)5).")
    if 0.5 <= x95 / a.oel <= 1.0:
        notes.append("This is a critical SEG: its profile is near but below the OEL, so it is the most likely to be misclassified. Target it for more monitoring.")
    for t in notes:
        print("NOTE:", t)
    print("Screening statistics: lognormal, random and representative sampling assumed; the responsible industrial hygienist decides, and the assessment belongs in DOEHRS-IH.")


def cmd_priority(a):
    hrr = a.eer * a.her
    eap = hrr * a.uncertainty
    print(f"Exposure effect rating (EER)  {a.eer}   (1 negligible to 5 very high; from the 95th percentile, no respirator credit)")
    print(f"Health effect rating (HER)    {a.her}   (1 nuisance to 5 acute life-threatening, at the OEL)")
    print(f"Health risk rating (HRR)      {hrr}   = EER x HER, 1 to 25; drives priority for instituting controls")
    print(f"Uncertainty rating            {a.uncertainty}   (1 highest confidence to 5 lowest, from confidence in the characterization and in the controls)")
    print(f"Exposure assessment priority  {eap}   = HRR x uncertainty, 1 to 125; drives priority for more monitoring")
    print("IHFOM Ch. 4 Tables 4.2 to 4.6. Sufficient monitoring lowers the uncertainty rating and so the priority.")
    print("The EAP is a rough guide only: a high EER with a low HER gives the same HRR as the reverse, so weigh the assessment itself and professional judgment above the number.")


def cmd_twa(a):
    pairs = []
    for s in a.pair:
        c, m = s.split(":")
        pairs.append((float(c), float(m)))
    total_min = sum(m for _, m in pairs)
    ref = a.hours * 60
    num = sum(c * m for c, m in pairs)
    print(f"Sampled time: {total_min:.0f} min of {ref:.0f} min work shift ({a.hours:g} h)")
    if total_min < ref:
        gap = ref - total_min
        print(f"Unsampled {gap:.0f} min.")
        print(f"TWA assuming zero exposure when unsampled (IHFOM Eq. 3-1a):      {num / ref:.4g}")
        print(f"TWA assuming the sampled average when unsampled (Eq. 3-1b):      {num / total_min:.4g}")
        print("Record on the sampling form which assumption you used and why. Equation 3-1b is the conservative one, biased in the worker's favour; zero exposure needs field observation to support it (lunch off site, operation finished).")
        if gap > 60 and a.hours <= 8:
            print("NOTE: a full-shift sample should miss no more than about 1 hour of the shift (IHFOM Ch. 3 para 4.c.(3)(a)).")
    else:
        print(f"TWA = {num / ref:.4g}")
    print("Compare STEL and ceiling results separately; they are never averaged into the TWA. For a shift over 8 hours, the Navy samples the first 8 hours for comparison with the 8-hour OEL and samples the extra hours separately (Ch. 3 para 4.e).")


def cmd_mixture(a):
    tot = 0.0
    for s in a.agent:
        c, l = s.split(":")
        r = float(c) / float(l)
        tot += r
        print(f"  C/OEL = {float(c):g}/{float(l):g} = {r:.3f}")
    print(f"Sum = {tot:.3f}  ->  {'EXCEEDS 1: the mixture exceeds its OEL' if tot > 1 else 'at or below 1'}")
    print("IHFOM Ch. 3 para 5.c. Valid only for agents with additive effects. Agents with independent biological actions must not be combined: compare each with its own OEL. Synergistic effects are handled case by case, with caution.")


def cmd_adjust(a):
    h, w, oel = a.hours_day, a.hours_week, a.oel
    print("Brief and Scala model (IHFOM Ch. 3 Eq. 3-2 and 3-3), for extended shifts only:")
    if h <= 7 and not (w and w > 35):
        print(f"  {h:g} h/day is not an extended shift. An OEL is NEVER adjusted upward for a short day or week (Ch. 3 para 5.b.(1)(a)4).")
    d = (8 / h) * ((24 - h) / 16)
    print(f"  Daily ({h:g} h/day):   factor {d:.3f}" + (f"   adjusted OEL {oel * d:.4g}" if oel else ""))
    if w:
        ww = (40 / w) * ((168 - w) / 128)
        print(f"  7-day week ({w:g} h/week): factor {ww:.3f}" + (f"   adjusted OEL {oel * ww:.4g}" if oel else ""))
        print("  Use the weekly form only when the schedule covers all 7 days of the week; otherwise use the daily form.")
    print("\nOSHA model (Eq. 3-4 and 3-5), mandated in some standards such as lead; adjusts for the longer shift only, not for lost recovery time:")
    acute = 8 / h
    print(f"  Acute hazard:      factor {acute:.3f}" + (f"   adjusted OEL {oel * acute:.4g}" if oel else ""))
    if w:
        cumulative = 40 / w
        print(f"  Cumulative hazard: factor {cumulative:.3f}" + (f"   adjusted OEL {oel * cumulative:.4g}" if oel else ""))
        print("  If the agent is both, calculate both and apply the more protective limit.")
    print("\nLimits on any adjustment (IHFOM Ch. 3 para 5.b):")
    print("  - Never for a STEL, ceiling or excursion limit, and never for 24-hour continuous exposure.")
    print("  - Not for a primary irritant: the irritation threshold does not depend on how long the shift is.")
    print("  - Brief and Scala needs a systemic effect, and is skipped where the biological half-life is under about 3 hours or over 400; day-to-day accumulation mostly matters for half-lives of 6 to 200 hours.")
    print("  - Check what the limit's own source says about unusual schedules, and confirm the approach with your IH program.")


def cmd_noise(a):
    if a.dose is not None:
        if a.dose <= 0:
            sys.exit("Dose must be greater than 0%.")
        twa = 85 + 10 * math.log10(a.dose / 100)
        print(f"8-hour TWA (IHFOM Eq. 5-2)            {twa:.1f} dBA   from a {a.dose:g}% dose")
        if a.hours:
            la = 85 + 10 * math.log10(a.dose / (12.5 * a.hours))
            print(f"Continuous equivalent level over {a.hours:g} h   {la:.1f} dBA  (Eq. 5-1)")
        print(f"{'At or above' if twa >= 85 else 'Below'} the DoD criterion level of 85 dBA as an 8-hour TWA" + (" (enroll in hearing conservation)" if twa >= 85 else ""))
    if a.level is not None:
        t = 8 * 2 ** ((85 - a.level) / 3)
        print(f"Allowed exposure time at {a.level:g} dBA        {t:.2f} h   (Eq. 5-5, 3 dB exchange rate)")
    if a.dose is None and a.level is None:
        sys.exit("Give --dose (percent) or --level (dBA), or both.")
    print("DoD criterion: 85 dBA as an 8-hour TWA in 24 hours, 140 dB peak for impulse noise, 3 dB exchange rate; exposure is assessed without credit for hearing protection (IHFOM Ch. 5; DoDI 6055.12).")
    print("Noise dose in percent is lognormal, but dBA values are normal: do not put dBA into the 'stats' subcommand. For impulse noise, report range, mean, standard deviation and the 95th percentile, and compare the 95th percentile with the limit (Ch. 5 App. 5-A).")


def cmd_sampsize(a):
    N_ = a.group
    k = max(1, math.ceil(N_ * a.top))
    print(f"Navy target: 6 to 10 random samples per SEG. Six is the minimum for a quantitative assessment; over 10 adds little (IHFOM Ch. 4 para 4.e.(4)(b)2.b).")
    if N_ <= 6:
        print(f"Group of {N_}: sample all of them, on randomly chosen days, until there are at least 6 results.")
    for n in range(1, N_ + 1):
        p = 1 - comb(N_ - k, n) / comb(N_, n) if N_ - k >= n else 1.0
        if p >= a.confidence:
            print(f"Older worst-case approach, for comparison: {n} of {N_} randomly chosen workers would give {a.confidence * 100:.0f}% confidence of including at least one of the highest-exposed {a.top * 100:.0f}% ({k} worker{'s' if k != 1 else ''}). The Navy strategy deliberately replaces this with the 6 to 10 random samples above, which cost far less and describe the whole distribution rather than only its top.")
            break
    else:
        print(f"Older worst-case approach, for comparison: it would take all {N_} workers.")
    print("Randomize the days and shifts as well as the workers, over a period long enough to show the real variation but short enough that the process does not change (IHFOM Ch. 4 para 4.e.(4)(b)2.b.(1)). For a rare process, sample every time it runs.")
    print("STEL and ceiling samples are taken deliberately during the highest-exposure tasks, not at random: at least three measurements per shift for a ceiling, and the highest result is the estimate (Ch. 3 para 4.c).")


def cmd_minvol(a):
    v = a.loq / (a.oel * a.fraction)
    print(f"Minimum air volume (IHFOM Eq. 3-7) = LOQ / (OEL x fraction) = {a.loq:g} ug / ({a.oel:g} mg/m3 x {a.fraction:g}) = {v:.4g} L")
    if a.flow:
        print(f"Required sample time (Eq. 3-8) = {v:.4g} L / {a.flow:g} L/min = {v / a.flow:.0f} min")
    print(f"This volume puts the sample at the LOQ when the air is at {a.fraction * 100:g}% of the OEL. Aim for a concentration LOQ about one-tenth of the OEL.")
    print("Check the sampling guide's recommended flow rate and volume: they are set so results land between about 0.1 and 2 times the OEL, meet the LOQ, and avoid breakthrough or overload. Go low in the range when you expect high concentrations or dust, high when you expect much less than the OEL; above the recommended range needs an approved plan.")
    print("Beware of a 'less than' result for a metal in an ICP scan that the process does not use: it says nothing about exposure to that metal (Ch. 3 para 7).")


def cmd_pumpcheck(a):
    diff = abs(a.post - a.pre) / a.pre * 100
    low = min(a.pre, a.post)
    print(f"Pre {a.pre:g} L/min, post {a.post:g} L/min -> difference {diff:.1f}%")
    if diff <= 5:
        print(f"Within 5%. Report the volume using the lower flow rate, {low:g} L/min (IHFOM Ch. 3 para 10.a).")
    else:
        print("Over 5%: the pump may be faulty. Check the battery first, then have it repaired, and retest before use.")
        print("The sample may still be usable for screening if the extra error keeps the method within +/- 25% accuracy at the OEL, at 95% confidence.")
        if a.srt is not None:
            extra = (diff - 5) / 100
            adj = math.sqrt(a.srt ** 2 + extra ** 2)
            print(f"Adjusted overall precision = sqrt({a.srt:g}^2 + {extra:.3f}^2) = {adj:.3f}  (about +/- {adj * 1.96 * 100:.0f}% at 95% confidence, before method bias)")
            print("The method's own precision already includes +/- 5% pump error, so only the excess is added. Accuracy also depends on the method's bias; see the NIOSH manual.")
        else:
            print("Pass --srt <overall precision from the method> to see the adjusted precision.")


def cmd_sae(a):
    sae = math.sqrt(a.cv_analytical ** 2 + a.cv_pump ** 2) * 1.645
    print(f"SAE = sqrt(CVa^2 + CVp^2) x 1.645 = {sae:.4f}  ({sae * 100:.1f}%)   [CVa={a.cv_analytical:g}, CVp={a.cv_pump:g}]")
    if a.result is not None and a.oel:
        y = a.result / a.oel
        print(f"Result/OEL (Y) = {y:.3f};  Y - SAE = {y - sae:.3f};  Y + SAE = {y + sae:.3f}")
        if y - sae > 1:
            print("Exceeds the OEL with 95% confidence (one-sided) on this convention.")
        elif y + sae <= 1:
            print("Under the OEL with 95% confidence (one-sided) on this convention.")
        else:
            print("Within the error band around the OEL: not conclusive from this single result.")
    print("Ask the laboratory for the analytical CV of your method; use 0.05 for the pump if unknown. Confirm with your IH program how it applies measurement error to a compliance decision.")


def cmd_convert(a):
    print(f"Result as compound = {a.result:g} x ({a.mw_compound:g} / {a.mw_element:g}) = {a.result * a.mw_compound / a.mw_element:.4g}")
    print("Check which form the OEL applies to, and record the inspirable fraction (respirable, thoracic, inhalable or total) that the OEL names.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("stats")
    s.add_argument("--oel", type=float, required=True, help="occupational exposure limit, same units as the results")
    s.add_argument("--dba", action="store_true", help="declare that the results are noise levels in dBA (refused: dBA data are not lognormal)")
    s.add_argument("results", nargs="+", help="results in the order collected; prefix non-detects with <, e.g. <0.05")
    s.set_defaults(f=cmd_stats)

    r = sp.add_parser("priority")
    r.add_argument("--eer", type=int, required=True, choices=range(1, 6), help="exposure effect rating 1-5")
    r.add_argument("--her", type=int, required=True, choices=range(1, 6), help="health effect rating 1-5")
    r.add_argument("--uncertainty", type=int, required=True, choices=range(1, 6), help="uncertainty rating 1-5")
    r.set_defaults(f=cmd_priority)

    t = sp.add_parser("twa")
    t.add_argument("pair", nargs="+", help="conc:minutes, e.g. 0.8:240")
    t.add_argument("--hours", type=float, default=8.0, help="length of the work shift (default 8)")
    t.set_defaults(f=cmd_twa)

    m = sp.add_parser("mixture")
    m.add_argument("agent", nargs="+", help="conc:oel, e.g. 20:100")
    m.set_defaults(f=cmd_mixture)

    j = sp.add_parser("adjust")
    j.add_argument("--hours-day", type=float, required=True)
    j.add_argument("--hours-week", type=float)
    j.add_argument("--oel", type=float)
    j.set_defaults(f=cmd_adjust)

    nz = sp.add_parser("noise")
    nz.add_argument("--dose", type=float, help="dosimeter read-out, percent dose")
    nz.add_argument("--hours", type=float, help="sampling time in hours, for the continuous equivalent level")
    nz.add_argument("--level", type=float, help="sound level in dBA, for the allowed exposure time")
    nz.set_defaults(f=cmd_noise)

    z = sp.add_parser("sampsize")
    z.add_argument("group", type=int)
    z.add_argument("--top", type=float, default=0.10)
    z.add_argument("--confidence", type=float, default=0.90)
    z.set_defaults(f=cmd_sampsize)

    v = sp.add_parser("minvol")
    v.add_argument("--loq", type=float, required=True, help="analytical limit of quantitation, micrograms")
    v.add_argument("--oel", type=float, required=True, help="limit in mg/m3")
    v.add_argument("--fraction", type=float, default=0.1, help="expected air level as a fraction of the OEL (default 0.1)")
    v.add_argument("--flow", type=float, help="sample flow rate in L/min, to get the required sample time")
    v.set_defaults(f=cmd_minvol)

    pc = sp.add_parser("pumpcheck")
    pc.add_argument("--pre", type=float, required=True, help="pre-calibration flow, L/min")
    pc.add_argument("--post", type=float, required=True, help="post-calibration flow, L/min")
    pc.add_argument("--srt", type=float, help="overall precision of the method, from the NIOSH or OSHA method")
    pc.set_defaults(f=cmd_pumpcheck)

    s2 = sp.add_parser("sae")
    s2.add_argument("--cv-analytical", type=float, required=True)
    s2.add_argument("--cv-pump", type=float, default=0.05)
    s2.add_argument("--result", type=float)
    s2.add_argument("--oel", type=float)
    s2.set_defaults(f=cmd_sae)

    c = sp.add_parser("convert")
    c.add_argument("result", type=float)
    c.add_argument("--mw-compound", type=float, required=True)
    c.add_argument("--mw-element", type=float, required=True)
    c.set_defaults(f=cmd_convert)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
