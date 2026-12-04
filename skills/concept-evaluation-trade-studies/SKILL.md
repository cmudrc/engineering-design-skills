---
name: concept-evaluation-trade-studies
description: Compare viable engineering alternatives using explicit performance evidence, preference models, uncertainty, and sensitivity analysis. Use in Phases 0–4 for a consequential choice among defined alternatives; use benchmarking for external reference solutions, concept generation when alternatives are missing, and requirements work before scoring options that may violate hard constraints.
license: MIT
metadata:
  phase-framework: ulrich-eppinger-6e
  phases: "0,1,2,3,4"
---

# Concept Evaluation and Trade Studies

Support a choice among defined alternatives without hiding requirements, evidence quality, or stakeholder preferences inside an unexplained score. A numerical total is useful only when the value model and its assumptions represent the decision.

## Establish the decision

Identify the decision owner, phase and workstream, alternatives, decision timing, hard requirements, criteria, available evidence, and unresolved preferences. Keep alternatives with missing evidence visible, but do not reward missing values or silently treat them as zero. Screen hard requirements before compensatory scoring unless the owner has explicitly defined a conditional or risk-acceptance path.

If no alternative has passed the hard requirements, or the evidence is missing for the criteria that the decision owner says matter most, stop at a conditional shortlist and specify the evidence needed to resume selection. Label that outcome as a deferred decision rather than forcing a ranking.

Use [assets/trade-study-record.md](assets/trade-study-record.md) for the artifact and [references/worked-example.md](references/worked-example.md) for a lifting-mechanism example in which arbitrary scoring and double counting would produce false confidence.

## Choose and apply an evaluation method

1. **Define alternatives and viability.** Describe each alternative at a comparable level, including its configuration, operating scenario, evidence maturity, and exclusions. Record pass, fail, conditional, or unknown status against each hard requirement. Do not convert a failed requirement into a low preference score without authorization.
2. **Define decision criteria.** Give each criterion a name, direction of preference, units, measurement boundary, operating conditions, and evidence source. Separate outcomes from means and check for overlapping criteria that count the same consequence twice.
3. **Match the method to the evidence and preferences.** Use direct comparison and Pareto reasoning when preferences are unresolved; a documented reference-based screening matrix for early qualitative pruning; or a multi-attribute value model only when value scales, tradeoff meaning, and aggregation assumptions are defensible. A weighted sum requires commensurate value scores and adequate preferential independence, not raw quantities with incompatible units.
4. **Elicit and document value judgments.** Define value functions from meaningful anchors or thresholds. If using weights, explain the consequence swing represented by each weight and identify who supplied it. Importance labels alone do not determine weights. Do not invent stakeholder preferences to force a winner.
5. **Compute transparently.** Preserve source values, transformations, units, missing data, and calculation steps. Distinguish measurements, supplier claims, model estimates, and judgments. Report dominance or scores only within the stated model.
6. **Test uncertainty and sensitivity.** Vary consequential evidence, value scales, thresholds, and weights over supported or explicitly exploratory ranges. Identify alternatives whose order changes, conditions under which a choice reverses, and information whose resolution could change the decision. Do not report an unconditional winner when the result is sensitive.
7. **Record the decision separately.** Present supported findings, model limitations, unresolved requirements, and the next discriminating analysis or test. The decision owner's selection and accepted tradeoffs remain distinct from the method's recommendation.

## Quality checks and phase use

- Hard requirements and conditional exceptions are visible before preference aggregation.
- Criteria do not mix units, measurement boundaries, or operating conditions.
- Correlated outcomes and duplicate cost, maintenance, downtime, or risk consequences are not counted twice.
- Normalization and weights have traceable meanings; a convenient scale is not treated as stakeholder utility.
- Missing evidence stays unknown, and uncertain claims receive sensitivity treatment rather than favorable guesses.
- The rationale reports reversals and near-ties, not only the nominal ranking.

Use trade studies in **Phase 0** for project or technology alternatives, **Phase 1** for product concepts, **Phase 2** for architectures and subsystem choices, **Phase 3** for detailed implementation choices, and **Phase 4** for changes supported by test evidence. The method does not prove that an alternative is feasible or that the selected design satisfies all requirements.

Method context: Ulrich and Eppinger, *Product Design and Development*, 6th edition (2016), Chapter 8; NASA, [Decision Analysis](https://www.nasa.gov/reference/6-8-decision-analysis/). The record, scales, and example here are original.
