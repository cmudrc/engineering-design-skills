---
name: functional-modeling-decomposition
description: Represent what an engineered system must do through solution-neutral functions and material, energy, and signal flows. Use in Phases 1–2 to clarify system boundaries, decompose a design problem, compare functional structures, or prepare concept and architecture work.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "1,2"
---

# Functional Modeling and Decomposition

Describe required transformations before assigning them to components. A functional model exposes flows, modes, and coupled subproblems; it does not prove feasibility or define the product architecture.

## Establish the model basis

Start with the brief, system boundary, stakeholder outcomes, requirements, operating scenarios, and existing architecture commitments. Identify the decision the model should support and choose an abstraction level consistent with it. If component names appear in the brief, preserve actual constraints but translate proposed components into the functions they are meant to perform.

Use [assets/functional-model.md](assets/functional-model.md) for the artifact. [references/worked-example.md](references/worked-example.md) develops a function structure for a hand-powered fluid dispenser across charging, dispensing, and cleaning modes.

## Build and review the model

1. **Define the boundary and external flows.** Identify material, energy, and signal entering or leaving the system, along with source, destination, state, and relevant conditions. Include people and adjacent systems at the interface without silently absorbing them into the product.
2. **State the black-box function.** Express the overall transformation with an action and object or flow. Check that the inputs and outputs represent the desired outcome rather than a favored mechanism.
3. **Cover operating modes.** Include setup, normal operation, idle, shutdown, cleaning, service, and credible abnormal modes when they affect the decision. Do not force every mode into one undifferentiated chain.
4. **Decompose at a consistent level.** Break the overall function into action–object subfunctions that transform, transport, store, guide, control, connect, sense, or indicate relevant flows. Avoid mixing an entire system function with a minor implementation detail.
5. **Connect the functional structure.** Trace each flow through functions and branches. Mark sequencing, feedback, shared flows, and mode-dependent paths. Check accumulation, losses, waste, and conservation implications where relevant.
6. **Check coverage and solution neutrality.** Trace needs and requirements to functions, identify orphan functions and uncovered requirements, and replace unjustified component names. Record functions that are fixed by an existing architecture rather than pretending the model is solution-free.
7. **Identify design subproblems.** Use the structure to locate coupled functions, critical interfaces, unknown transformations, and opportunities for concept generation or architecture allocation. Keep alternate structures when evidence does not support one decomposition.

## Quality checks and continuation

- External flows reconcile with the declared boundary and operating modes.
- Functions use action–object language and describe intended transformations rather than parts.
- The model does not omit enabling, control, safety-related, cleaning, maintenance, or waste functions relevant to the scope.
- Conservation checks distinguish stored, transformed, discharged, leaked, and unaccounted material or energy.
- A function's presence does not imply that a physical principle can perform it at the required scale or condition.
- Decomposition detail is sufficient for the decision without prescribing geometry prematurely.

Deliver the boundary, flow ledger, black-box function, modes, functional structure, coverage check, assumptions, and design subproblems. In Phase 1 the result supports concept generation and morphological synthesis; in Phase 2 it supports function-to-chunk allocation and interface definition. Reference: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapter 7; Hirtz et al., [“A functional basis for engineering design”](https://doi.org/10.1007/s00163-001-0008-3). The procedure, template, and example here are original adaptations.
