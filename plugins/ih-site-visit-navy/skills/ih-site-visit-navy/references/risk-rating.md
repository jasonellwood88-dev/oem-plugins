# Risk rating, shop priorities and hazard abatement — Navy

Replaces the Army RAC method. **Two different systems are in play; do not mix them in one table.**

| What you are rating | System | Source |
|---|---|---|
| A health hazard (chemical, physical, biological agent, noise) | Exposure effect rating × health effect rating → **health risk rating**, 1 to 25 | IHFOM Ch. 4, Tables 4.2 to 4.4 |
| A safety deficiency that cannot be corrected immediately | **RAC 1 to 5** from hazard severity × mishap probability | DoDI 6055.01; OPNAV M-5100.23 Ch. 12 |

The Army's points-based health RAC (exposure points plus medical effects points giving an HHSC and an IPC) has no Navy counterpart. Do not use it, and do not report a "health RAC".

---

## 1. Health hazards: the IHFOM ratings

Full detail, including the acceptable / uncertain / unacceptable rules, is in the `exposure-assessment-navy` skill's `references/navy-exposure-strategy.md`. In report mode you need these four:

**Exposure effect rating (EER), 1 to 5** — from the 95th percentile of exposure, **with no credit for respirators**:

| EER | 95th percentile |
|---|---|
| 1 Negligible | No detectable exposure |
| 2 Low | Under 10% of the OEL |
| 3 Moderate | 10 to 50% of the OEL |
| 4 High | 50% of the OEL up to the OEL |
| 5 Very high | At or above the OEL |

**Health effect rating (HER), 1 to 5** — the health effect expected *if* exposure were at the OEL, so it does not depend on the measured exposure: 1 nuisance; 2 reversible effects of concern; 3 severe but reversible; 4 chronic irreversible; 5 acute life-threatening or disabling. The IHFOM maps these to the OSHA health-effect codes.

**Health risk rating (HRR) = EER × HER**, 1 to 25. This drives the priority for **putting controls in**.

**Uncertainty rating, 1 to 5** (1 = highest confidence), from confidence in the hazard and exposure characterization and confidence in the existing controls. **Exposure assessment priority (EAP) = HRR × uncertainty**, 1 to 125, drives the priority for **more monitoring**.

`exposure-assessment-navy`'s script does the arithmetic: `python3 scripts/exposure_stats.py priority --eer N --her N --uncertainty N`.

Report the EER and HRR for every significant hazard, and the EAP where you are recommending monitoring. Note in the report that these are Navy and DOEHRS-IH 1-to-5 scales, not the AIHA 0-to-4 scale and not a RAC.

---

## 2. Safety deficiencies: the DoD RAC

Used by every service, so this part of the Army skill carried over unchanged. The industrial hygienist **does not own it**: the command's safety and occupational health (SOH) office assigns the RAC to any identified or validated hazard that cannot be corrected immediately. What the IH does is describe the deficiency, cite the standard, and refer it so it reaches the abatement log.

### Hazard severity

| Code | Description |
|---|---|
| I | Death, permanent total disability, or loss of a facility or asset |
| II | Permanent partial disability, or major property damage |
| III | Lost-workday or compensable injury, or minor property damage |
| IV | Injury needing first aid or minor supportive treatment, a minimal threat to personnel or property, or a violation of a standard |

### Mishap probability

| Code | Description |
|---|---|
| A | Likely to occur immediately or in a short time |
| B | Probably will occur in time |
| C | Possibly will occur in time |
| D | Unlikely to occur in time |

### RAC matrix

| Severity \ Probability | A | B | C | D |
|---|---|---|---|---|
| **I** | 1 Critical | 1 Critical | 2 Serious | 4 Minor |
| **II** | 1 Critical | 2 Serious | 3 Moderate | 4 Minor |
| **III** | 2 Serious | 3 Moderate | 4 Minor | 5 Negligible |
| **IV** | 4 Minor | 4 Minor | 5 Negligible | 5 Negligible |

The lower the number, the higher the risk.

### What the RAC sets in motion (OPNAV M-5100.23 Ch. 12)

- **RAC 1, 2 or 3 that cannot be corrected immediately** is written up by the SOH office on **OPNAV 5100/12, SOH Deficiency Notice**, Section A. The workplace supervisor posts it at the hazard and keeps it posted, updated to show the abatement status and the interim controls, until the hazard is corrected.
- The official in charge of the operation takes prompt action and **completes Section B within 30 days** of the notice, stating what was done and whether the hazard is corrected. Interim protective measures go in while permanent abatement is pending.
- **RAC 1, 2 or 3 needing more than 30 days** goes into a formal hazard abatement plan recording: dates of identification; location; description with the applicable standard; the calculated or estimated RAC, with severity, probability of a single occurrence and annual personnel exposure cited separately; interim controls in effect; the abatement action with estimated cost and completion date; the abatement priority; and a closeout statement.
- **A hazard keeps the RAC it was first assigned** for the whole abatement period. It is not lowered because interim measures went in, and not raised to draw attention.
- RAC 1, 2 and 3 hazards found by higher echelon inspections or named in an OSHA notice of violation are documented in Risk Management Information (RMI) by the command that owns the risk. The same system may be used for RAC 4 and 5.
- Abatement projects are prioritized by an abatement priority number built from the RAC and a cost-effectiveness index.

Do not promise abatement deadlines by RAC number in a survey report. The 30-day figure above is the response on the deficiency notice, not a repair deadline, and the Navy sets no 90- or 180-day rule by RAC.

---

## 3. Shop priorities in DOEHRS-IH (IHFOM App. 2-D)

The shop priority sets how often the shop is surveyed. **Any shop not yet evaluated defaults to Priority 1.** The IH must document the rationale for classifying a shop as anything other than Priority 1.

| Priority | Minimum frequency | Shop description |
|---|---|---|
| **1** | Annual | Needs complex IH assessment or significant monitoring. Hazards poorly defined or poorly controlled, or the work environment or processes unstable. Exposure-based or OSHA-required occupational health exams recommended or required for chemical and physical hazards, mixed exposures, or where the IH recommends a respirator based on the exposure assessment. |
| **2** | Every 2 years (**3 years for all afloat command shops**) | Moderate to low hazard. Hazards well defined and controlled, environment and processes stable. No exposure-driven exam requirements other than annual audiograms. |
| **3** | Every 4 years | Primarily administrative work. Insignificant or no hazards, stable environment and processes, no occupational health exam requirements. |

**Exceptions that change the priority:** noise (exam codes 503 or 512), blood or body fluids (178), ionizing radiation (505), laser (506), animal-associated disease (207), hazardous drugs (110) and specialty exams do not by themselves force Priority 1. Weapons-qualification noise usually happens at a range away from the member's own work centre, so a shop is not pushed to Priority 2 when hearing conservation enrollment is solely for weapons qualification — those members are still recommended for audiometric testing and the hearing conservation program.

**Afloat:** all afloat command shops are designated Priority 2 and get a single combined command and shop-based periodic survey every 3 years (ALSAFE 16/002). Reserve Center shops are typically Priority 3 on a 4-year cycle, with consultation available sooner if industrial work, process changes or health concerns appear.

A shop's survey is **current** if the last survey completion date is within 12, 24 (36 afloat) or 48 months for Priority 1, 2 and 3 respectively.

---

## 4. Command hazard categories (IHFOM App. 2-C)

The command category sets the periodic survey report cycle; the shop priorities set which shops appear in it.

| Category | Periodic survey report frequency | Typical commands |
|---|---|---|
| **I — High hazard** | Annual, focused on Priority 1 shops plus any Priority 2 and 3 shops due that year | Naval shipyards, ship repair facilities, Fleet Readiness Centers, intermediate maintenance activities, public works centres, weapons stations, test centres and laboratories, medical centres and hospitals, MALS and Marine Corps Logistics Base maintenance centres, NSWC and NUWC |
| **II — Moderate hazard** | Every 2 years command-wide, with Priority 1 shops evaluated annually thereafter | Naval stations and air stations, Marine Corps bases and air stations, Marine Corps ground battalions, aviation squadrons, supply centres, EOD, NCIS, training commands, health clinics and branch clinics |
| **II — ships** | Every 3 years command-wide, all shops | All Navy and Military Sealift Command PM1 and PM4 ships and submarines |
| **III — Low hazard** | Every 4 years command-wide, with Priority 1 and 2 shops in a supplement | Reserve Centers and other activities with primarily office or classroom work |

---

## 5. Report timeliness

- **Initial (baseline) comprehensive survey report:** issue within **90 calendar days** of the last day of the walk-through.
- **Periodic IH survey (PIHS) report:** issue within **45 days** of the last day of the walk-through.
- The **survey completion date** is the date the cover letter is signed out. That is the date used for metrics, for the next periodic due date, and as the master schedule shop survey close date in DOEHRS-IH.

---

## Sources

- Navy and Marine Corps Force Health Protection Command. *Industrial Hygiene Field Operations Manual*, NMCFHPC M-6290.91, Ch. 2 and Appendices 2-A, 2-C, 2-D (7 Nov 2025), and Ch. 4 (7 Nov 2025).
- OPNAV M-5100.23, *Navy Safety and Occupational Health Manual* (20 Sep 2023), Ch. 12 Mishap Prevention and Hazard Abatement, and Ch. 9.
- DoDI 6055.01, *DoD Safety and Occupational Health Program* — the RAC matrix, reproduced in the *Department of the Navy Risk Management Guide* (2026), Table 1.
