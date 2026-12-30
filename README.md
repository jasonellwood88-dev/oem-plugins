# oem-plugins-navy

Ten Claude Code plugins for occupational and environmental medicine and public health.

This is a Navy conversion, forked from [A-Napodano/oem-plugins](https://github.com/A-Napodano/oem-plugins). Five plugins carry a `-navy` suffix: their Army regulations have been replaced with Navy and Marine Corps instructions, so they can be installed alongside the originals. The other five are unmodified copies, except `oem-clinical-evaluation`, which is new here. See [NAVY-CONVERSION.md](NAVY-CONVERSION.md) for what changed and the source for each rule. Changes here are not sent upstream.

| Plugin | What it does |
|---|---|
| `field-epi-investigation-navy` | CDC-style 10-step outbreak investigation with scripts for line lists, epi curves, attack rates, ORs, contact tracing; Navy reporting through NDRSi and the NEPMU. |
| `cerc-crisis-communicator` | Crisis communication coaching using the CDC CERC framework. |
| `command-risk-brief-navy` | SBAR risk brief for a Navy commander: timed script, one-slide pptx, BLUF naval letter, HPCON/FPCON recommendation. |
| `ih-site-visit-navy` | Navy industrial hygiene survey walk-through, ashore or afloat, and IH survey report (.docx). |
| `exposure-assessment-navy` | Navy exposure assessment: similar exposure groups, sampling, comparison to limits you supply, DOEHRS-IH exposure ratings, biological monitoring. |
| `osha-standard-referencer-navy` | Which OSHA standard, exposure limit and medical surveillance applies, with Navy and DoD rules for ashore and afloat. |
| `rca` | Guided root cause analysis with a toolkit of methods. |
| `hseep-exercise-cycle` | HSEEP exercise coach: plan, run, evaluate and follow up on tabletop, drill and full-scale exercises. |
| `humanitarian-response` | Humanitarian assessment, planning and sitreps using Sphere, cluster and UNHCR frameworks. |
| `oem-clinical-evaluation` | First injury visits, causation opinions, IMEs, fitness for duty, return to work and work disability management, from summaries of ACOEM practice guidelines. |

## Install

Add the plugin marketplace with the first command, and install individual plugins/skills as you desire.

```
/plugin marketplace add jasonellwood88-dev/oem-plugins
/plugin install field-epi-investigation-navy@oem-plugins-navy
/plugin install cerc-crisis-communicator@oem-plugins-navy
/plugin install command-risk-brief-navy@oem-plugins-navy
/plugin install ih-site-visit-navy@oem-plugins-navy
/plugin install osha-standard-referencer-navy@oem-plugins-navy
/plugin install exposure-assessment-navy@oem-plugins-navy
/plugin install rca@oem-plugins-navy
/plugin install humanitarian-response@oem-plugins-navy
/plugin install hseep-exercise-cycle@oem-plugins-navy
/plugin install oem-clinical-evaluation@oem-plugins-navy
```

Then `/reload-plugins`.

## Feedback

Please open a GitHub Issue: what you tried, what you expected, what happened.

**Not medical, legal or official guidance.** These are drafting aids. Verify against current CDC/DHA/service guidance. Never enter PHI/PII or real patient data.
