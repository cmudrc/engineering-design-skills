---
name: product-architecture-interfaces
description: Map product functions to physical elements and define interfaces while comparing modular and integrated architectures. Use in Phases 1–2 when function allocation, chunking, dependency, or change propagation is unresolved; use functional modeling first when the functions themselves are unclear, and detail design for final geometry and tolerances.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "1,2"
---

# Product Architecture and Interfaces

Describe how product functions are allocated to physical elements, how those elements are grouped, and what must cross each boundary. Treat architecture as a design decision supported by evidence, not as a diagram that becomes valid when its boxes look tidy.

## Establish the architecture decision

Identify the current phase, system boundary, functional model, candidate concepts, fixed components, change drivers, and decision to be made. Record whether each function, dependency, and constraint is observed, supplied, calculated, or proposed. If the system's functions or flows remain unclear, develop a provisional functional model before assigning components.

Use [assets/architecture-interface-record.md](assets/architecture-interface-record.md) for the artifact and [references/worked-example.md](references/worked-example.md) for a material-handling cart example in which a plausible module boundary conceals structural and thermal dependencies.

## Develop and compare architectures

1. **Map functions to physical elements.** Relate each required function to the elements that perform it. Mark one-to-one, many-to-one, and one-to-many allocations and identify unallocated functions. A component list alone is not an architecture.
2. **Define candidate chunks.** Group elements into physical or organizational chunks and explain the change driver for each boundary, such as product variety, service replacement, supplier ownership, manufacturing, upgrade, packaging, or performance. Compare modular and integrated arrangements without assuming either is universally preferable.
3. **Register interfaces.** For each boundary, identify the material, energy, signal, spatial, structural, thermal, or human interaction that crosses it. State direction, variables and units, operating conditions, limits, ownership, evidence source, and verification method when known. Keep unknown interface requirements visible.
4. **Represent consequential dependencies.** Use an interface diagram or dependency structure matrix when it clarifies coupling. Define what every matrix entry means and distinguish observed dependencies from desired or hypothesized ones. Clustering can suggest chunks; it does not validate loads, compatibility, controls, or change isolation.
5. **Evaluate complete alternatives.** Compare function coverage, interface count and difficulty, change propagation, commonality, variety, service, manufacturing, supplier coordination, packaging, performance, and integration risk. Avoid counting interfaces as equally difficult or scoring unsupported preferences.
6. **Define ownership and verification.** Assign responsibility for each consequential interface and specify the model, inspection, test, or integration event that will establish it. Track assumptions and proposed limits separately from released interface requirements.

## Quality checks and handoff

- Every required function is allocated, deliberately shared, or explicitly unresolved.
- Each claimed module boundary identifies the dependency it is intended to contain and the cross-boundary interactions that remain.
- Interface variables use compatible units, reference frames, conventions, and operating conditions.
- A clustered matrix, low interface count, or replaceable package is not treated as proof of modularity, independence, or serviceability.
- Architecture tradeoffs remain connected to the project's actual change drivers and evidence.
- Phase 2 handoff identifies subsystem responsibilities, open interfaces, owners, and verification tasks rather than presenting a block diagram as a completed design.

In **Phase 1**, compare alternative function-to-element schemes and identify architecture-dependent concept risks. In **Phase 2**, establish chunks, subsystem responsibilities, interfaces, layout implications, and integration evidence. Detailed dimensions, fits, and tolerances remain Phase 3 work unless they are needed to resolve the architecture decision.

Framework and method context: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapters 2 and 10. The record and example here are original adaptations.
