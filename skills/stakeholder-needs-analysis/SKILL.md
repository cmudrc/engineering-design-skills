---
name: stakeholder-needs-analysis
description: Organize stakeholder evidence into traceable, solution-neutral needs and expose conflicts or missing perspectives. Use in Phases 0, 1, or 4 when planning elicitation, interpreting observations or interviews, or reassessing needs after product testing.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "0,1,4"
---

# Stakeholder and Needs Analysis

Develop a defensible account of whose situation should improve and what the engineered system should enable. This skill interprets evidence and identifies research gaps; it does not simulate interviews, invent stakeholder findings, or set engineering specifications without a separate rationale.

## Establish the evidence

Start with the brief and any supplied observations, interview notes, service records, complaints, test feedback, or use scenarios. Record source, date or revision when known, context, and access limitations. Label an authored example, hypothetical scenario, or proposed interview question so it cannot be mistaken for observed stakeholder evidence.

Identify the decision the analysis should support and the perspectives likely to affect or experience the design. Distinguish user, buyer, maintainer, producer, installer, regulator, bystander, and other roles only when they matter to the system.

Use [assets/needs-analysis.md](assets/needs-analysis.md) for the artifact. [references/worked-example.md](references/worked-example.md) illustrates mixed operator, maintenance, and purchasing evidence for a lifting aid.

## Analyze stakeholders and needs

1. **Register evidence before interpretation.** Preserve the original meaning and context of each supplied statement or observation. Note sampling and access limits rather than generalizing from a single participant.
2. **Map relevant stakeholders.** Record each role's interaction with the system, decision authority, desired outcomes, burdens, and exposure to failure. Identify absent perspectives and avoid treating the buyer as a proxy for every user.
3. **Describe use scenarios and tasks.** Cover relevant setup, normal use, abnormal or degraded use, cleaning, maintenance, transport, storage, and disposal as supported by scope. Mark scenarios that are hypothetical and need observation.
4. **Interpret evidence as needs.** Translate evidence into positive, solution-neutral statements about outcomes or capabilities. Keep a trace to the source and preserve stakeholder-specific differences. Do not add a mechanism, target, or feature that the evidence does not require.
5. **Organize without erasing conflict.** Group duplicates and create a need hierarchy at a consistent level. Keep conflicts, contextual differences, and minority or high-consequence needs visible. Apply importance judgments only when their source and meaning are supplied.
6. **Plan the next elicitation.** Identify which missing perspective or uncertain interpretation could change the design. Propose observations, questions, or records to obtain; do not describe that planned research as completed.

## Quality checks and continuation

- Every claimed stakeholder finding has a source or is labeled as a hypothesis.
- Need statements describe what should be achieved, not a chosen component or implementation.
- Raw evidence and the analyst's interpretation remain distinguishable.
- Conflicting needs are retained instead of averaged into a false consensus.
- Hierarchy does not double-count the same need at parent and child levels.
- The sample and context support the scope of any generalization.
- Privacy-sensitive or identifying evidence is minimized in the working artifact.

Deliver an evidence register, stakeholder map, scenarios, traceable needs hierarchy, conflicts, gaps, and next research actions. In Phase 0 the result can clarify an opportunity and mission; in Phase 1 it supports specifications and concepts; in Phase 4 it can test whether developed-product evidence changes the understood needs. Reference: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapter 5. The analysis protocol, template, and example here are original adaptations.
