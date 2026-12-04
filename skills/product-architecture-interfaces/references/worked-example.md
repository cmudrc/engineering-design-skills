# Worked example: a drive cartridge with hidden coupling

All product details, requirements, and interface values below are synthetic teaching inputs. No cart has been built or tested.

## Decision and supplied basis

A team is developing a 24 V material-handling cart. Its Phase 1 concept uses a battery, motor controller, geared motor, driven wheel, chassis, steering hardware, and brake. A proposed service goal is to replace the drive hardware in less than 10 minutes. The architecture sketch is revision A; current and torque limits, mounting loads, and thermal limits have not been established.

| Function | Proposed physical element | Status |
|---|---|---|
| Store electrical energy | Battery pack | Proposed allocation from revision A |
| Modulate electrical power | Motor controller | Proposed allocation from revision A |
| Convert electrical energy to rotation | Motor | Proposed allocation from revision A |
| Transform and transmit torque | Gearbox and driven wheel | Proposed allocation from revision A |
| Support payload and react drive loads | Chassis | Proposed allocation from revision A |
| Receive the operator's motion command | Operator control and motor controller | Proposed shared allocation from revision A |
| Change travel direction | Steering hardware | Proposed allocation from revision A |
| Stop and hold the cart | Brake | Proposed allocation; holding scenario unresolved |

The basic functions are allocated, but that does not establish that the proposed boundaries are workable.

## Alternatives and change driver

**A1, drive cartridge:** group the controller, motor, gearbox, driven wheel, brake, and local harness into a replaceable cartridge. Keep the battery and main chassis outside it. This arrangement directly addresses the service-replacement goal.

**A2, integrated drive:** mount the controller and drive elements separately to the chassis. This may simplify structural and thermal paths, but replacement would involve more connections and alignment steps.

The alternatives are not ranked because service time, structural loads, temperature rise, connector selection, and production evidence are missing.

## Representative interface register

| ID and endpoints | Interaction | Variables / conditions | Current status | Verification needed |
|---|---|---|---|---|
| I1 battery → controller | Electrical energy | 24 V nominal; peak current unknown | Voltage supplied; current limit open | Duty-cycle model and measured current |
| I2 controller → motor | Electrical energy and command | Phase current, switching, motor feedback; values open | Proposed | Bench integration test |
| I3 gearbox → wheel | Mechanical rotation | Proposed peak wheel torque 35 N·m | Synthetic target; load cases open | Load model and torque test |
| I4 cartridge ↔ chassis | Structural and spatial | Drive reaction, impact load, fastener pattern, alignment; values open | Boundary shown in revision A only | Structural analysis and fit check |
| I5 cartridge → chassis / ambient | Thermal | Motor and controller loss, contact resistance, airflow; values open | Omitted from revision A | Thermal model and duty-cycle test |
| I6 cartridge ↔ technician | Human / service | Mass, access, connectors, alignment, isolation; values open | Ten-minute goal only | Timed service trial with safe isolation |

## Failure exposed by the method

A dependency matrix containing only electrical connections groups the controller, motor, and gearbox neatly. That cluster is not evidence of an independently replaceable module. The chassis reacts the drive torque, may provide the controller's heat path, locates the wheel, and controls service access. Omitting I4–I6 makes the cartridge appear less coupled than it is.

The observable success criterion for this analysis is that the architecture record preserves the proposed cartridge while exposing the structural, thermal, alignment, isolation, and service dependencies that cross its boundary. It must not call the cartridge validated or claim the 10-minute goal is met.

## Handoff

Retain both alternatives. In Phase 2, establish the drive load cases and duty cycle, define electrical and structural interface limits, assign interface owners, and compare service trials or representative integration prototypes. A replaceable cartridge becomes credible only when the cross-boundary requirements and verification evidence support it.
