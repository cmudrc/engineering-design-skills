---
name: robust-design-tolerance-allocation
description: Assess engineering performance under noise, manufacturing variation, and uncertain inputs, then allocate tolerances or reduce sensitivity. Use in Phases 1–5 when variation affects a requirement; use optimization formulation for the nominal decision model, experimental planning for test design, and reliability analysis only when probability evidence supports reliability claims.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "1,2,3,4,5"
---

# Robust Design and Tolerance Allocation

Evaluate how performance changes when operating conditions, manufacturing dimensions, material properties, use, or other inputs vary. Choose a treatment that matches the evidence: bounded variation, measured random variation, scenarios, and lack of knowledge are different things.

## Establish the response and variation basis

Identify the phase, design revision, response or limit state, applicable scenarios, requirements, nominal model, controllable design choices, and available variation evidence. For every varying input, record units, source, sample or guarantee basis, range or distribution status, correlations, and whether the uncertainty is aleatory variation or lack of knowledge. Do not invent distributions, independence, process capability, or guaranteed bounds.

Use [assets/robustness-tolerance-record.md](assets/robustness-tolerance-record.md) for the artifact and [references/worked-example.md](references/worked-example.md) for a thermal-clearance example in which ignoring measured correlation changes the conclusion.

## Analyze variation and improve the design

1. **Define the performance model.** Express how design variables, noise factors, states, and scenarios produce the response. Trace requirements and reference conditions. Check dimensions, signs, limiting cases, and model validity before propagating variation.
2. **Classify the evidence.** Separate guaranteed or engineering bounds, empirical samples, fitted distributions, scenario values, and unresolved epistemic uncertainty. Identify common-cause effects and correlations. A tolerance interval on a drawing and a process standard deviation are not interchangeable.
3. **Choose the variation method.** Use deterministic worst-case analysis for consequential guaranteed bounds and interface limits; scenario analysis when credible conditions are discrete or evidence is sparse; first-order or root-sum-square propagation only for suitably linear responses with supported variance and dependence assumptions; and sampling or simulation for important nonlinear or coupled behavior when input models are justified. State what the chosen method cannot claim.
4. **Identify sensitivity and contributors.** Estimate how each factor changes the response over its relevant range. Include covariance or shared drivers when supported. Rank contributors by their effect on the decision, while keeping poorly known factors visible rather than assigning them favorable values.
5. **Develop robust responses.** Prefer changes that move the nominal design away from a limit, reduce sensitivity, isolate noise, remove a failure mechanism, or make a critical characteristic controllable and measurable. Compare performance, cost, production, service, and other consequences.
6. **Allocate tolerances.** Translate the response budget into component or process limits with sign conventions and units. Use manufacturing capability and cost evidence when available. Do not allocate a tolerance that the intended process has not demonstrated or use statistical tolerances as guaranteed extremes.
7. **Verify and update.** Define measurement-system checks, experiments, production evidence, and acceptance logic. Compare predicted and observed response distributions or extremes without discarding failures. Update assumptions, correlations, and tolerances when evidence changes.

## Quality checks and phase use

- The nominal response, response margin, and each variation contribution use the same reference condition.
- Worst-case sums, variance propagation, Monte Carlo results, and reliability statements are labeled according to their assumptions.
- Correlation is included when evidenced and left unresolved when unknown; independence is never a silent default for consequential decisions.
- A three-standard-deviation screen is not reported as a guarantee or a failure probability without a supported distribution and stable process basis.
- Tolerance changes identify the affected drawing or process revision, capability evidence, cost consequence, and verification plan.

Use the method in **Phase 1** to compare concept sensitivity, **Phase 2** to allocate subsystem margins and interfaces, **Phase 3** to establish dimensions and tolerances, **Phase 4** to refine models from test evidence, and **Phase 5** to relate intended-process variation to product response. Membership does not mean the same fidelity or probability claim is appropriate in every phase.

Method context: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapter 15; NIST/SEMATECH, [e-Handbook of Statistical Methods](https://www.itl.nist.gov/div898/handbook/). The record and example here are original.
