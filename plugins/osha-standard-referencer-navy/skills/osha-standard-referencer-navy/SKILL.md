---
name: osha-standard-referencer-navy
description: >
  Use this skill for any query involving OSHA standards, occupational exposure limits, regulatory requirements, or medical surveillance in a Navy OEM clinical context, ashore or afloat. Trigger when the user names a chemical, hazard, or job task and asks what standard applies, what the PEL/REL/TLV is, what medical surveillance is required, or what CFR citation governs it. Also trigger when the user describes a clinical OEM encounter (pre-placement, medical surveillance, fitness-for-duty) and asks what regulatory framework applies. Trigger on phrases like "what does OSHA say about X," "what's the limit for X," "what surveillance is required for X," "does a Navy rule apply," "is this OSHA recordable," or "what standard covers this job task." Use even when the user only partially specifies the hazard or scenario — the workflow is designed to disambiguate. This skill lives inside an OEM residency Project and assumes familiarity with standard OEM frameworks and regulatory terminology.
---

# OSHA Standard Referencer

A structured regulatory lookup workflow for OEM clinical and administrative practice. Given a workplace hazard, chemical agent, job task, or clinical scenario, this skill walks through the regulatory hierarchy and produces a standardized reference output ready for clinical use.

---

## Core Principle

Do not quote or reproduce full standard text. Synthesize: identify the applicable standard, extract the clinically relevant regulatory requirements, flag conflicts and gaps, and translate into actionable OEM guidance. The goal is a reference block that could anchor a pre-placement note, surveillance protocol, or FFD opinion — not a copy of the CFR.

---

## Step 1 — Identify and Classify the Hazard or Scenario

Before navigating the regulatory hierarchy, clarify what kind of regulatory trigger is at play:

- **Chemical/substance hazard** (e.g., lead, silica, benzene, asbestos, hexavalent chromium, cadmium, methylene chloride) → likely covered by a substance-specific OSHA standard
- **Physical hazard** (e.g., noise, ionizing radiation, heat, vibration) → check for OSHA physical agent standards; NIOSH/ACGIH guidance often more current
- **Job task or occupational group** (e.g., respirator use, DOT-regulated driver, confined space entry, bloodborne pathogen exposure) → may trigger task-specific or population-specific standards
- **Clinical scenario** (e.g., patient presenting for pre-placement, noise surveillance exam, respirator medical evaluation) → work backward from exam type to identify governing standard(s)

If the hazard or scenario is ambiguous, state the most likely interpretation and proceed — flag the assumption explicitly in the output.

---

## Step 2 — Navigate the Standard Hierarchy

Work top-down. Stop at the first level that provides a specific standard; document all levels that apply.

### Level 1: OSHA Substance-Specific or Task-Specific Standard (29 CFR 1910 / 1926 / 1915)
Check for a specific OSHA standard by name or CAS number. These take precedence and are the most prescriptive.

- **29 CFR 1910** — General Industry
- **29 CFR 1926** — Construction
- **29 CFR 1915** — Shipyard Employment

Common substance-specific standards include (non-exhaustive): Lead (1910.1025 / 1926.62), Asbestos (1910.1001 / 1926.1101), Benzene (1910.1028), Cadmium (1910.1027), Hexavalent Chromium (1910.1026), Methylene Chloride (1910.1052), Formaldehyde (1910.1048), Cotton Dust (1910.1043), Silica (1910.1053 / 1926.1153), Noise (1910.95), Ionizing Radiation (1910.1096), Bloodborne Pathogens (1910.1030), Respiratory Protection (1910.134).

If a specific standard exists → **document it and proceed to extract requirements (Steps 3–5).**

### Level 2: General Duty Clause (Section 5(a)(1) of the OSH Act)
If no specific standard applies, check whether the General Duty Clause (GDC) is implicated — i.e., the hazard is recognized, causing or likely to cause death or serious harm, and a feasible abatement method exists.

The GDC does not generate enforceable PELs or medical surveillance requirements directly, but NIOSH RELs and ACGIH TLVs become the de facto benchmarks for "recognized hazard" determinations. Note this explicitly in the output.

### Level 3: Navy and DoD Overlay
After the OSHA baseline, always read `references/navy-overlay.md`. It covers forces ashore and afloat, says which document governs what, and lists the hazards where Navy or DoD rules differ from OSHA.

Settle three things, or assume and say so:
- **Ashore or afloat?** Some numbers differ. If unknown and it matters, give both.
- **Civilian, service member or contractor?**
- **Who runs the clinic**, the Navy or the Defense Health Agency?

Primary sources:
- **DoDM 6055.05**: DoD medical surveillance and qualification exams
- **OPNAV M-5100.23**: Navy safety and occupational health, ashore
- **OPNAVINST 5100.19F**: the same, afloat
- **Medical Matrix (NMCFHPC-M OM 6260)**: exam content and frequency, not who is enrolled

State whether the overlay **supplements** OSHA (the usual case) or **replaces** a value with a stricter one. Cite the document and paragraph. If the question goes past what the overlay file says, name the document and send the user to it; do not state its requirements from memory.

---

## Step 3 — Extract Exposure Limits

Pull all three exposure limit values where available. Always present all three; always flag conflicts.

| Limit Type | Issuing Body | Regulatory Status | Role in Navy OEM |
|---|---|---|---|
| PEL | OSHA | Legally enforceable | Governs, unless a Navy limit is stricter |
| Navy limit | Navy | Navy policy | Governs where stricter than the PEL, or where there is no PEL |
| TLV | ACGIH | Consensus guideline | Governs as best practice where neither exists; otherwise reported alongside |
| REL | NIOSH | Recommended, not enforceable | Added by professional judgment; useful clinical context |

This order comes from OPNAV M-5100.23 para B0104b. Give the user a value only if you can cite its source. ACGIH updates TLVs yearly: ask the user to confirm the TLV in their current copy.

**Units**: Express in the correct units for the substance — mg/m³, ppm, f/cc (asbestos fibers), dBA (noise). State the averaging time (TWA, STEL, ceiling).

**Regulatory terminology to use precisely**:
- **TWA (Time-Weighted Average)**: 8-hour unless otherwise specified
- **STEL (Short-Term Exposure Limit)**: typically 15-minute ceiling
- **Ceiling value (C)**: concentration not to be exceeded at any time
- **Action Level (AL)**: typically 50% of PEL; triggers medical surveillance and monitoring requirements before PEL is reached — this is often the more clinically important threshold
- **Excursion limit**: for substances with only a TWA, short-term excursion limits may apply

**Conflict flagging rule**: If the NIOSH REL or ACGIH TLV is more protective (lower) than the OSHA PEL, flag this explicitly with language such as:

> ⚠️ **Limit conflict**: The OSHA PEL of [X] is less protective than the NIOSH REL of [Y] / ACGIH TLV of [Z]. The PEL [or stricter Navy limit] remains the compliance limit. Report the lower value too. Controls to reach it are recommended, not required, and it is useful context for counseling and clinical judgment.

This flag is mandatory whenever the values diverge. Many PELs date from 1971 and are less protective than current science supports. Do not assume this for every substance: silica, beryllium and hexavalent chromium, for example, have much newer standards.

---

## Step 4 — Medical Surveillance Requirements

Extract the following for each applicable standard. Where the OSHA standard specifies, follow it exactly. Where the Navy or DoD overlay modifies, document both.

### 4a. Trigger Conditions
What triggers enrollment in the medical surveillance program?

- Exposure at or above the **Action Level** (most substance-specific standards)
- Duration threshold (e.g., ≥30 days/year at or above AL for some standards)
- Job classification triggers (e.g., any employee with potential for occupational bloodborne pathogen exposure)
- Respirator use triggers (1910.134 — any required respirator use triggers medical evaluation)
- Prior diagnosis or abnormal finding
- For substances without their own OSHA standard, the Navy sources give two different triggers. Show both (see the overlay, section 3).

### 4b. Examination Frequency
- Initial/pre-placement exam timing
- Periodic surveillance interval (annual, biennial, per exposure metric, etc.)
- Termination of employment exam if required
- Triggered exams (e.g., after accidental high-dose exposure, symptoms, abnormal lab)
- The Medical Matrix program number and its frequency, if there is one

### 4c. Required Exam Components
Be specific. For each standard, list:
- **Targeted history elements** (exposure history, symptom review, relevant medical/occupational history)
- **Physical examination components** (any specific systems, audiometry threshold, spirometry, etc.)
- **Biological monitoring** (blood lead level, ZPP, urinary cadmium, etc.) — note specimen timing requirements where applicable
- **Ancillary testing** (chest imaging — PA/LAT vs. ILO B-read, PFTs, audiogram, EKG, vision)
- **Physician or PLHCP role** — note where standard requires physician specifically vs. PLHCP (licensed health care professional)

### 4d. Written Medical Opinion / Determination
Most substance-specific standards require a written opinion to the employer. Note:
- What information the physician must provide
- What must be kept confidential (diagnosis, test results — typically not disclosed to employer)
- Recordkeeping requirements (OSHA 300 log, 29 CFR 1910.1020 employee medical records). For whether a case is recordable, first aid vs medical treatment, work limits or hearing loss, read `references/recordability-1904.md`

---

## Step 5 — Medical Removal Protections (MRP)

Not all standards include MRP. Check explicitly. Where MRP exists:

- **MRP trigger**: the clinical or biological finding that requires removal from exposure (e.g., for lead in general industry, OSHA uses one result ≥60 µg/dL or an average of three ≥50; DoD is stricter, see the overlay). A hearing threshold shift leads to follow-up and refitting, not MRP
- **Return-to-work criteria**: what must be achieved before the worker may return to exposure
- **Economic protections**: whether the standard requires maintenance of earnings, seniority, and benefits during removal (lead, cadmium, benzene, formaldehyde, methylene chloride and beryllium are among those that do; check the text of the standard)
- **Service members**: DoD lead removal levels apply to them too, but OSHA pay protection is not the mechanism
- **MRP record**: document in medical record; communicate determination to employer without revealing specific findings

If no MRP exists under the applicable standard, state this explicitly so the clinical record is clear.

---

## Step 6 — Clinical Translation

Translate the regulatory findings into practical OEM guidance for the specific exam type at hand. Identify which exam type applies (or ask if ambiguous).

For pre-placement, surveillance, FFD and return-to-work exams, also read `references/acoem-exams-and-ffd.md` (a summary of ACOEM practice guidance). Regulatory requirements always come first; use ACOEM for clinical practice where the standard is silent: keeping pre-placement exams job-related, whether surveillance is worthwhile, framing restrictions by capacity and risk rather than tolerance, modified duty and return-to-work goals, and treating an exam-driven causation question as provisional.

### Pre-Placement Exam
- What baseline measures are required before exposure begins?
- What findings, if any, would constitute a restriction or disqualification — and under what framework? (Civilians: 5 CFR 339, and direct threat analysis under 29 CFR 1630. Service members: MANMED Chapter 15 and community standards. Certification exams: only the elements listed in the Medical Matrix)
- Are there regulatory-specified baseline measurements (e.g., baseline audiogram within 6 months of first hazardous noise exposure; baseline blood lead before lead exposure)?
- What documentation must go to the employer vs. remain confidential?

### Medical Surveillance (Periodic) Exam
- What is the clinical purpose of this exam under the standard — is it to detect subclinical disease, establish trend data, or identify overexposure?
- Which findings trigger enhanced surveillance frequency, exposure modification, or MRP?
- What is the reporting pathway — written opinion to employer, notification to employee?

### Fitness-for-Duty (FFD) / Return-to-Work Exam
- Does the standard specify FFD criteria, or is this a clinical judgment call?
- For service members: note MANMED (NAVMED P-117) Chapter 15 and any special duty or community standard
- What documentation is required for the record and for the commander/employer?
- Write restrictions in terms of capacity, limitation, risk and restriction; tolerance is not a medical determination (ACOEM). Set function-based return-to-work goals and consider modified duty early.

### Respirator Medical Evaluation (if applicable under 1910.134)
- PLHCP review of the worker-completed questionnaire is the minimum; exam is required only if PLHCP determines it necessary or employer requires it
- PAPR vs. negative-pressure APF considerations
- Written recommendation to employer (fit/not fit; any limitations)
- Service members with a current Periodic Health Assessment and no deployment-limiting condition count as qualified (see the overlay)

---

## Output Format

ALWAYS produce a reference block using this exact template:

---

### 🔷 OSHA Standard Reference: [Hazard / Scenario Name]

**Applicable Standard(s)**
- [Standard name], [CFR citation] ([industry sector])
- [Navy or DoD rule if applicable] ([document and paragraph])
- *Setting assumed*: [ashore / afloat; civilian / service member / contractor]

**Exposure Limits**

| Parameter | OSHA PEL | Navy limit | NIOSH REL | ACGIH TLV |
|---|---|---|---|---|
| TWA | [value + units] | [value or "none found"] | [value + units] | [value + units] |
| STEL / Ceiling | [value or N/A] | [value or N/A] | [value or N/A] | [value or N/A] |
| Action Level | [value or N/A] | [value or N/A] | — | — |

*Governing limit*: [which one, and why]

> ⚠️ [Flag if PEL is less protective than REL/TLV — mandatory when divergence exists]

**Medical Surveillance Requirements**
- *Trigger*: [condition(s) that enroll a worker in the surveillance program]
- *Medical Matrix program*: [name and number, or "none"]
- *Frequency*: [initial / periodic / termination / triggered exam intervals]
- *Required components*: [history, physical, biological monitoring, ancillary testing]
- *Written opinion*: [what must be communicated to employer; what must be kept confidential]

**Medical Removal Protections**
- [MRP trigger / return criteria / economic protections — or "No MRP under this standard"]

**Navy and DoD Modifications**
- [What changes from OSHA, with citation; note any ashore/afloat difference; or "No Navy or DoD difference identified"]

**Clinical Translation — [Exam Type]**
> *What this means for the [pre-placement / surveillance / FFD / respirator] exam:*
- [Actionable guidance on what to do in the clinic, what to document, what to communicate]
- [Flag any direct threat, fitness standard, or Navy-specific considerations]
- [Note any gaps where regulatory guidance is absent and clinical judgment governs]

---

## Related skills

If the user is deciding how to sample, how to group workers, or whether measured results are acceptable against a limit, hand off to the `exposure-assessment-navy` skill if it is available; this skill supplies the standard, limit and surveillance trigger, and that one handles the sampling and interpretation. The `ih-site-visit-navy` skill covers the walk-through and survey report. For a full causation opinion, IME, fitness-for-duty or return-to-work evaluation of an individual worker, hand off to `oem-clinical-evaluation` if it is available.

---

## Edge Cases and Flags

**No specific OSHA standard exists**: State this explicitly. Apply GDC framework. Use NIOSH REL and/or ACGIH TLV as the benchmark for "recognized hazard." Note that medical surveillance is not required by regulation but may be indicated clinically or under Navy guidance (overlay, section 3).

**Multiple overlapping standards**: List all applicable standards. Note which takes primacy (typically the most substance-specific). Apply most protective medical surveillance requirement from any applicable standard.

**Conflicting Navy rule**: If a Navy rule looks less protective than OSHA, note it and refer it to the safety office. Only CNO N09F can approve a deviation, in writing. If two Navy or DoD documents disagree, cite both, prefer the newer DoD manual over an older service one, and say why.

**Army or Air Force question**: This version covers the Navy. Give the OSHA and DoD content, and say that the service-specific part needs that service's own guidance.

**Standard is outdated or under litigation**: Note this if known (e.g., the 1971 PELs for many solvents). Report the REL and TLV alongside the governing limit.

**Exam type unclear**: Ask the user which exam type (pre-placement, periodic surveillance, FFD, respirator evaluation) to tailor the Clinical Translation section. If the scenario makes it obvious, proceed and note the assumption.
