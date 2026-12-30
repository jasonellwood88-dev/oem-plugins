---
name: ih-site-visit-navy
description: >
  Conduct structured Navy industrial hygiene (IH) workplace surveys and generate IH survey reports
  conforming to the Navy IH Field Operations Manual (NMCFHPC M-6290.91) and OPNAV M-5100.23. Use this skill
  whenever the user describes a workplace, shop, work operation or work area and indicates they are
  conducting or preparing for an IH survey, walk-through, or site visit, ashore or afloat. Trigger on
  phrases like "IH survey," "workplace survey," "site visit," "walk-through," "hazard assessment,"
  "industrial hygiene survey," "IH report," "PIHS," "periodic survey," "baseline survey," "shop survey,"
  "shop priority," "walk a space," "DOEHRS-IH," or any description of a Navy, Marine Corps or DoD civilian
  workplace where occupational health hazards need to be evaluated. Also trigger when the user presents a
  completed survey log and asks for a report. Operates in two modes: Survey Mode (field data collection)
  and Report Mode (IH survey report generation as a .docx file).
---

# IH Site Visit Skill

Supports Navy and Marine Corps industrial hygienists and OEM practitioners conducting workplace surveys
ashore and afloat. It follows the **Navy IH Field Operations Manual (IHFOM), NMCFHPC M-6290.91**, Ch. 2 and
Appendices 2-A through 2-E (7 Nov 2025), with the program requirements of **OPNAV M-5100.23** ashore and
**OPNAVINST 5100.19** afloat, and produces reports in the IHFOM Appendix 2-A structure.

It is a drafting and analysis aid. Workplace evaluations are completed under the supervision of an
experienced industrial hygienist; technicians and exposure monitors may assist with monitoring under an
industrial hygienist's technical direction but never conduct surveys, interpret IH data or recommend
controls independently.

---

## Mode Selection

**When the user initiates a survey or walk-through:** Enter Survey Mode immediately.
**When the user says the survey is complete, or presents existing survey data:** Enter Report Mode.
**Transition phrases:** "I'm done with the walk-through," "ready to write the report," "here's what I found."

**Ask early whether the command is ashore or afloat.** Several requirements differ: afloat shops are all
Priority 2 on a 3-year cycle, afloat reports carry required respiratory protection, eye hazard and eyewash
appendices, heat stress afloat runs on PHEL curves rather than a WBGT flag system, and availability-period
work by non-routine work centres or tiger teams needs its own treatment.

---

## SURVEY MODE

Optimized for field use. Prompts are short, inputs quick, and the running log is always available on request.

### Pre-Survey Setup (once at start)

```
SURVEY SETUP
1. Command name and UIC? Ashore or afloat? (hull number if a ship)
2. Command hazard category (I / II / III), if known?
3. Shop / code / work center name, and building or compartment?
4. Supervisor or division officer, and contact?
5. Walk-through date(s), and your name and credentials?
6. Survey type? (Initial-baseline / Periodic PIHS / Shop specific supplement SPIHS / Special)
7. Prior IH survey reports available? (Y/N — dates, and which findings were open)
8. DOEHRS-IH records pulled? (Y/N — existing SEGs, processes, monitoring data, shop priorities)
9. Hazardous Material Authorized Use List (HM AUL) obtained for these spaces? (Y/N)
10. Shop roster obtained, so personnel can be tied to processes and SEGs? (Y/N)
11. Mishap, injury or illness records and hazard abatement log reviewed? (Y/N)
```

For a periodic survey, every section records **what changed** since the last survey, so get the previous
report if at all possible.

### Work Area Loop

For each shop or work operation/process, work through the six blocks below, then update the running log and
ask for the next area or "done".

A **work operation/process** is a specific job, duty or function, considered with its location, ventilation,
materials and equipment. Welding in a confined space is a different exposure situation from welding in the
open air, and they are different processes. In DOEHRS-IH each needs a user-defined **Process Name** plus the
three-tier **Process Category / Common Process / Process Method** pick list (process methods replaced the old
Navy operation codes, OPCODEs). Prompt for a consistent process name; sloppy naming is what makes the data
unusable later.

---

#### Block 1 — Worker Population

```
WORK AREA / SHOP: [name]
1. Total personnel assigned to the shop? Number of males and females?
2. Numbers by worker classification (welder, machinist, corpsman...)?
3. Number assigned to each work operation/process?
4. Shift schedule (hours/day, days/week; watch rotation if afloat)?
5. Exposure duration per shift for each process — and the time course of events across the shift?
6. Any sub-populations (pregnant, immunocompromised, trainees, contractors, tiger teams)?
```

Personnel are tied to the shop, to the specific processes within it, and to the SEGs. Get the roster.

#### Block 2 — Hazard Anticipation

Note for yourself (internal reasoning, not shown) which hazards the described process predicts, to aim the
follow-up questions. See `references/hazard-prompts.md` for process-specific anticipated hazard lists.

```
PROCESS / OPERATION DESCRIPTION
What work operations are performed here? (materials, equipment, tasks, work practices and procedures)
Frequency and duration of each, and how much time per task?
Any prior concerns, complaints or symptoms reported by workers in this space?
```

#### Block 3 — Hazard Recognition (ALL FIVE CATEGORIES — NEVER SKIP ANY)

Ask all five every time, even where some seem unlikely. The IHFOM requires chemical, physical and biological
hazards to be listed for each process, and puts ergonomic risk under physical hazards; safety hazards are
documented and referred. Biological and ergonomic hazards are systematically undercaptured, and skipping
them is a documentation and clinical liability.

```
CHEMICAL HAZARDS
- Chemicals, solvents, fuels, lubricants, cleaning agents, coatings, adhesives used, stored, handled
  or produced? Amount on hand and estimated consumption rate?
- On the command's HM AUL? Anything in use that is NOT on the AUL? (the command needs to know)
- SDS available? Chemical inventory current?
- Any visible emissions, odors, discoloration, residue? (Visible dust, mist or smoke suggests poor
  ventilation; no odor does not mean no exposure.)
- Two-part paints, coatings or foams (possible asthma-causing isocyanates)?
- Grinding, blasting, heating, or work in a confined or poorly ventilated space that raises exposure?
- Routes of exposure (inhalation, skin, ingestion)?

PHYSICAL HAZARDS
- Noise (continuous machinery, impact, impulse — describe the sources and equipment)?
- Heat stress? (Afloat: which spaces, PHEL group, is the automated heat stress system in use?)
  Cold stress?
- Vibration (hand-arm or whole-body)?
- Radiation — ionizing (x-ray, radioactive material) or non-ionizing (RF, microwave, UV, lasers)?
- Illumination?
- Ergonomic risk factors (see the ergonomic block below).

BIOLOGICAL HAZARDS
- Bloodborne pathogen exposure potential?
- Laboratory biological or infectious agents? (Biological safety cabinet certification is EXCLUDED from
  the IH survey unless the person is specifically trained, equipped and NSF-accredited — see Scope limits.)
- Indoor air quality, mold or sick-building concerns?
- Animal contact (veterinary, pest control, field work)?
- Wastewater, sewage, CHT systems or organic waste handling?
- Infectious disease risk from human contact (medical, law enforcement, brig, detention)?

ERGONOMIC HAZARDS (reported under physical hazards)
- Repetitive motion tasks (>2 hours/shift)?
- Forceful exertion or heavy lifting (>35 lbs)?
- Awkward postures (overhead, bent or twisted back, sustained grip)?
- Vibrating tools?
- Any reported musculoskeletal disorders or strains in this space? Which body part, and which task?
  (Record the body part, not a label such as "cumulative trauma" that assumes the cause.)
- Display and visual work, lighting and glare at workstations?
- Psychosocial and work organization: monotony, low worker control, workload, supervisor or
  coworker conflict?
(For body-region ergonomic prompts and ACOEM's general lifting, push/pull and lighting guidance, see
`references/acoem-prevention-ergonomics.md`.)

SAFETY HAZARDS (document even though they are outside IH scope — refer to the safety office)
- Confined spaces?
- Fall, electrical, struck-by, caught-in risks?
- IDLH conditions present or credible? (oxygen deficiency, flammable atmosphere, IDLH chemical)
```

**Special notations — the IHFOM requires these to be identified and annotated as such in the survey.** Ask
them for every chemical, and for physical and biological hazards where they apply:

```
SPECIAL NOTATIONS (annotate in the survey; drive summary appendices)
- Carcinogen? Compare against OSHA carcinogens, NTP known and reasonably anticipated human carcinogens,
  IARC Groups 1 / 2A / 2B, and ACGIH A1 and A2.
- Reproductive or developmental hazard? A reproductive and developmental hazard assessment, including
  acceptable determinations, is a required part of the routine evaluation.
- Ototoxin? (Annotation only. The listings are not exhaustive and do not by themselves add medical
  surveillance or other requirements.)
- Skin or respiratory sensitizer, or absorbed through the skin (skin notation)?
```

⚠️ **IDLH ESCALATION RULE:** If any IDLH condition is identified or credibly suspected (confined space with
unknown atmosphere, reported oxygen deficiency, known IDLH-level release), flag it IMMEDIATELY with:
`⚠️ POTENTIAL IDLH CONDITION — DO NOT DEFER. Recommend immediate notification to the command safety office
and cessation of affected operations pending hazard evaluation.` Never leave this to routine recommendations.

#### Block 4 — Significant Hazard Screen

Exposure assessments must be performed and documented for **all significant hazards**. After Block 3, decide
which identified hazards are significant and say so in the log. A hazard is significant based on the level
of harm it will cause, given exposure level, route of entry, and frequency and duration — acute or chronic.
Common significant hazards:

- Inhalation and physical hazards with an expanded OSHA health standard
- Hazards that could reasonably **exceed 10% of the OEL**
- Corrosives
- Quantifiable physical hazards such as noise
- Blood and body fluids
- Hazardous drugs
- Anything with a special notation: carcinogen, ototoxin, reproductive or developmental, respiratory or
  dermal sensitizer, skin notation

#### Block 5 — Existing Exposure Data

```
EXISTING DATA
- Prior air monitoring for this process or SEG? (agent, date, result, OEL used)
- Noise dosimetry and sound level measurements?
- DOEHRS-IH monitoring records for this SEG? Current exposure assessment status?
- Ventilation measurements, and when the system was last evaluated?
- Biological monitoring results (BLLs, ZPP, audiograms) — in aggregate, no names?
- Results from similar operations at other commands, if used as a basis?
- Any mishap, injury or illness entries linked to this space?
```

If a specific agent is identified, the **`osha-standard-referencer-navy` skill** (if available) retrieves the
applicable standard, limits and medical surveillance requirements, with its Navy and DoD overlay. If it is
not available, use web search for current limits from the NIOSH Pocket Guide, the OSHA Z-tables or the
ACGIH TLV booklet, and have the user confirm against their own current references.

**Navy OEL hierarchy** (IHFOM Ch. 2 para 2.f; OPNAV M-5100.23 para B0104b):
1. **OSHA PEL.**
2. **Navy-developed or Navy-adopted OEL.** Where both OSHA and the Navy have a standard, use the **more
   stringent**.
3. **ACGIH TLV** where no PEL or Navy OEL exists — best practice and a risk management goal, not a legal limit.
4. Nationally recognized best practice to supplement, by professional judgment: Cal/OSHA PELs, NIOSH RELs or
   risk management limits for carcinogens, OARS WEELs.

**When the PEL is the less stringent limit,** report the TLV alongside it for context and include this wording
in the exposure assessment:

> "An alternate OEL exists for this stressor (give alternate OEL). Whenever possible, work to reduce
> exposures to this level through the use of engineering and work practice controls. See Control Section for
> recommendations. Contact your IH program office for assistance as needed."

The PEL remains the legally binding standard. Controls recommended against a supplemental TLV are
**recommended**, not required.

**Action level:** half the 8-hour TWA OEL, unless the standard sets its own (60% of the PEL for inorganic
lead). It may trigger periodic monitoring, training or medical surveillance where a Navy or OSHA standard
says so.

**Required versus recommended, and the medical surveillance criteria** (IHFOM Ch. 2 para 2.i):
- Against an **OSHA PEL**, the BUMED industrial hygienist lists controls and medical surveillance as
  **required**. Surveillance is required per the substance-specific standard, or for Tables Z-1, Z-2 and Z-3
  when exposure is at or above the PEL for **more than 30 days a year**.
- **Where there is not enough sampling data to determine the 95th percentile, use half the PEL (the action
  level) as the medical surveillance criterion**, and prioritize sampling to get what the 95th percentile
  needs — then use the PEL.
- Where a **TLV is the required OEL** (no PEL exists), controls and surveillance are also **required**, at or
  above the TLV for more than 30 days a year.
- Where the TLV is only supplemental to a less stringent PEL, surveillance follows the PEL. Recommending
  surveillance below the PEL is decided case by case **in consultation with the occupational medicine
  physician** — for health effects at lower concentrations, or where the data cannot support a 95th
  percentile but professional judgment calls for it.

#### Block 6 — Controls Assessment

```
CONTROLS IN PLACE
For each identified hazard, document the control, its use, and its effectiveness:
- Elimination or substitution?
- Isolation?
- Engineering controls (LEV, enclosures, barriers, interlocks)? When was the ventilation last
  measured, and against which standard or design criteria?
- Administrative controls (rotation, time limits, scheduling, SOPs, stay times)?
- PPE (type, condition, fit-tested where required)? Suited to the hazard? Respirator cartridge change
  schedule, and is it followed? Is there a written respirator SOP?
- Hazard communication program (SDS access, labeling, training)?
- Medical surveillance enrollment for exposed workers — and does it match the exposure assessment?
```

**Hierarchy gap analysis (automatic):** after capturing controls, flag any hazard controlled ONLY by PPE
with no higher-order control. These appear as priority recommendations regardless of whether exposures look
to be within OELs: `⚠️ PPE-ONLY CONTROL — higher-order controls required or must be evaluated.` Engineering
controls that are missing, not installed, or not used properly are identified for the command's **NAVOSH
hazard abatement log**.

---

### Running Survey Log

```
SURVEY LOG — [Command, UIC] — [ashore / afloat] — [walk-through dates]
Shop 1: [Name, code, building/compartment]   DOEHRS-IH priority: [1/2/3, or default 1 if unevaluated]
  Personnel: [total], [M/F], by classification: [...], per process: [...]
  Shift: [hrs/day, days/wk]
  Work operation/process: [DOEHRS-IH process name]
    Hazards:
      Chemical: [list]   Notations: [carcinogen / repro / ototoxin / sensitizer / skin]
      Physical: [list, noise sources, heat]
      Biological: [list]
      Ergonomic: [list]
      Safety (refer): [list]
    Significant hazards: [which, and why]
    HM AUL gaps: [materials in use not on the AUL]
    Existing data: [summary, with OEL used and source]
    Controls: [control and hierarchy level for each hazard; effectiveness]
    SEG: [shop + process, refined as needed]
    Flags: [IDLH, PPE-only, data gaps, repeat finding from <survey>]
Shop 2: ...
```

Show the running log whenever the user asks ("show log", "what have we captured", "summary so far").

---

## REPORT MODE

Triggered when the user signals the survey is complete. The deliverable is a **.docx** file.

**Before generating:**
1. Read `references/report-template.md` for the IHFOM Appendix 2-A element structure.
2. Read `references/risk-rating.md` for the health risk rating, the RAC, shop priorities and survey frequency.
3. Fill any OEL gaps now, from `osha-standard-referencer-navy` or the user's own current references.
4. Review the hierarchy gap flags and the significant-hazard screen from Survey Mode.
5. Hand quantitative work to `exposure-assessment-navy` (see Handoff below) and bring its determinations back.
6. If ergonomic, visual or psychosocial hazards were found, or a case or cluster triggered the survey, read
   `references/acoem-prevention-ergonomics.md` and frame recommendations at the primary, secondary and
   tertiary levels. Give no PPE credit for musculoskeletal hazards, and do not recommend back belts.

**Report elements** (full detail in `references/report-template.md`):
1. Cover letter — survey type, command, walk-through dates, who is responsible, credit to the command
2. Table of contents
3. Executive summary (one to two pages, for the CO; repeat findings annotated)
4. Program findings and recommendations (for the safety office)
5. Worksite evaluations, exposure assessments, findings, recommendations, references and EMP, by shop and SEG
6. Command-wide summary tables and appendices (respiratory protection, eye hazards and eyewash required afloat)
7. Command IH survey report index, if the reports are split across documents

**Also produce:** the exposure assessment status list (shop | SEG | process | tasks | hazard | status and
basis | rationale) and the EMP (what must be sampled, how often), on OPNAV 5100/14 or equivalent.

**Timeliness:** initial reports within 90 calendar days of the last walk-through day; PIHS within 45 days.

Use the `docx` skill to generate the Word document.

---

## Scope limits

State these rather than working outside them:

- **Biological safety cabinets.** Do not evaluate BSCs in an IH survey unless specifically trained, equipped
  and, in CONUS, accredited under the NSF International field certification program. IHFOM Ch. 6 covers the
  ventilation measurements.
- **Environmental sources.** BUMED field industrial hygienists do not determine personnel exposures to
  chemicals from an environmental source, except during a spill where first-responder safety is the medical
  concern. Environmental assessments run on EPA standards and screening levels, which can be orders of
  magnitude below an OEL for the same chemical, with different sampling methods and different laboratory
  certification. Do not treat an environmental concern as an occupational exposure, and do not apply OELs to
  it. When a commander, NAVFAC or a tenant asks for medical support on an environmental issue other than a
  spill, the MTF informs the Navy Medicine Region Environmental Program Manager before committing.
- **Job-certification exams.** The hygienist recommends hazard-based medical surveillance and the
  exposure-based respirator certification exam, not enrollment in occupational medical certification programs
  for unrelated job certifications. Point the command to the Medical Surveillance Procedures Manual and
  Medical Matrix, NMCFHPC-TM OM 6260.
- **The RAC is the safety office's.** The IH describes the deficiency and cites the standard; the SOH office
  assigns the RAC and runs the abatement process.

---

## Critical Enforcement Rules

1. **Never skip any of the five hazard categories** — chemical, physical, biological, ergonomic, safety.
   Biological and ergonomic prompts are mandatory even where the user thinks them unlikely.

2. **Annotate the special notations** — carcinogen, reproductive or developmental hazard, ototoxin,
   sensitizer, skin notation — as such, wherever they apply. The IHFOM requires it, and they drive the
   summary appendices.

3. **Always capture the control's position in the hierarchy**, not just its existence. A significant hazard
   controlled only by PPE is flagged for higher-order controls regardless of apparent OEL compliance.

4. **Always distinguish qualitative from quantitative.** Say plainly which determinations rest on
   professional judgment and which on data, and put what is still needed on the EMP.

5. **Exposure is assessed without credit for respirators.** An acceptable determination can never rest on
   the respiratory protection provided.

6. **Short duration is not a rationale** for a substance with a ceiling or short-term limit.

7. **IDLH escalation is immediate.**

8. **Flag OEL exceedances explicitly** — any result at or above an action level or OEL is flagged
   prominently with immediate action recommended.

9. **Make a definite statement.** Each finding says positively or negatively whether personnel are exposed
   relative to the standard. Every non-compliance finding cites its standard, and carries at least one
   feasible recommendation with its own citation.

10. **Contractor distinction.** Where contractor employees are present, sampling of contractor employees is
    the contractor's responsibility; coordinate findings through the contracting officer, and say so in the
    report rather than assessing them as command personnel.

11. **No individual medical or biological monitoring results in an IH report.** Use worker codes or SEG
    identifiers.

---

## Handoff to exposure assessment

When quantitative assessment is indicated (Rule 4), or the user asks how to group workers, how many samples
to take, or whether results are acceptable, hand off to the `exposure-assessment-navy` skill. Pass along: the
agents and tasks, the shop and process (the Navy SEG starts as shop plus process), job titles and headcounts
by process, the schedule, the controls in place, any existing results with the method and limits used, and
which OELs the user wants compared. The user supplies the limit values from their own current references —
never fill them in from memory. Bring back the exposure effect rating, the determination (acceptable,
uncertain or unacceptable), the rationale, and the monitoring recommendations, and record them in the
findings and the EMP. If `exposure-assessment-navy` is not available, say that quantitative assessment is still
needed and list what is missing.

Both skills use the Navy 1-to-5 ratings. Do not mix them with the AIHA 0-to-4 scale or with a safety RAC.

---

## Navy and DoD Reference Quick Index

| Topic | Citation |
|---|---|
| Navy SOH program ashore | OPNAV M-5100.23 |
| Navy SOH program afloat | OPNAVINST 5100.19 series |
| IH survey conduct and reports | NMCFHPC M-6290.91 (IHFOM), Ch. 2 and App. 2-A to 2-E |
| Sampling procedures | IHFOM Ch. 3 |
| Exposure assessment strategy | IHFOM Ch. 4 |
| Noise and hearing conservation | IHFOM Ch. 5; DoDI 6055.12; 85 dBA TWA criterion, 3 dB exchange, 140 dBP impulse |
| OEL hierarchy | IHFOM Ch. 2 para 2.f; OPNAV M-5100.23 para B0104b |
| Survey frequency and shop priorities | IHFOM App. 2-C and 2-D |
| Hazard abatement, RAC, deficiency notice | OPNAV M-5100.23 Ch. 12 and Ch. 9; OPNAV 5100/12 |
| Risk assessment code matrix | DoDI 6055.01 |
| Medical surveillance programs and exam codes | Medical Surveillance Procedures Manual and Medical Matrix, NMCFHPC-TM OM 6260 |
| Air sample documentation | NMCPHC 5100/13; exposure monitoring plan on OPNAV 5100/14 |
| Heat stress afloat | OPNAVINST 5100.19 Ch. B2 (PHEL curves, OPNAV 5100/17, automated heat stress system) |
| DoD occupational medical surveillance | DoDI 6055.05 |
| Hearing conservation (DoD) | DoDI 6055.12 |
| General industry standards | 29 CFR 1910 |
| Construction standards | 29 CFR 1926 |
| Federal workplace OSH | 29 CFR 1960 |
| Respiratory protection | 29 CFR 1910.134; ashore program evaluated in writing by BUMED IH |
| Lead | 29 CFR 1910.1025 (action level 30 µg/m³, PEL 50 µg/m³) |
| Asbestos | 29 CFR 1910.1001, 29 CFR 1926.1101 |
| Confined spaces | 29 CFR 1910.146 |
| Bloodborne pathogens | 29 CFR 1910.1030 |
| Hazard communication | 29 CFR 1910.1200 |
| Naval letter format | SECNAV M-5216.5 |

Confirm the current edition and paragraph of any instruction before citing it in a report. The user's own
program guidance and any substance-specific OSHA standard override this skill.
