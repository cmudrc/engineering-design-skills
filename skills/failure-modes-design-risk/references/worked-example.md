# Worked example: a hand-powered lift without invented risk scores

All design details, requirements, observations, and test records below are synthetic teaching inputs. This analysis does not certify the lift or establish a failure probability.

## Scope and evidence

A hand-cranked mechanism lifts an 80 kg fixture. Revision A uses a cable drum, hook with a manual latch, crank handle, and ratchet pawl intended to hold the drum if the operator releases the handle. The supplied operating scenarios are lifting, holding, controlled lowering, foreseeable early handle release, pre-use inspection, and cable replacement.

Evidence consists of a revision-A architecture drawing; ten bench cycles at the rated load without a failure; and one unverified field report of handle kickback during lowering. The small bench record does not demonstrate life, and the field report does not establish a cause.

## Representative failure analysis

| ID | Function / scenario | Failure mode | Effect | Cause / mechanism status | Current control and evidence |
|---|---|---|---|---|---|
| FM1 | Hold load after handle release | Pawl does not engage a ratchet tooth | Drum reverses and load descends; handle may rotate | Wear, debris, spring loss, or tooth/pawl misalignment are hypotheses | Audible clicks and operator feel; no engagement indication or fault test supplied |
| FM2 | Transmit lifting force over service life | Cable loses load capacity through broken wires or corrosion | Cable rupture and dropped fixture | Bending fatigue, abrasion, and corrosion are credible mechanisms; life data absent | Pre-use visual inspection; no supplied discard criterion or inaccessible-region check |
| FM3 | Lower load under control | Crank accelerates or kicks back | Hand impact or loss of control | Load back-driving the drum is a hypothesis; the anecdote supports an event, not the cause | Operator grip and pawl procedure; revision-A lowering behavior unverified |
| FM4 | Retain fixture at hook | Manual latch remains open or does not close | Fixture can disengage when the line unloads or swings | Foreseeable setup error or latch interference | Visual check only; no positive status indication supplied |

## Priority without false numerical precision

No organization-defined severity, occurrence, or detection scales were supplied. Assigning 1–10 values and multiplying a risk-priority number would fabricate distinctions. A guessed low occurrence for FM1 could also hide the consequence of uncontrolled descent.

FM1 and FM2 receive immediate design and verification attention because they can remove the load path or holding function, current controls are weak, and life or fault evidence is absent. FM3 also warrants prompt investigation because there is a relevant report and the current control depends on operator reaction. FM4 needs a design/use review and representative setup testing. This ordering is qualitative and does not estimate event frequency.

## Actions and verification

| ID | Proposed action | Verification basis | Status |
|---|---|---|---|
| FM1 | Evaluate a load-holding brake or redundant engagement feature; inspect pawl geometry and contamination sensitivity | Fault-insertion and release tests across stated loads and relevant wear/contamination conditions; acceptance criteria must be established before testing | Proposed |
| FM2 | Establish bend-radius, material, inspection-access, and replacement requirements | Cable-load and cycle evidence tied to the selected cable, drum, environment, and discard criteria | Proposed |
| FM3 | Instrument a controlled-lowering test and inspect the back-driving and handle-energy paths | Retain handle speed/torque records and reproduce or reject specific mechanism hypotheses | Proposed investigation |
| FM4 | Evaluate a self-closing or positively indicated retention feature | Representative setup, unloading, and swing tests with defined acceptance criteria | Proposed |

## Failure exposed and handoff

The method-specific failure is to invent occurrence and detection ratings from ten successful cycles and one anecdote, calculate risk-priority numbers, and treat the resulting order as objective. Observable success means the analysis keeps modes, effects, and causes separate; preserves the weak evidence; prevents severe modes from being dismissed by guessed occurrence; and ties each action to verification.

The next handoff is a revision-controlled action and test plan. Any safety or regulatory determination must follow the project's applicable process; this table alone does not establish acceptable residual risk.
