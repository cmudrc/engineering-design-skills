---
name: failure-modes-design-risk
description: Identify and prioritize engineering failure modes by linking functions, effects, mechanisms, evidence, controls, and verification. Use in Phases 1–5 for prospective design-risk analysis or to structure investigations; use incident or root-cause methods for an observed event, and do not treat this skill as safety certification or a quantitative reliability analysis.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "1,2,3,4,5"
---

# Failure Modes and Design Risk Analysis

Find credible ways an engineered system can lose, degrade, or perform an unintended function, then connect each mode to consequences, possible mechanisms, existing controls, and targeted action. Preserve uncertainty rather than manufacturing numerical risk precision.

## Establish scope and method

Identify the phase, product revision, functions, architecture, operating and environmental scenarios, life-cycle stages, requirements, failure evidence, and existing controls. Include normal operation, relevant transitions, transport, setup, foreseeable misuse, wear, maintenance, and disposal when they affect the decision. State the system boundary and the people or neighboring systems exposed to each effect.

Choose a method that fits the question. Use design FMEA for bottom-up function or element failure modes; a fault tree for combinations leading to a defined top event; hazard analysis for energy sources and consequence controls; or a focused mechanism review when physics dominates. An observed failure may seed the analysis, but its cause remains a hypothesis until a separate investigation establishes it.

Use [assets/failure-risk-record.md](assets/failure-risk-record.md) for the artifact and [references/worked-example.md](references/worked-example.md) for a hand-powered lift example in which invented ratings would hide consequential uncertainty.

## Analyze and act

1. **Define intended functions and scenarios.** Trace each function to requirements and operating conditions. Identify interfaces, energy sources, stored energy, environmental exposure, and states such as startup, shutdown, fault recovery, and maintenance.
2. **State failure modes precisely.** Describe the loss, degradation, intermittent behavior, or unintended function at the item or functional level. Keep the mode separate from its effect and from a proposed cause. “Broken” alone rarely gives enough information to act.
3. **Trace local and system effects.** Follow the consequence to the next higher level, user, environment, production process, or service activity. Identify which requirement or stakeholder outcome is affected and what evidence supports the consequence.
4. **Develop cause and mechanism hypotheses.** Relate modes to loads, material behavior, geometry, control logic, interfaces, wear, environment, human interaction, or process variation. Mark hypotheses and missing evidence. Do not turn temporal association or an anecdote into a demonstrated cause.
5. **Assess controls and detection.** Distinguish prevention, detection before effect, detection after effect, and response. Check whether a control is independent of the failure it is meant to detect and whether it exists in the current revision.
6. **Prioritize transparently.** Use consequence, exposure or occurrence evidence, detectability, uncertainty, and control adequacy. If an organization supplies ordinal scales, retain their definitions and explain ties and limitations. Do not invent severity, occurrence, or detection ratings, multiply arbitrary ordinals as though they were physical risk, or let a low guessed occurrence hide a severe consequence.
7. **Define actions and verification.** Prefer eliminating a mechanism or reducing exposure through design before relying only on detection or instructions, when feasible. Connect each action to an owner, revision, verification task, acceptance basis, and residual uncertainty. Reanalyze affected modes after the change.

## Quality checks and phase use

- Modes, effects, causes, controls, evidence, and actions occupy distinct fields.
- Consequential interfaces and life-cycle scenarios are included, not only nominal component operation.
- Existing controls are verified for the current revision; a planned control is not credited as present.
- Numerical probabilities, ratings, and risk-priority numbers appear only with traceable definitions and evidence, and their limits remain explicit.
- Closed actions identify verification evidence and residual risk or uncertainty; completion of a table does not establish safety.

Use the method in **Phase 1** to differentiate concept mechanisms, **Phase 2** to expose architecture and interface risks, **Phase 3** to refine parts and controls, **Phase 4** to update risks from test evidence, and **Phase 5** to investigate production-intent variation and service preparation. Escalate hazards and decisions through the project's applicable engineering, safety, and regulatory processes.

Method context: IEC 60812:2018, *Failure modes and effects analysis (FMEA and FMECA)*; NASA, [*Systems Engineering Handbook*](https://www.nasa.gov/reference/systems-engineering-handbook/), Rev. 2 (2016), risk-management guidance. The record and example here are original.
