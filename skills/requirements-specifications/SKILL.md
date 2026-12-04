---
name: requirements-specifications
description: Translate accepted needs and constraints into measurable, traceable engineering requirements with explicit targets and verification logic. Use in Phases 1–4 to create, allocate, review, or revise specifications without inventing unsupported values.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "1,2,3,4"
---

# Requirements and Specifications

Create requirements that preserve stakeholder meaning while making intended performance and verification inspectable. Keep confirmed requirements, proposed targets, preferences, and design choices distinct. A blank target with a plan to resolve it is more useful than false precision.

## Establish the basis

Start with a bounded system, stakeholder needs, operating and lifecycle scenarios, applicable commitments, benchmark or model evidence, and decisions already made. Record provenance for every numerical value. If the source or authority for a target is missing, mark it proposed or open.

Use [assets/requirements-register.md](assets/requirements-register.md) for the artifact. [references/worked-example.md](references/worked-example.md) shows a portable-container specification with an intentionally unresolved thermal protocol.

## Develop and manage requirements

1. **Define scope and scenarios.** State the system boundary, lifecycle stage, operating condition, interfaces, and relevant users. A requirement is ambiguous when its subject or applicable condition is unclear.
2. **Trace needs and constraints.** Assign stable IDs and connect each requirement to a need, externally imposed constraint, risk control, or owner decision. Do not create a mandatory value from an analyst preference.
3. **Choose observable metrics.** Express one main obligation per requirement. Specify the metric, units, direction, operating condition, and threshold, range, or target. Preserve useful preference ranges separately from pass/fail limits.
4. **Set values with provenance.** Derive values only from supplied evidence, documented calculations, authorized standards, benchmarks, or explicit decisions. Show the model and assumptions for calculated values. Mark unresolved targets and state how they will be set.
5. **Define verification.** Identify inspection, analysis, demonstration, or test; the product revision and configuration; measurement boundary; and acceptance logic. Do not claim verification has occurred when only a plan exists.
6. **Check the set.** Examine coverage, conflicts, duplication, feasibility, coupled metrics, and accidental solution commitments. Allocate requirements to subsystems only when interface and system-level implications remain traceable.
7. **Control changes.** Record baseline status, revision, rationale, authority, and downstream effects when a requirement changes. A revised number with altered conditions is a change in meaning, not a clerical update.

## Quality checks and continuation

- Replace vague terms such as “lightweight,” “durable,” or “easy” with a metric and condition, or identify the work needed to define one.
- Check units, sign conventions, ranges, environmental conditions, and denominators.
- Do not set a target equal to the best benchmark without a rationale for stakeholder value and feasibility.
- Avoid embedding an unapproved material, component, or architecture in a performance requirement.
- Ensure the proposed verification can distinguish pass from fail at the stated boundary.
- Keep aspirational targets separate from required thresholds and retain missing evidence.

Deliver the scoped register, traceability, verification plan, conflicts, open targets, and revision decisions. The set can guide concept evaluation in Phase 1, subsystem allocation in Phase 2, detailed design in Phase 3, and evidence-driven revision in Phase 4. Reference: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapter 6. The register structure and example here are original adaptations.
