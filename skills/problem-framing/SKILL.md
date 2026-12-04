---
name: problem-framing
description: Develop alternative, bounded engineering problem statements by separating symptoms, desired outcomes, fixed constraints, and assumed solutions. Use in Phases 0–1 when a request is ambiguous, solution-led, or likely to conceal a more useful design problem.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "0,1"
---

# Problem Framing and Reframing

Turn a rough request into a working problem frame that a team can investigate without treating an early solution as the requirement. Framing establishes what situation should change and what is inside the design decision; it does not select a project mission or convert the problem into a mathematical optimization model.

## Establish the evidence and decision

Start with the supplied brief, affected stakeholders, use context, existing system, desired outcomes, and stated constraints. Label direct observations, stakeholder reports, assumptions, hypotheses, and owner decisions separately. Preserve explicit commitments, but identify a proposed component or architecture as a proposed solution unless its status as a fixed constraint is supported.

Clarify what decision the frame must support. A useful frame can remain provisional when stakeholder evidence is thin.

Use [assets/problem-frame.md](assets/problem-frame.md) for the artifact. [references/worked-example.md](references/worked-example.md) shows how a request for a larger wheel becomes several testable problem frames.

## Develop and compare frames

1. **Parse the initial request.** Separate the observed or reported difficulty, its consequences, the desired change, and any solution already proposed. Do not promote a suspected cause to a fact.
2. **Set the initial boundary.** Identify users, other affected parties, operating scenarios, lifecycle stages, interfaces, and elements currently inside or outside the design scope. Record the source of genuine constraints.
3. **Build an outcome hierarchy.** Ask why the requested change matters until the stakeholder outcome is clear, and ask how it might be achieved only far enough to expose alternative functions or intervention points. Keep means distinct from ends.
4. **Generate materially different frames.** Vary the system boundary, stakeholder perspective, time horizon, or level of function. Each alternative must change what the team would investigate or design; paraphrases do not count as reframing.
5. **Inspect consequences.** For each frame, identify the alternatives it opens or excludes, the evidence it requires, its likely owner, and important risks of omission. Check whether a broader frame becomes too diffuse to act on.
6. **Select a working frame.** Recommend a bounded frame and explain why it is useful now. Record the project owner's decision separately, along with unresolved assumptions and evidence that would trigger another reframing.

## Quality checks and continuation

- Do not state that the proposed solution caused the problem without evidence.
- Keep a symptom, stakeholder outcome, function, and implementation choice in distinct fields.
- Do not discard a fixed safety, regulatory, platform, or interface commitment merely to create a broader design space.
- Check that each alternative frame leads to different design questions or candidate interventions.
- Identify stakeholders or lifecycle stages excluded by the working boundary.
- Treat an attractive frame as a hypothesis about where design effort will be useful, not proof that an opportunity is valuable.

Deliver the initial request, evidence labels, boundary, objective hierarchy, alternative frames, comparison, working frame, and next evidence. A Phase 0 frame can feed opportunity assessment or product planning. A Phase 1 reframe can redirect needs work, concept generation, or specifications when new evidence reveals that the current formulation is unhelpful.

Phase context: use in **Phase 0** to define an opportunity before committing to a mission, and in **Phase 1** to reconsider the problem as stakeholder and technical evidence develops. Reference: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapters 3–5; Kees Dorst, [“The core of ‘design thinking’ and its application”](https://doi.org/10.1016/j.destud.2011.07.006). The procedure, template, and example here are original adaptations.
