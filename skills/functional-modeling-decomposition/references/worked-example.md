# Worked example: hand-powered fluid dispenser

This is a synthetic early-stage exercise. It defines functions without demonstrating flow rate, metering accuracy, cleanliness, or physical feasibility.

## Rough request

“Can you map what this dispenser actually has to do before we pick parts?”

The brief requires manual energy input, a refillable supply of liquid, delivery of a selected dose, prevention of unintended discharge, and a cleaning mode. Dose range, liquid properties, hygiene criteria, allowable effort, and service environment are unresolved. A pump, valve, bottle, or piston has not been selected.

## Boundary and black box

The product boundary includes the dispenser but excludes the operator, bulk refill source, receiving vessel, and cleaning-water supply. External flows include bulk liquid and rinse water as material inputs; dispensed liquid, retained liquid, and waste rinse as material outcomes; human mechanical energy; user command signals; and status feedback.

The black-box function is **deliver a selected quantity of supplied liquid to a receiving vessel using human energy while controlling unintended flow and enabling cleaning**.

## Functional structure by mode

| ID | Action–object function | Main flow | Modes |
|---|---|---|---|
| F1 | Accept bulk liquid | Refill liquid enters product boundary | Refill |
| F2 | Contain available liquid | Liquid is retained pending use | Refill, idle, dispense |
| F3 | Receive user command | Desired dispense or stop action enters as a signal | Dispense |
| F4 | Receive human energy | Operator energy crosses the boundary | Dispense |
| F5 | Transform energy to drive liquid | Human energy becomes a useful fluid-driving action | Dispense |
| F6 | Meter selected quantity | Flow or delivered quantity is bounded by the selected dose | Dispense |
| F7 | Transport liquid to outlet | Liquid moves from retained supply to receiving vessel | Dispense |
| F8 | Prevent unintended flow | Liquid is retained when discharge is not commanded | Idle, refill, dispense |
| F9 | Indicate relevant status | Readiness, dose completion, or refill need is conveyed | Refill, dispense, idle |
| F10 | Admit cleaning medium | Rinse material enters wetted flow paths | Cleaning |
| F11 | Contact and remove residue | Cleaning medium interacts with retained residue | Cleaning |
| F12 | Discharge cleaning waste | Rinse and removed residue leave the boundary | Cleaning |

The sequence among F5, F6, and F7 is not yet fixed; a concept could meter before driving, meter through displacement, or measure delivered flow. That is an architecture and concept decision.

## Checks and handoff

A first draft that listed “bottle → pump → valve → nozzle” would prematurely choose components and omit command, feedback, unintended-flow control, and cleaning-waste paths. The revised model also exposes a balance question: liquid entering through F1 must be dispensed, retained, lost, or removed during cleaning. The current evidence cannot quantify those terms.

Next, establish fluid properties, dose requirements, cleaning criteria, and allowable human effort. Then use the functions as rows in concept generation and compare alternative ways to allocate metering, energy conversion, flow control, and cleaning access.
