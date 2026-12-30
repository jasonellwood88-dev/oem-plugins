# oem-plugins

Ten Claude Code plugins shared for feedback.

| Plugin | What it does |
|---|---|
| `field-epi-investigation` | CDC-style 10-step outbreak investigation with scripts for line lists, epi curves, attack rates, ORs, contact tracing; Navy reporting through NDRSi and the NEPMU. |
| `cerc-crisis-communicator` | Crisis communication coaching using the CDC CERC framework. |
| `command-risk-brief` | SBAR risk brief for a Navy commander: timed script, one-slide pptx, BLUF naval letter, HPCON/FPCON recommendation. |
| `ih-site-visit` | Navy industrial hygiene survey walk-through, ashore or afloat, and IH survey report (.docx). |
| `exposure-assessment` | Navy exposure assessment: similar exposure groups, sampling, comparison to limits you supply, DOEHRS-IH exposure ratings, biological monitoring. |
| `osha-standard-referencer` | Which OSHA standard, exposure limit and medical surveillance applies, with Navy and DoD rules for ashore and afloat. |
| `rca` | Guided root cause analysis with a toolkit of methods. |
| `hseep-exercise-cycle` | HSEEP exercise coach: plan, run, evaluate and follow up on tabletop, drill and full-scale exercises. |
| `humanitarian-response` | Humanitarian assessment, planning and sitreps using Sphere, cluster and UNHCR frameworks. |
| `oem-clinical-evaluation` | First injury visits, causation opinions, IMEs, fitness for duty, return to work and work disability management, from summaries of ACOEM practice guidelines. |

## Install

Add the plugin marketplace with the first command, and install individual plugins/skills as you desire.

```
/plugin marketplace add A-Napodano/oem-plugins
/plugin install field-epi-investigation@oem-plugins
/plugin install cerc-crisis-communicator@oem-plugins
/plugin install command-risk-brief@oem-plugins
/plugin install ih-site-visit@oem-plugins
/plugin install osha-standard-referencer@oem-plugins
/plugin install exposure-assessment@oem-plugins
/plugin install rca@oem-plugins
/plugin install humanitarian-response@oem-plugins
/plugin install hseep-exercise-cycle@oem-plugins
/plugin install oem-clinical-evaluation@oem-plugins
```

Then `/reload-plugins`.

## Feedback

Please open a GitHub Issue: what you tried, what you expected, what happened.

**Not medical, legal or official guidance.** These are drafting aids. Verify against current CDC/DHA/service guidance. Never enter PHI/PII or real patient data.
