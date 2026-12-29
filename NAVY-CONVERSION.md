# Army → Navy conversion inventory

Status: **draft mapping for review. No skill files changed yet.**
Scope: all nine plugins in this fork. Search covered every `.md`, `.py`, `.json` and `.csv` file.

Navy references below are from memory and must be checked against current issuances (chapter numbers especially, marked *verify*). Approve or correct the mapping before any edits.

---

## 1. Workload by skill

| Skill | Army-specific load | What changes |
|---|---|---|
| **ih-site-visit** | Heavy (~70 refs across SKILL.md, report-template, hazard-prompts, rac-tables) | Built on DA Pam 40-503 end to end: OEL hierarchy, RAC tables (App E), shop priority codes (App D), survey frequency, USAPHC report format. Needs a rewrite around OPNAVINST 5100.23 / 5100.19 and the NMCPHC IH Field Operations Manual, plus new shipboard hazard prompts. |
| **osha-standard-referencer** | Heavy (`army-overlay.md` 43 refs, SKILL.md 18) | Replace `army-overlay.md` with a `navy-overlay.md`; Level 3 of the workflow points to it. Add the ashore/afloat split and the Medical Surveillance Matrix. |
| **command-risk-brief** | Moderate, but includes code and a Word template | AR 25-50 memo → SECNAV M-5216.5 (naval letter / memorandum). Needs a new `.dotx` template and changes to `scripts/build_memo.py` (it hard-codes "Department of the Army" and AR 25-50 paragraph rules). HPCON/FPCON are DoD-wide and stay. |
| **exposure-assessment** | Light (5 refs) | DA Pam 40-503 named as the program that overrides; sampling guidance drawn from the DCPH-A IH Sample Analysis Guide (keep as a source, add Navy lab/guide equivalent). |
| **field-epi-investigation** | Light in the skill, ~30 refs inside source documents | Skill text: "installation commander", Army toolkit notes. The communicable-disease toolkit files are copies of an **Army source document** (DCPH-A phone numbers, "Soldiers at FTX"); recommend leaving them intact as sources and adding a Navy contacts note (NEPMUs) rather than editing them. AFRME and DRSi are DoD-wide and stay. |
| cerc-crisis-communicator | None | No change. |
| hseep-exercise-cycle | None | No change (FEMA/HSEEP is federal). |
| humanitarian-response | None (one false hit: "Salvation Army") | No change. |
| rca | None | No change. |

---

## 2. Proposed mapping

### Programs and regulations

| Army (current text) | Navy replacement | Notes |
|---|---|---|
| DA Pam 40-503, Army Industrial Hygiene Program | **OPNAVINST 5100.23** (Navy SOH Program Manual, ashore) and **OPNAVINST 5100.19** (Navy SOH Program Manual for Forces Afloat); **NMCPHC IH Field Operations Manual** for survey method | Army has one pamphlet; Navy splits ashore vs afloat. Skills should ask which applies. |
| DA Pam 40-503 surveillance appendices | **NMCPHC Medical Surveillance Procedures Manual and Medical Matrix** | This is the Navy source for exam triggers, frequency and components by stressor. |
| AR 40-5, Preventive Medicine | **NAVMED P-5010**, Manual of Naval Preventive Medicine | |
| AR 385-10, Army Safety Program | OPNAVINST 5100.23 / 5100.19; **OPNAVINST 5102.1** (mishap reporting) | USMC: MCO 5100.29. |
| AR 40-501, Standards of Medical Fitness | **MANMED (NAVMED P-117), Chapter 15** | USMC uses the MANMED too. |
| "MOS-specific retention standards" | Rating / NEC-specific standards (Navy); MOS (USMC) | |
| MEDCOM Reg 40-36 and MEDCOM policy memos | BUMEDINSTs (6260-series, occupational health) and NMCPHC technical manuals | *verify* exact numbers. |
| DA Pam 40-501, Hearing Program (85 dBA criterion) | **DoDI 6055.12** (DoD Hearing Conservation) plus the Navy hearing conservation chapters of 5100.23 / 5100.19 | DoDI is joint; the 85 dBA TWA / 140 dB peak criteria are DoD-wide. *verify* chapter numbers. |
| DA Pam 40-21, Ergonomics | Navy ergonomics program chapter of OPNAVINST 5100.23 | *verify* chapter. |
| AR 11-34, Respiratory Protection | Respiratory protection chapters of OPNAVINST 5100.23 / 5100.19 | *verify* chapters. |
| TB MED 507 / TC 4-02.1, Heat | **NAVMED P-5010 Ch. 3** and the heat stress chapter of OPNAVINST 5100.19 (afloat); USMC MCO 6200.1 | Afloat heat stress (PHEL curves) has no Army equivalent: new content. |
| TB MED 513, Asbestos | Asbestos chapter of OPNAVINST 5100.23 / 5100.19 | *verify* chapter. |
| TB MED 510, Waste anesthetic gases | NMCPHC WAG guidance | *verify*. |
| DA Pam 40-11, Army Public Health Program (TB) | **BUMEDINST 6224.8** (Navy TB control program) | *verify* current revision. |
| AR 700-48, Depleted uranium | Keep the DoD-level DU references; note Navy has no separate program | |
| AR 25-50, Preparing and Managing Correspondence | **SECNAV M-5216.5**, DON Correspondence Manual | Standard naval letter / memorandum format. |

### Organizations

| Army | Navy | Notes |
|---|---|---|
| USAPHC / APHC / DCPH-A (Aberdeen) | **NMCPHC / DCPH-Portsmouth** | Navy's center moved under DHA as DCPH-P. |
| Installation public health / MEDDAC | **NEPMU** (Navy Environmental and Preventive Medicine Unit) and the MTF's preventive medicine / IH department | NEPMUs are the field-support analog. |
| Installation Safety Officer / Preventive Medicine Officer | Command safety office; Preventive Medicine Officer / Industrial Hygiene Officer | |
| MEDCOM | BUMED | |

### People and places

| Army | Navy |
|---|---|
| Soldier | Sailor / Marine |
| Garrison, installation | Installation, base, ship, command |
| Installation commander | Commanding Officer (CO); installation CO / Region Commander ashore |
| Army civilian (GS/NAF) | DON civilian (GS/NAF) |

### Keep as-is (DoD-wide, Navy uses them)

DOEHRS-IH, DRSi, AFRME (Armed Forces Reportable Medical Events), HPCON (DoDI 6200.03), FPCON, MTF, RAC 1–5 scale (severity I–IV × probability A–D), EO 12196, all OSHA / NIOSH / ACGIH content.

---

## 3. Decisions for you

1. **Ashore, afloat, or both?** Afloat adds new content (OPNAVINST 5100.19, shipboard heat stress, confined/enclosed spaces, ship survey format). Recommendation: both, with the skill asking which.
2. **Include USMC?** Navy medicine supports Marines; adding MCO references is small extra work.
3. **Source documents in field-epi-investigation:** leave the Army toolkit copies intact and add a Navy contacts note (recommended), or edit them?
4. **Names:** rename the changed plugins (e.g. `osha-standard-referencer-navy`) so they can be installed alongside the Army versions. Recommendation: rename only the four that change.
5. **Memo template:** do you have a SECNAV M-5216.5 Word template (letter or memo) from your command? If not, I'll build one.

---

## 4. Suggested order of work

1. osha-standard-referencer (smallest heavy one: one overlay file plus SKILL.md).
2. exposure-assessment (light).
3. ih-site-visit (largest).
4. command-risk-brief (needs the memo template and script change).
5. field-epi-investigation notes.
6. Rename plugins, update `marketplace.json` and READMEs, install your fork alongside the Army one.
