# Worked example: portable event container

All inputs below are synthetic. The register illustrates proposed requirements; no product has been verified.

## Rough request and evidence

“Can you turn what we’ve learned about the cooler into specs?”

The supplied notes say that one staff member moves 24 sealed 355 mL cans from storage to service tables; the container must be placed through a measured storage opening 520 mm wide by 480 mm high by 600 mm deep; and the organizer wants the drinks to remain “acceptably cold” during a two-hour service period. The notes do not give starting temperature, ambient conditions, opening frequency, coolant configuration, allowable final temperature, acceptable handling force, or a user population.

## Partial register

| ID | Requirement or open specification | Status and source | Verification logic |
|---|---|---|---|
| R-01 | The container shall hold at least 24 sealed 355 mL cans in its service configuration. | Proposed required threshold from supplied task note. Coolant volume remains an open interface with R-04. | Inspection using the defined can geometry and intended coolant configuration. The latter must be established before the test is complete. |
| R-02 | The service-ready container shall be insertable into and removable from a 520 × 480 × 600 mm storage opening. | Required scenario from measured opening. This avoids inventing zero-clearance external dimensions. | Demonstration with a representative opening and the agreed insertion orientation; acceptance requires entry and removal without damage. Handling-clearance criteria remain open. |
| R-03 | One member of the intended staff population shall be able to move the service-ready container over the defined route. | Need is supported; metric and threshold are open. | Develop route, payload, posture, force, and user-population criteria before specifying a test. “One person can carry it” is not yet verifiable. |
| R-04 | Drinks shall remain within an accepted temperature limit for the two-hour service scenario. | Requirement intent is supported, but the temperature metric, limit, and protocol are open. | Define starting temperature, ambient profile, openings, drink sampling location, coolant, and maximum final or time-history temperature with the owner. Then write the test and acceptance rule. |

## Why the open entries remain open

Setting R-04 to 5 °C merely because it sounds plausible would fabricate a stakeholder decision and a test boundary. Similarly, using the storage-opening dimensions as the product's maximum dimensions would ignore clearance, handles, insertion orientation, and measurement tolerance.

The next step is to obtain a representative service profile and an explicit owner decision about acceptable drink temperature, then run a feasibility estimate or benchmark before baselining the thermal requirement. Observe staff handling the current load to define R-03. The register can support concept work now because it shows what is required, what is proposed, and what evidence is still missing.
