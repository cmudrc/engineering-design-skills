# Worked example: lifting mechanisms with a sensitive ranking

All alternatives, measurements, prices, preference statements, and requirements are synthetic teaching inputs. The calculations illustrate a value model; they do not validate any lifting mechanism.

## Decision and viability

A team must choose a lifting mechanism for an 80 kg fixture over 0.5 m. A supplied hard requirement says the mechanism must hold the load after loss of power. Three candidates remain after concept generation.

| Alternative | Evidence | Power-loss holding requirement |
|---|---|---|
| A: lead-screw actuator | Synthetic bench measurements and quote | Pass in the stated bench configuration |
| B: braked chain drive | Synthetic bench measurements and quote | Pass in the stated bench configuration |
| C: belt actuator | Supplier speed and price claims; brake not specified | Unknown; keep conditional and do not score as viable |

Alternative C's missing holding evidence is not a zero score and not permission to waive the requirement. The nominal comparison below is limited to A and B.

## Criteria, evidence, and supplied preferences

The decision owner supplied three criteria and linear teaching scales. Cycle time is valued from 0 at 10 s to 1 at 5 s; recurring cost from 0 at $500 to 1 at $300; and planned service interval from 0 at 5,000 cycles to 1 at 20,000 cycles. Values outside those anchors would require an explicit rule rather than silent extrapolation.

| Criterion | Weight and stated swing | A | B | Evidence type |
|---|---|---:|---:|---|
| Cycle time | 0.40 for the 10 s → 5 s swing | 8 s | 6 s | Synthetic bench mean under the same load and travel |
| Recurring unit cost | 0.35 for the $500 → $300 swing | $420 | $360 | Synthetic quotes with the same quantity basis |
| Planned service interval | 0.25 for the 5,000 → 20,000 cycle swing | 20,000 | 10,000 | Synthetic maintenance-plan estimates; not life demonstrations |

The weights are supplied teaching preferences about the stated swings. They are not inferred from words such as “important.” For this exercise, the decision owner authorizes an additive model and provisionally treats the three preference dimensions as independent over the stated ranges; that assumption remains open to review. Unplanned downtime is not added as another criterion because no independent downtime evidence exists and it could double count the service consequence.

## Transparent calculation

Linear value scores are:

```text
A: time = (10 - 8) / 5 = 0.400
   cost = (500 - 420) / 200 = 0.400
   service = (20000 - 5000) / 15000 = 1.000

B: time = (10 - 6) / 5 = 0.800
   cost = (500 - 360) / 200 = 0.700
   service = (10000 - 5000) / 15000 = 0.333
```

Nominal aggregate values:

```text
A = 0.40(0.400) + 0.35(0.400) + 0.25(1.000) = 0.550
B = 0.40(0.800) + 0.35(0.700) + 0.25(0.333) = 0.648
```

B is preferred within this stated additive model. The score is not a physical performance quantity, and the estimates do not establish cycle life.

## Sensitivity and failure exposed

As an exploratory sensitivity case, increase the service-interval weight to 0.45 and divide the remaining 0.55 between time and cost in their original 4:3.5 ratio. The resulting weights are approximately 0.293 for time, 0.257 for cost, and 0.450 for service.

```text
A ≈ 0.293(0.400) + 0.257(0.400) + 0.450(1.000) = 0.670
B ≈ 0.293(0.800) + 0.257(0.700) + 0.450(0.333) = 0.565
```

The order reverses. This sensitivity case is not a new stakeholder preference; it shows that the nominal recommendation depends materially on the service tradeoff. The method-specific failure would be to assign arbitrary equal weights, score C's missing holding evidence favorably, double count service and downtime, and announce an unconditional winner.

Observable success means the trade record gates C on the hard requirement, traces the value scales and weights, preserves the uncertain service evidence, and reports the reversal. The next useful work is to clarify the owner's service preference and obtain comparable service-life evidence. The owner records the final selection separately.
