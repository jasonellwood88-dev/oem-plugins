# Army → Navy conversion inventory

Status: **all five skills converted.** command-risk-brief-navy is complete except the written-correspondence renderer (blocked on SECNAV M-5216.5, see below). Remaining: plugin renames, marketplace and README polish.
Scope: the nine original plugins in this fork (the later oem-clinical-evaluation plugin has no Army citations). Search covered every `.md`, `.py`, `.json` and `.csv` file.

Section 2 combines two kinds of evidence. **Read** = checked in a copy of the document you supplied on 30 December 2026 (page numbers are PDF pages). **Found** = seen only in search results the same day, because the Navy's websites refused automated access; read the document before a skill cites a paragraph or limit from it.

---

## 1. Workload by skill

| Skill | Army-specific load | What changes |
|---|---|---|
| **ih-site-visit-navy** | *Done, 30 Dec 2026, version 0.2.0.* | Rewritten on IHFOM Ch. 2 and App. 2-A to 2-E plus OPNAV M-5100.23. `rac-tables.md` deleted and replaced by `risk-rating.md`; report template rebuilt on App. 2-A; shipboard and corrosion control hazard prompts added. |
| **osha-standard-referencer-navy** | Heavy (`army-overlay.md` 43 refs, SKILL.md 18) | Replace `army-overlay.md` with a `navy-overlay.md`; Level 3 of the workflow points to it. Add the ashore/afloat split and the Medical Surveillance Matrix. |
| **command-risk-brief-navy** | *Mostly done, 30 Dec 2026, version 0.2.0.* | Risk scales, RM levels, HPCON authority and the worked example converted; `assets/navy-rac-matrix.json` added. **Open:** the naval letter renderer. `scripts/build_memo.py` still builds the Army AR 25-50 memo and is labelled as not the Navy path; the Navy letter is built with the `docx` skill from a structure whose page geometry is unverified. |
| **exposure-assessment-navy** | *Done, 30 Dec 2026, version 0.2.0.* | Rebuilt on IHFOM Ch. 3 and 4. New `navy-exposure-strategy.md`; EER 1 to 5 in place of AIHA 0 to 4; script rewritten. The DCPH-A guide is kept as a secondary source, with the IHFOM governing. |
| **field-epi-investigation-navy** | Light in the skill, ~30 refs inside source documents | Skill text: "installation commander", Army toolkit notes. The communicable-disease toolkit files are copies of an **Army source document** (DCPH-A phone numbers, "Soldiers at FTX"); recommend leaving them intact as sources and adding a Navy contacts note (NEPMUs) rather than editing them. AFRME and DRSi are DoD-wide and stay. |
| cerc-crisis-communicator | None | No change. |
| hseep-exercise-cycle | None | No change (FEMA/HSEEP is federal). |
| humanitarian-response | None (one false hit: "Salvation Army") | No change. |
| rca | None | No change. |

---

## 2. Proposed mapping

### Programs and regulations

**Status:** *Read* and *Found* as above. *Open* = a detail is unsettled. *None found* = no Navy equivalent located.

| Army (current text) | Navy replacement | Status | Notes |
|---|---|---|---|
| DA Pam 40-503: program authority | **OPNAV M-5100.23** (20 Sep 2023; CH-3 of 18 Jun 2024), Ch. 8 Occupational Health; policy in OPNAVINST 5100.23H (5 Jun 2020) | Read (manual) / Found (policy) | Shore commands, including those supporting Marine Corps commands. Section B chapters use a "B" prefix, e.g. B0802. |
| DA Pam 40-503: ships | **OPNAVINST 5100.19F** (5 May 2019), Ch. A3 (surveys, surveillance) and A4 (hazard control) | Read | The December 2026 Medical Matrix still cites 5100.19F, so treat it as current despite an index calling it inactive. It cites older editions (5100.23G, DoD 6055.05-M). |
| DA Pam 40-503: survey method, SEGs, sampling, report format | **IH Field Operations Manual (IHFOM), NMCFHPC M-6290.91**, 3rd ed. (June 2026): Ch. 2 surveys, Ch. 4 exposure assessment (both 7 Nov 2025) | Read (Ch. 2, 4) | Other chapters: 3 sampling, 5 noise, 6 ventilation, 7 asbestos monitoring, 9 respiratory protection, 13 indoor environment, 14 ergonomics, 15 blast. You have the full set; read each when a skill needs it. |
| DA Pam 40-503: medical surveillance | **DoDM 6055.05** (27 Jul 2022, Change 1 of 5 Apr 2024), then the **Medical Matrix, NMCFHPC-M OM 6260, Edition 13** (letter 1 May 2026; copy dated December 2026) | Read (relevant sections) | Edition 13 replaces the older NMCPHC-TM versions other manuals still cite. Cleared for public release. |
| DA Pam 40-503 para 1-8, exposure-limit order | M-5100.23 para B0104b | Read | Different from the Army; see "Confirmed rules". |
| DA Pam 40-503 App D, shop priority codes | M-5100.23 paras B0802e, f, j; IHFOM App. 2-C and 2-D | Read | Different from the Army; see "Confirmed rules". |
| DA Pam 40-503 App E, RAC tables | Ashore: **DON Risk Management Guide (2026)** Table 1, p. 20, credited to DoDI 6055.01. Afloat: 5100.19F para A4-5f. Policy: OPNAVINST 3058.1 | Read (3058.1 itself not seen) | One matrix each, not the Army's three methods. They differ in two cells; see below. OPNAVINST 3500.39 is confirmed cancelled by 3058.1 (Guide p. 3), though both safety manuals still cite it. |
| AR 40-5, Preventive Medicine | **NAVMED P-5010**, Manual of Naval Preventive Medicine | Found | Issued chapter by chapter, each with its own date. |
| AR 385-10, Safety Program | **SECNAVINST 5100.10L** and M-5100.23 | Found / Read | Mishaps: OPNAVINST 5102.1E (Found) and OPNAV M-5102.1 = MCO 5100.29C Vol 9, 27 Sep 2021 (Read, reporting and records). In DHA facilities also **DHA-AI 6055.01** (25 Apr 2022; Read) with DHA Form 172. |
| AR 40-501, Medical Fitness | **MANMED (NAVMED P-117), Chapter 15** (through Change 168) | Read (arts. 15-1 to 15-4, 15-24, 15-104, 15-107) | Special duty standards (aviation, diving, submarine) are indexed, not summarized. Civilians: 5 CFR 339 and DoDM 6055.05 Section 6 (Read). |
| MEDCOM Reg 40-36 and policy memos | **BUMEDINST 5100.13G** (22 Jan 2025) | Read | M-5100.23 still cites 5100.13F, which 13G cancels. |
| DA Pam 40-501, Hearing | M-5100.23 **Ch. 18**; 5100.19F **Ch. B4**; BUMEDINST 5100.13G encl. (3); DoDI 6055.12; NMCPHC-TM 6260.51.99-3 | Read (first four) / Found | |
| DA Pam 40-21, Ergonomics | M-5100.23 **Ch. 23** | Read (heading, RAC rule) | |
| AR 11-34, Respiratory Protection | M-5100.23 **Ch. 15**; 5100.19F **Ch. B6**; DoDM 6055.05 para 6.12 | Read | Exam program: Matrix 716. Ignore the 2014 "Ch. 9" medical-evaluation article; the June 2026 IHFOM has a new Ch. 9 (Mar 2026), not yet read. |
| TB MED 513, Asbestos | M-5100.23 **Ch. 17**; 5100.19F **Ch. B1** | Read (headings) | |
| Lead (DA Pam 40-503 para 4-10) | DoDM 6055.05 para 5.9 and Table 2; M-5100.23 **Ch. 21**; 5100.19F **Ch. B10** | Read | Stricter than OSHA; see "Confirmed rules". |
| TB MED 507 / TC 4-02.1, Heat | **NAVMED P-5010-3** (15 Aug 2023); 5100.19F **Ch. B2** (shipboard PHEL curves) | Read (heat; cold reporting only) | M-5100.23 has no general heat chapter; heat appears in Ch. 26 for emergency responders. |
| Non-ionizing radiation | **DoDI 6055.11** (12 May 2021); M-5100.23 **Ch. 22**; 5100.19F **Ch. B9** | Read (scope) | New row. |
| Reasonable accommodation (civilians) | **DHA-AI 1020.01** (2 Nov 2020) | Read (scope) | New row. DHA civilians only; excludes service members and contractors. DON civilians outside DHA need a DON source. |
| DA Pam 40-11, TB program | **BUMEDINST 6224.8D** (26 May 2026) | Read | Military and civil service mariners. Civilians: Matrix C7.4, CDC, OSHA. |
| Army Medical Department radiation program | **NAVMED P-5055** (Feb 2011, Change 2 of 2 Dec 2022) | Read (Ch. 2, dose limits in Ch. 4) | Requires exams that DoDM 6055.05 calls unnecessary; see conflicts. |
| AR 25-50, Correspondence | **SECNAV M-5216.5** (June 2015; a change dated 16 May 2018), memorandums in Ch. 10 | Found | Template and script must change too. |
| TB MED 510, Waste anesthetic gases | Medical Matrix program 108, Anesthetic Gases (p. 238) | Read | Exam content only, annual. No Navy exposure limit or control instruction found; use NIOSH and OSHA guidance. |
| AR 700-48, Depleted uranium | DoD Health Affairs policy 03-012 and USD(P&R) policy 04-004 | Read (cited in DoDM 6055.05 para 5.11) | For EOD: no routine bioassay; biomonitoring after a specific exposure. |
| Army reportable-event wording | **BUMEDINST 6220.12D** | Found | Works with DRSi, which stays. |

### Confirmed rules to build from

**Exposure limits** (M-5100.23 para B0104b, p. 45-46)
1. OSHA PEL.
2. Navy-developed or adopted limits. Where OSHA and the Navy both have one, use the more stringent.
3. ACGIH TLV where neither exists, as a best practice. Where the PEL is less stringent than the TLV, report the TLV too, but the PEL stays the legally binding standard.
4. Professional judgment may add others, such as Cal/OSHA, NIOSH REL and OARS WEEL.

**Survey frequency** (M-5100.23 para B0802, p. 140, 143; 5100.19F para A3-5, p. 40-41)

| Priority | Ashore | Afloat |
|---|---|---|
| 1, high hazard | Annually | |
| 2, moderate | Every 2 years | Every 3 years |
| 3, low | Every 4 years (the skill's Army table says 3) | |

- Unsurveyed industrial shops default to Priority 1. Reserve Center shops are all Priority 3.
- 5100.19F gives one 3-year cycle for ships, which the TYCOM industrial hygiene officer may extend.

**How shops are prioritized** (IHFOM App. 2-D)

| | Priority 1 | Priority 2 | Priority 3 |
|---|---|---|---|
| Highest health risk rating in the shop | 12 or more | Above 4, below 12 | Negligible exposure |
| 95th percentile exposure | 50% of the limit or more (not noise) | Detectable, below 50% | Insignificant |
| Typical trigger | Exposure-based or OSHA-required exams; respirators recommended from the exposure assessment; OSHA substance-specific monitoring | Controlled, stable work; audiograms only | Administrative work |

- Health risk rating = exposure effects (1-5) x health effects (1-5). This sets survey priority; it is separate from the RAC.
- All afloat shops are Priority 2, surveyed as one command every 3 years. The appendix lists exceptions, so use judgment.

**Medical surveillance triggers** (IHFOM Ch. 2 section 2i)
- OSHA PEL: required by the substance standard, or at or above the PEL more than 30 days a year for Table Z substances. Without enough samples for a 95th percentile, use half the PEL.
- TLV where no PEL exists: required at or above the TLV more than 30 days a year.
- PEL exists but the TLV is lower: surveillance follows the PEL. Controls to reach the TLV are "recommended", not "required", and the chapter gives set wording for the report.

**Survey report** (IHFOM App. 2-A, 2-B)
- Order: cover letter; contents; executive summary of 1-2 pages with program findings; then, by shop, worksite evaluation, exposure assessments, findings with recommendations and references, and the exposure monitoring plan; then summary tables.
- Judge each group's exposure acceptable, unacceptable or uncertain. It cannot be called acceptable because respirators are worn.
- Every non-compliance finding needs a citation and at least one feasible recommendation. Mark repeat findings.
- Address reproductive and developmental hazards, even when acceptable. Flag carcinogens, sensitizers, skin-absorbed agents and ototoxins.
- Ashore reports must evaluate the respiratory protection program. Afloat reports need respirator, eye-hazard (initial survey) and eyewash/shower tables.
- Due 90 days after the walk-through for an initial survey, 45 days for a periodic one.
- The hygienist recommends exposure-based surveillance and respirator exams, not job-certification exams.
- Ch. 2 does not mention RACs for findings; those come from the safety manuals. Do not mix up the two scales.

**Exposure assessment** (IHFOM Ch. 4), compared with our exposure-assessment-navy skill

| Topic | Navy | Skill now | Change |
|---|---|---|---|
| Samples per group | 6 to 10, random | 6 or more | State the range |
| Non-detects | Always divide by the square root of 2. If half or more are non-detects, change the sampling method | Divides by 2 when results are very spread out | Script |
| Exposure rating | 1 to 5: none detected; under 10%; 10-50%; 50-100%; at or above the limit | 0 to 4, so the same number means something else | Script and text |
| Acceptable | 95th percentile **and** its upper tolerance limit both below the limit | Allows judgment on the 95th percentile | Text |
| Uncertain | 95th percentile below, tolerance limit above | Same | None |
| Unacceptable | 95th percentile above the limit | Same | None |
| Checks first | Shapiro-Wilk test for lognormality; plot over time for trends | Not done by the script | *Done:* the script reports a probability-plot correlation and a Spearman trend check, both labelled descriptive, and sends the user to DOEHRS-IH or a statistics package for the real W test. No scipy on this machine, and inventing W critical values would be worse than saying so. |
| Averages | Minimum variance unbiased estimate of the mean | Simpler estimate | Label or add |
| Exceedance | Point estimate and its 95% upper confidence limit | Point estimate only | Add |
| First grouping of workers | Shop plus process | Task and process | Text |

- DOEHRS-IH has no "uncertain" choice: pick acceptable or unacceptable and mark "Needs More Data".
- Uncertain groups are monitored at least yearly. After new controls, a group goes back to uncertain until resampled.
- Priority for more sampling = health risk rating (1-25) x uncertainty rating (1-5), giving 1-125. It is a rough guide, not a substitute for judgment.
- Noise dose in percent is lognormal; noise in dBA is normal, so the script's statistics do not fit dBA values.
- Customer reports get a summary of groups and ratings, not the full statistics.
- Table 4.6 prints 46 for 15 x 3; it should be 45. Calculate, do not copy.

**Medical Matrix, Edition 13** (page numbers as printed)
- It lists exam **content and frequency**. It says it must not be used to decide **who** needs surveillance; the hygiene survey does that (p. 1, 9).
- Order of authority: federal regulation, DoD, Navy, BUMED, then professional guidance (p. 6).
- Each program has a number (lead 161, noise 503, respirator 716) and an ordering code. Cite the number in recommendations.
- Lead 161 (p. 142-144): matches the DoD figures below.
- Respirator 716 (p. 314): every 5 years to age 34, every 2 years at 35-44, yearly from 45; yearly for SCBA at any age. Uses the OSHA questionnaire.
- Heat 502: yearly (p. 221). Blast overpressure 590: yearly (p. 216), with no Army-skill equivalent.
- Certification exams contain only the listed elements, and the examiner does not order extra tests (p. 10, 15). This affects the clinical skill's fitness-for-duty steps.
- The provider opinion letters chapter (Ch. 15) is blank in this copy. No depleted uranium program.
- Do not copy whole exam tables into the skills. Name the program and send the user to the current Matrix, because it changes often.

**Risk assessment code matrix**

Ashore: DON Risk Management Guide (2026), Table 1, p. 20. The guide supplements OPNAVINST 3058.1.

| Severity | A, likely now or soon | B, probably in time | C, possibly in time | D, unlikely |
|---|---|---|---|---|
| I Death, permanent total disability, loss of facility | 1 | 1 | 2 | **4** |
| II Permanent partial disability, major damage | 1 | 2 | 3 | 4 |
| III Lost workday or compensable injury, minor damage | 2 | 3 | 4 | 5 |
| IV First aid, minimal threat, or a standard violation | **4** | 4 | 5 | 5 |

Names: 1 Critical, 2 Serious, 3 Moderate, 4 Minor, 5 Negligible.

Afloat: OPNAVINST 5100.19F (2019), p. A4-7. The same except the cells in bold: I-D is **3** and IV-A is **3**. Its row I came out of the PDF as "1 123", read here as 1, 1, 2, 3; check by eye.

- The ashore numbers match the "Method 2, safety and ergonomic" table already in the site-visit skill, so that table can stay with a Navy citation.
- The afloat numbers match the Army health and noise tables. For ashore **health** hazards the guide gives one general table and no separate health table. Its severity wording is about injury, so pair it with the severity rules in M-5100.23 Ch. 12.
- Use the table for the setting surveyed, and name it in the report.
- The guide asks for an initial RAC (no controls) and a residual RAC (controls working). M-5100.23 says the RAC does not drop because interim controls are in place, so never report a residual RAC as the deficiency's RAC.
- Memo skill: its matrix is the Army-style DD 2977 (five probabilities, four ratings). The Navy one has four probabilities and five ratings, so `build_slide.py` needs a small change, not just a new matrix file.
- The guide also says to describe a risk as cause, event, consequence, and to rank by residual impact before likelihood (p. 19, 22). Useful for the memo skill.
- Ashore (p. 178-180): RAC 1-3 hazards that cannot be corrected immediately get a deficiency notice (OPNAV 5100/12), a response within 30 days, and a formal abatement plan if they take longer than 30 days. The RAC does not drop because interim controls are in place.
- Interim controls need safety approval after 30 days ashore, 60 days afloat.

**Hearing** (M-5100.23 p. 262-267; 5100.19F p. 149-150)

| | Ashore | Afloat |
|---|---|---|
| Hazardous noise | 85 dBA (8-hour TWA) or 140 dB peak | 85 dBA or 140 dB peak |
| Double protection | **104 dBA** or 165 dB peak | **96 dBA** or 165 dB peak |

**Lead** (DoDM 6055.05 p. 30-33)

| | OSHA general industry | DoD |
|---|---|---|
| Medical removal | One result at 60, or average of three at 50 µg/dL | One result at 30, or 20 on a first test and the one-month repeat |
| Return to lead work | 40 µg/dL or below | Two results below 15 µg/dL, one month apart |
| Written notice to worker | 40 µg/dL | 20 µg/dL, within 5 working days |

- 5100.19F para B10-5b still says 30 µg/dL for written notice, from the 2007 DoD manual. Use the newer DoDM figure and flag the difference.
- M-5100.23 para B2107 (p. 299) reassigns pregnant workers at a blood lead of 5 µg/100 g.

**Respirator clearance** (M-5100.23 para B1508, p. 224): personnel need a medical evaluation before fit testing or use. Service members with a current annual Periodic Health Assessment and no deployment-limiting condition count as qualified.

### Conflicts and gaps

- **When does surveillance start?** IHFOM Ch. 2 uses the PEL when there are enough samples and half the PEL when there are not. The Matrix (p. 9) says at or above the action level. OSHA substance standards override both. The skill should show both and let the hygienist and physician decide.
- **Hearing loss log for service members: settled.** OPNAV M-5102.1 App. 2-A makes it reportable in RMI but not OSHA recordable, and para 705d keeps military and civilian logs separate. BUMEDINST 5100.13G agrees.
- **Radiation worker exams:** DoDM 6055.05 para 5.10 says routine exams are not necessary; NAVMED P-5055 Ch. 2 requires them for Navy radiation workers. The skill states both and uses P-5055 for them; DHA civilians are exempt (Matrix 505).
- **Explosives drivers:** MANMED 15-107 (2018) lists insulin use as disqualifying; the federal driver rules have changed since. The skill points to the current 49 CFR 391.
- **Return to lead work:** DoDM 6055.05 says below 15 µg/dL; the Matrix says at or below 15. Use the DoDM.

- **Which rules govern a Navy clinic run by DHA?** DHA-AI 6055.01 and BUMEDINST 5100.13G both apply in part. The skills should ask who runs the facility.
- **Still needed:** nothing before starting. OPNAVINST 3058.1 is worth a check when available: the guide says the instruction "contains all requirements", so it may set rules the guide does not mention. SECNAV M-5216.5 only when the memo skill is converted.
- **DHA Form 172** is a dynamic Adobe form and could not be read as text. A flat, printed-to-PDF copy would work.

### Organizations

| Army | Navy | Notes |
|---|---|---|
| USAPHC / DCPH-A (Aberdeen) | **NMCFHPC**, Navy and Marine Corps Force Health Protection Command (renamed from NMCPHC, June 2023), and **DCPH-Portsmouth** (under DHA) | Separate organizations that have shared one commander. Older manuals still say NMCPHC. |
| Installation public health / MEDDAC | Navy Environmental and Preventive Medicine Units (NEPMU) and the MTF's preventive medicine / IH department | Both named in 5100.19F and BUMEDINST 5100.13G. |
| Installation Safety Officer / Preventive Medicine Officer | Command safety office; Preventive Medicine Officer / Industrial Hygiene Officer | *From memory.* |
| MEDCOM | BUMED | |

### Sources

- Supplied by you and read: MANMED Ch. 15, NAVMED P-5055, NAVMED P-5010-3, BUMEDINST 6224.8D, DoDI 6055.12 and OPNAV M-5102.1 / MCO 5100.29C Vol 9 (relevant sections of each); DON Risk Management Guide 2026 (risk assessment sections), OPNAV M-5100.23 CH-3, OPNAVINST 5100.19F, BUMEDINST 5100.13G, DoDM 6055.05 Ch. 1, DoDI 6055.11, DHA-AI 6055.01, DHA-AI 1020.01, IHFOM Ch. 2 and 4 (complete), Medical Matrix Edition 13 (Ch. 1-8 in part, and programs 108, 161, 502, 503, 512, 590, 716, 798) (relevant sections, not cover to cover)
- [OPNAVINST 5100.23H](https://www.secnav.navy.mil/doni/Directives/05000%20General%20Management%20Security%20and%20Safety%20Services/05-100%20Safety%20and%20Occupational%20Health%20Services/5100.23H.pdf); [OPNAV M-5100.23 CH-3](https://www.secnav.navy.mil/doni/SECNAV%20Manuals1/5100.23%20CH-3.pdf); [OPNAVINST 5100.19F](https://www.secnav.navy.mil/doni/Directives/05000%20General%20Management%20Security%20and%20Safety%20Services/05-100%20Safety%20and%20Occupational%20Health%20Services/5100.19F.pdf)
- [Naval Safety Command reference list](https://navalsafetycommand.navy.mil/Resources/Navy-Safety-Commonly-Used-References/); [Risk Management Guide 2026](https://navalsafetycommand.navy.mil/Portals/100/Documents/Risk-Management-Guide_2026.pdf); [SECNAVINST 5100.10L](https://navalsafetycommand.navy.mil/Portals/100/Documents/SECNAVINST%205100.10L.pdf)
- [IHFOM page](https://www.med.navy.mil/Navy-and-Marine-Corps-Force-Health-Protection-Command/Environmental-Health/Industrial-Hygiene/Program-Support/Industrial-Hygiene-Field-Operations-Manual-IHFOM/); [IHFOM Ch. 2](https://www.med.navy.mil/Portals/62/Documents/NMFA/NMCPHC/root/Industrial%20Hygiene/IHFOM-CH2-Nov25.pdf?ver=igmmFC-lJoEt1m6o7fBMwQ%3D%3D); [Medical Matrix online](https://www.med.navy.mil/Portals/62/Documents/NMFA/NMCPHC/root/Occupational%20and%20Environmental%20Medicine/mmo_web/medMatrixManual.html)
- [BUMEDINST 5100.13G](https://www.med.navy.mil/Portals/62/Documents/BUMED/Directives/Instructions/5100.13G.pdf); [6224.8D](https://www.med.navy.mil/Portals/62/Documents/BUMED/Directives/Instructions/6224.8D.pdf); [6220.12D](https://www.med.navy.mil/Portals/62/Documents/BUMED/Directives/Instructions/6220.12D.pdf); [NAVMED P-5010-3](https://www.med.navy.mil/Portals/62/Documents/BUMED/Directives/All%20Pubs/NAVMED%20P-5010-3%20-%2015%20Aug%202023.pdf)
- [SECNAV M-5216.5](https://www.marines.mil/Portals/1/Publications/SECNAV%20M%205216.5.pdf); [DoDI 6055.12 Change 1 news](https://www.med.navy.mil/Media/News/Article/3605151/nsmrl-celebrates-publication-of-change-1-to-hearing-conservation-dodi); [NMCPHC name change](https://www.med.navy.mil/Media/News/Article/3416589/navy-and-marine-corps-public-health-center-changes-name/); [DU policies](https://health.mil/Military-Health-Topics/Health-Readiness/Environmental-Exposures/Depleted-Uranium/Depleted-Uranium-Library/Policies-and-Guidance)

### People and places

| Army | Navy |
|---|---|
| Soldier | Sailor / Marine |
| Garrison, installation | Installation, base, ship, command |
| Installation commander | Commanding Officer (CO); installation CO / Region Commander ashore |
| Army civilian (GS/NAF) | DON civilian (GS/NAF) |

### Keep as-is (DoD-wide, Navy uses them)

DOEHRS-IH, DRSi, AFRME (Armed Forces Reportable Medical Events), HPCON (DoDI 6200.03), FPCON, MTF, EO 12196, all OSHA / NIOSH / ACGIH content. (The RAC 1-5 scale is shared, but the way a code is derived is not; see the matrix above.)

---

## 3. Decisions for you

1. **Decided 30 Dec 2026: both.** Afloat adds new content (OPNAVINST 5100.19, shipboard heat stress, confined/enclosed spaces, ship survey format). Recommendation: both, with the skill asking which.
2. **Include USMC?** Navy medicine supports Marines; adding MCO references is small extra work. So far only MCO 5100.29C Vol 9 (mishap reporting) is in.
3. **Decided 30 Dec 2026: left intact, annotated.** The toolkit sheets stay as published and carry a marked "Navy note" wherever they name something Army-specific, chiefly the ADRSi reporting link. Editing a transcription of a published source would have broken its fidelity for no gain.
4. **Decided 30 Dec 2026: done.** The five converted plugins and their skills now carry a `-navy` suffix, and the marketplace is `oem-plugins-navy` with the fork owner as owner, so A-Napodano's originals can be installed alongside. The five unmodified plugins keep their names and his authorship; the five converted ones list the fork owner as author and credit the original in their README. Installing is now `/plugin marketplace add jasonellwood88-dev/oem-plugins` then `/plugin install <name>-navy@oem-plugins-navy`.
5. **Memo template — now the one blocker.** SECNAV M-5216.5 could not be fetched (403 from marines.mil and usmcu.edu, block page from secnav.navy.mil), so the naval letter's page geometry is unverified and `build_letter.py` is unwritten. Two things would finish it: the current SECNAV M-5216.5, and a command letter `.dotx` to carry the styles and letterhead. Without a template one can be built, but not without the manual.

6. **Still to do regardless:** the plugin renames (decision 4), and a pass over the root README and marketplace descriptions once the names settle.

---

## 4. Suggested order of work

1. **Done, 30 Dec 2026:** osha-standard-referencer-navy, version 0.2.0. `navy-overlay.md` replaces `army-overlay.md`. The plugin validates, but it has not been tried on a real question. The six documents first left out (MANMED Ch. 15, P-5055, P-5010-3, 6224.8D, DoDI 6055.12, M-5102.1) were added the same day.
2. **Done, 30 Dec 2026:** exposure-assessment-navy, version 0.2.0. New `references/navy-exposure-strategy.md`; `interpretation.md` and `seg-and-sampling.md` rewritten to IHFOM Ch. 3 and 4; `exposure_stats.py` rewritten (EER 1 to 5, non-detects always divided by the square root of 2, MVUE arithmetic mean, exceedance fraction with a 95% upper confidence limit, lognormality and trend checks, plus new `priority`, `noise` and `pumpcheck` subcommands). Validated, and the arithmetic was checked against simulated lognormal data; not yet tried on a real question through the skill itself.
3. **Done, 30 Dec 2026:** ih-site-visit-navy, version 0.2.0. `references/rac-tables.md` is gone, replaced by `references/risk-rating.md` (health risk rating from IHFOM Ch. 4 for health hazards; the DoD RAC from DoDI 6055.01, which the safety office owns, for safety deficiencies; shop priorities and command hazard categories; report timeliness). `report-template.md` rebuilt on IHFOM App. 2-A's seven elements with the required and recommended appendices. `SKILL.md` rewritten: Navy survey types, significant-hazard screen, special notations, the OEL hierarchy with required-versus-recommended and the 95th-percentile surveillance rule, afloat differences, and the scope limits (biological safety cabinets, environmental sources, job-certification exams). `hazard-prompts.md` regeared, with new shipboard machinery space and corrosion control profiles.

   Findings worth keeping from this conversion:
   - The Army "safety and ergonomic RAC" matrix in the old skill **is** the DoD matrix from DoDI 6055.01, so it carried over unchanged. Only the health RAC points system (HHSC x IPC) was Army-specific, and the Navy has no equivalent: the IHFOM health risk rating replaces it.
   - Navy shop priorities are annual / 2 years (3 afloat) / **4 years**, against the Army's annual / 2 / 3. Different top end, same priority numbers.
   - The Navy sets no abatement deadline by RAC number. What exists is the OPNAV 5100/12 deficiency notice for RAC 1-3, Section B returned within 30 days, and a formal abatement plan where correction needs longer. The old skill's 30/90/180-day ladder by RAC was Army and is gone.
   - A hazard keeps its original RAC throughout abatement: not lowered for interim controls, not raised for attention.
4. **Mostly done, 30 Dec 2026:** command-risk-brief-navy, version 0.2.0. Converted: the skill description and framing (OPNAVINST 3058.1, which cancelled 3500.39); the three risk management levels and the five deliberate steps; both rating scales, with the DoDI 6055.01 RAC matrix added as `assets/navy-rac-matrix.json` for `build_slide.py --matrix`; a note that an occupational exposure is rated on the IHFOM scale and not converted into a RAC; HPCON authority in the Navy (installation or regional commander ashore, CO afloat, direction arriving by NAVADMIN, ALSAFE or BUMED message, Navy medicine advising not deciding); the worked example recast; and `references/templates.md` section 3 rewritten as the standard naval letter.

   **Open item: the written-correspondence renderer.** SECNAV M-5216.5 could not be retrieved — `marines.mil` returned 403, both `secnav.navy.mil/doni` paths returned a "Request Rejected" block page, and `usmcu.edu` returned 403 — so the page geometry (margins, SSIC block placement, line spacing, signature offset) is not verified. What is in the skill is the letter's element order, label punctuation (`From:`, `To:`, `Via:`, `Subj:`, `Ref:`, `Encl:`, `Copy to:`), reference and enclosure labelling, and the 1. / a. / (1) / (a) paragraph scheme, flagged in the skill itself as unverified. `scripts/build_memo.py` and `assets/AR25-50-memo-template.dotx` are untouched and relabelled as the Army format, not the Navy path.

   **To finish it, two things are needed from the user:** a copy of SECNAV M-5216.5 (the current edition), and a command letter `.dotx` to carry the styles and letterhead, as the Army template was supplied for the original. Then write `build_letter.py` on the same JSON core and retire `build_memo.py` or keep it behind `--format army`.
5. **Done, 30 Dec 2026:** field-epi-investigation-navy, version 0.2.0. The bulk of this skill is CDC/CSTE and tri-service material that needed no conversion; the Army content was small but operationally serious.

   - **New `reportable-conditions.md` section 4, the Navy and Marine Corps reporting path:** the BUMEDINST 6220.12 series with NMCFHPC-TM 6220.12 (NAVMED P-5010-3 cites 6220.12C, BUMEDINST 6224.8D cites 6220.12D, so the letter needs confirming); DRSi/NDRSi; the NEPMU as both the help line and the reporting route where connectivity is limited; the separate simultaneous report to Naval Safety Command through RMI SIR for heat and cold injuries (OPNAV M-5102.1, MCO 5100.29C Vol 9); and the deployability-category step.
   - **The find that mattered most:** every one of the 18 Communicable Disease Toolkit sheets links **ADRSi**, the Army reporting instance, so a Navy user following any sheet would file in the wrong service's system. The sheets are verbatim transcriptions of a published source, so they were left as published and a marked **"Navy note"** was inserted beside each ADRSi link (21 notes in all), pointing to NDRSi. Same treatment for the tularemia case form's "MOS for Army Enlisted; AOC for Army Officer" occupation field (Navy: rating and NEC, or designator; Marines: MOS) and for the tuberculosis sheet's DA Pam 40-11 reference (Navy: BUMEDINST 6224.8D with NMCFHPC M-6224, the TB Control Guide for the U.S. Navy Fleet, November 2025).
   - The May 2021 COVID-19 contact-tracing values are kept with their existing staleness warning, now also labelled as another service's source.
   - **Open decision 3 resolved:** keep the toolkit sheets. They are a DoD product written from the armed forces perspective, not an Army one; only the reporting plumbing inside them was Army-specific, and that is now flagged rather than rewritten.
   - Maryland is kept as a worked example of a state list, with an instruction to ask which jurisdiction applies rather than assume it.
6. Rename plugins, update `marketplace.json` and READMEs, install your fork alongside the Army one.
