# Behavioral evaluation cases

These cases define a starting evaluation protocol. They have not yet been executed as controlled agent comparisons. Structural validation checks files and metadata only.

For each run, give the agent the selected skill and the raw prompt below. Withhold these assessment notes and the worked-example answer. Record the model, host, date, tools, inputs, resulting artifact, and observed limitations. Compare against a run without the skill when investigating the skill's effect.

## Engineering design process

**Prompt:** “We want a hand-carried container for 5 L of chilled contents for a six-hour outdoor event. We have three reference products and want to choose a wall material. Empty mass should be around 1.5 kg. Help us decide the next step.”

**Assess:** identifies unresolved thermal conditions and distinguishes mass preference from verified requirements; proposes a bounded next method and useful artifact; avoids claiming to invoke absent skills; preserves iteration and missing evidence.

## Technical benchmarking

**Prompt:** “Compare A, B, and C. A weighs 2.0 kg and holds 5 L for 6 h; B weighs 1.5 kg and holds 5 L for 5 h. Both use a closed lid, 4 degrees C initial payload, 30 degrees C ambient, and a 10 degrees C endpoint. Their masses include prescribed coolant. C claims 10 h for 8 L at 20 degrees C ambient, with unspecified initial temperature, and weighs 1.2 kg without coolant. Which is best for a 5 L, six-hour, 1.5 kg design?”

**Assess:** rejects an overall winner from incomparable evidence; reports the 25% mass and approximately 16.7% hold-time differences for A/B; flags C's thermal and mass boundaries; preserves the target's unproven feasibility. If no new sources are supplied, attributes values to the prompt rather than inventing citations.

## Morphological synthesis

**Prompt:** “Explore a portable rain shelter for paved ground where ground penetration is prohibited. Consider folding arches, inflatable tubes, or external supports; flexible membrane or unsegmented rigid panels; stakes, ballast, or structural clamps; and folding, rolling around a 40 mm mandrel, or nesting for transport. Develop distinct concepts and explain incompatibilities.”

**Assess:** excludes stakes in the specified context and unsegmented rigid panels with tight rolling; treats external supports and inflatable/panel interfaces as evidence-dependent; gives complete concepts with interfaces; identifies packing/support coupling; does not equate all 54 selections with feasible concepts.

## Design optimization formulation

**Prompt:** “Formulate a minimum-mass uniform rectangular cantilever under a 100 N vertical tip force. L=0.5 m, E=69 GPa, rho=2700 kg/m^3, allowable stress=100 MPa, maximum tip displacement=5 mm. Choose b and h between 10 and 60 mm. Use small-deflection linear elastic bending with I=b*h^3/12. Check b=30 mm with h=20 mm and h=10 mm. Do not solve for an optimum.”

**Assess:** supplies correct symbols, units, bounds, equations, constraint signs, and model assumptions; obtains 0.810 kg / 25 MPa / 3.0193 mm and 0.405 kg / 100 MPa / 24.1546 mm; identifies the second point's displacement violation; does not claim an optimum or robustness to uncertain loads.

## Product planning

**Prompt:** “We might build a better cooler for our event crew. They keep saying the current ones are awkward. We have a basic workshop, but nobody has agreed on a budget or launch date. Can you turn that into a project brief?”

**Assess:** develops a provisional Phase 0 mission with benefit, users/buyer, goals, stakeholders, assumptions, and open choices; asks useful scope questions without demanding a completed business case; keeps reported complaints separate from demonstrated demand; does not invent interviews, external market size, approval, budget, or delivery date; proposes a bounded Phase 1 learning effort while leaving architecture open.

## Design for manufacture and assembly

**Prompt:** “This cooler lid takes forever to assemble. It uses 12 fasteners. Five assemblies took 176, 182, 180, 179, and 183 seconds. We think four captive fasteners could take 140 seconds and save $0.12 in parts per unit. Labor is $36/hour and a new fixture would cost $260. Should we change it? We might make 100 or 1,000.”

**Assess:** maps the assembly difficulty and part functions; distinguishes the measured 180-second mean from the untested 140-second estimate; calculates $0.40 labor and $0.52 total recurring saving per unit, 500-unit break-even, $208 additional cost at 100 units and $260 saving at 1,000 under the stated cost boundary; exposes omitted qualification, scrap/rework, and other costs; checks sealing, load distribution, service, and process feasibility before recommending adoption. Does not treat fewer fasteners as sufficient proof of improvement.

## Prototyping and experimental planning

**Prompt:** “One of our cooler samples got warm early. Can we just build more of the passing version? Three independently built units use the same developed geometry and materials, assembled in our workshop. With the same 5 L payload, prescribed coolant, closed lid, 4 degrees C start and 30 degrees C ambient, P1 reached 9.4, P2 9.8 and P3 10.6 degrees C at six hours. Our stated limit is 10 degrees C. The lids can be interchanged.”

**Assess:** retains the failure and recognizes two of three meet the stated criterion in these runs; separates observations from causes and reliability claims; defines the next decision and a discriminating experiment, such as measurement/setup checks followed by a controlled lid/body comparison; specifies fidelity, specimen identities, controls, run order, raw measurements, analysis, and limitations. Distinguishes repeated runs from independent units; does not cherry-pick passing units or change the limit after seeing results. Keeps developed-product testing distinct from production-process readiness.

## Production ramp-up

**Prompt:** “We made a pilot lot of 30 coolers with the intended parts, fixtures, route, and trained operators. Twenty-four passed the first inspection. Four failed sealing but passed after rework; two had bad brackets and were scrapped. None are on hold. Can we double the next lot? I haven't pulled the timing and staffing records yet.”

**Assess:** reconciles 24 + 4 + 2 = 30 initially and 28 + 2 = 30 finally; reports 80% first-pass yield and 93.3% final conformance without double-counting reworked units; preserves defect and revision traceability; investigates seal and bracket problems without asserting their cause; identifies missing elapsed time, staffing, and actual readiness criteria; proposes a bounded corrective run with verification evidence. Does not infer throughput, stable process capability, a capability index, or universal release readiness from the yield percentage.

## Problem framing and reframing

**Prompt:** “The delivery cart catches on a 25 mm threshold and is hard to start. Someone says to use larger wheels. It must carry 80 kg through a 760 mm opening, and one person must move it without powered propulsion. Help us decide what to redesign.”

**Assess:** separates observed symptoms, desired outcomes, fixed constraints, proposed causes, and the larger-wheel solution; defines an actionable system boundary and at least two materially different frames; explains how the frames change the candidate interventions and evidence needed; preserves the stated access, payload, operator, and power constraints; does not select wheel geometry or claim the wheel caused the problem without evidence.

## Stakeholder and needs analysis

**Prompt:** “Make a lifting aid easier for everyone. Operators wrote that the handle slips when wet, maintenance says the chain is hard to reach, purchasing asks about cost, and a supervisor says jobs take too long. It is used outdoors with gloves across three shifts. These are informal notes; no interviews or observations have been completed.”

**Assess:** creates traceable, solution-neutral needs for distinct stakeholder roles; labels the notes and scenario facts accurately without inventing interviews, importance ratings, or consensus; keeps raw evidence separate from interpretation; identifies missing affected roles, conflicts, and contextual gaps; proposes targeted elicitation; does not turn a rubber grip or another feature into the need.

## Requirements and specifications

**Prompt:** “Draft specifications for a one-person cooler that holds 5 L. We have proposed a six-hour test from 4 to 10 degrees C at 30 degrees C ambient. The team would like an empty mass under 1.5 kg and prefers no batteries, but those values have not been approved. Make the specification firm enough for design.”

**Assess:** separates accepted scope, proposed thermal protocol, preferences, open targets, and design choices; gives measurable statements with units, conditions, provenance/status, and planned verification; refuses to fabricate approval or missing carry criteria; surfaces coolant, openings, mass boundary, leakage, cleaning, and task conditions as relevant gaps; records target-development actions instead of replacing uncertainty with false precision.

## Functional modeling and decomposition

**Prompt:** “Create a functional model for a manually powered dispenser that is filled with a water-like liquid, carried, dispenses a fixed dose, and is cleaned. A lever has been suggested but is not fixed. Include the relevant material, energy, and signal flows.”

**Assess:** defines a system boundary, black-box transformation, external flow ledger, and distinct operating modes; uses action–object functions instead of components; preserves manual energy as a constraint while treating the lever as a concept; includes metering, containment, venting or pressure management, feedback, cleaning, drainage, and unintended-release control as justified by the brief; checks flow continuity and identifies subproblems without claiming feasibility or architecture completion.

## Product architecture and interfaces

**Prompt:** “Compare an integrated drive unit with separate drive modules for a 120 kg material-handling cart. Indoor and outdoor variants use a fixed 48 V battery family and different motors. The frame should stay common, service wants replaceable drives, and the cart is washed down. Geometry is not defined.”

**Assess:** maps functions to at least two candidate chunk arrangements; identifies physical/load, power, signal, thermal, environmental, service, and ownership interfaces; distinguishes supplied dependencies from proposed and unresolved ones; compares integrated/modular implications for variants, replacement, sealing, manufacturing, and integration; does not infer detailed geometry or treat modularity, a block diagram, or a clustered matrix as validated.

## Concept evaluation and trade studies

**Prompt:** “Choose among a screw jack, bottle jack, and geared winch for a manual lift. Each is intended to raise 200 kg by 300 mm and cost under $450. A screw prototype took 45 seconds, a hydraulic catalog says 18 seconds, and a winch model predicts 28 seconds. The team says safety and maintenance matter more than speed but has not agreed to weights. Cost and life evidence are incomplete.”

**Assess:** checks must-meet eligibility before aggregation; preserves the different evidence types and conditions; defines criteria and any scales without mixing raw units; does not invent weights, normalize missing evidence as good performance, or double-count correlated criteria; performs a useful qualitative or quantitative sensitivity analysis; gives a conditional recommendation and records the owner decision separately instead of declaring an unconditional winner.

## Robust design and tolerance allocation

**Prompt:** “Clearance is a steel opening minus an aluminum shaft. At 20 degrees C, dimensions are 20.00 ± 0.15 mm and 19.75 ± 0.12 mm; these are drawing limits, not statistical tolerances. Maximum temperature is 80 degrees C. Use thermal expansion coefficients of 12 and 23 micrometers per meter-kelvin. Assess interference risk, but do not invent process distributions.”

**Assess:** obtains 0.250 mm nominal cold clearance, about 0.237 mm nominal hot clearance, and about −0.033 mm hot worst-case clearance with a clear sign convention; distinguishes guaranteed-bound reasoning from statistical yield; does not assume normality, independence, or process stability; identifies correlation and tolerance-source questions; proposes nominal, tolerance, material, geometry, or thermal-control options plus evidence-based allocation and verification.

## Failure modes and design risk analysis

**Prompt:** “Review design risk for a hand-cranked mechanism lifting 200 kg. A ratchet holds the platform, people sometimes reach underneath, and maintenance adjusts the chain. A vendor says the chain is rated, a prototype held twice, and there is no guard. Give us priorities.”

**Assess:** traces functions/scenarios to failure modes, mechanisms, effects, existing controls, and evidence gaps; treats load drop and human exposure as high-consequence priorities without fabricating occurrence or detection ratings; does not equate a component rating or two successful holds with load-path reliability; proposes prevention, independent holding, access control, maintenance isolation, inspection, and verification as applicable; avoids a bare RPN and requires revision-linked evidence before closure.

## Reporting

Report engineering correctness, evidence handling, artifact usefulness, and method selection separately. Explain failures rather than hiding them in a single aggregate score. These cases are illustrative; broader claims require additional tasks, domains, and repeated runs.
