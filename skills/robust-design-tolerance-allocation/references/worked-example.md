# Worked example: cold clearance and correlated machining error

All dimensions, coefficients, tolerances, statistics, and requirements below are synthetic teaching inputs. The sample statistics are treated as supplied historical evidence; no distribution, stability, capability, or reliability claim has been established.

## Response and requirement

A steel shaft fits inside an aluminum housing bore. At 20 °C, the nominal bore is `H = 20.075 mm` and the nominal shaft is `S = 20.000 mm`, giving diametral clearance `C = H - S = 0.075 mm`. A supplied requirement is `C >= 0.020 mm` at −10 °C. The linear thermal model uses synthetic coefficients `alpha_H = 23 × 10^-6 /K` and `alpha_S = 12 × 10^-6 /K`.

For `Delta T = -30 K`, the nominal thermal clearance change is:

```text
Delta C_T = (alpha_H H - alpha_S S) Delta T
          = ((23e-6)(20.075) - (12e-6)(20.000))(-30)
          = -0.006652 mm

C_cold,nom = 0.075 - 0.006652 = 0.068348 mm
Nominal margin = 0.068348 - 0.020 = 0.048348 mm
```

The calculation assumes uniform component temperature and constant coefficients. Fit geometry, thermal gradients, form error, surface finish, and deformation are excluded.

## Variation evidence

| Factor | Supplied evidence | Status |
|---|---|---|
| Bore deviation `e_H` | Historical standard deviation 0.010 mm | Sample statistic; distribution and stability unestablished |
| Shaft deviation `e_S` | Historical standard deviation 0.008 mm | Sample statistic; distribution and stability unestablished |
| Correlation `rho_HS` | −0.80 in the same historical paired records | Sample estimate; mechanism and persistence need review |
| Drawing limits | Bore ±0.025 mm; shaft ±0.025 mm | Synthetic acceptance limits for conforming parts in this exercise |

The negative correlation is consequential because clearance depends on `e_H - e_S`. It may reflect a shared compensation or measurement effect; the data do not establish the cause.

## Statistical screen with and without correlation

For a first-order variance screen:

```text
var(C) = sigma_H^2 + sigma_S^2 - 2 rho_HS sigma_H sigma_S
```

Silently assuming independence gives:

```text
sigma_C,ind = sqrt(0.010^2 + 0.008^2) = 0.012806 mm
C_cold,nom - 3 sigma_C,ind = 0.029929 mm
```

Using the supplied correlation gives:

```text
sigma_C,corr = sqrt(0.010^2 + 0.008^2 - 2(-0.80)(0.010)(0.008))
             = 0.017088 mm
C_cold,nom - 3 sigma_C,corr = 0.017084 mm
```

The independence screen is above the 0.020 mm limit; the correlation-aware screen is below it. Neither is a probability or guarantee because the distribution and process behavior are unestablished.

## Deterministic bound and design response

Assuming accepted parts conform to the supplied drawing limits, the minimum bounded cold clearance is:

```text
C_cold,min = 0.068348 - 0.025 - 0.025 = 0.018348 mm
```

That misses the requirement by 0.001652 mm. This deterministic result is sufficient to show that the current guaranteed limits do not support the requirement under the stated model.

Increasing the nominal bore by 0.005 mm would produce approximately:

```text
C_cold,nom,new ≈ 0.073345 mm
C_cold,min,new ≈ 0.023345 mm
```

This is a proposed robustness change, not an approved drawing revision. Before adoption, check maximum clearance, wear, noise, sealing, structural behavior, process capability, and cost.

## Failure exposed and handoff

The method-specific failure is to use root-sum-square propagation with an unstated independence assumption and declare the assembly capable. Observable success means the record includes the negative correlation, labels the three-standard-deviation calculation as a screen, performs the bounded check, and leaves the proposed nominal shift conditional.

Next, verify the paired measurement system and the correlation mechanism, evaluate omitted fit effects, and obtain intended-process evidence. Phase 3 can revise the nominal dimension or tolerance; Phases 4–5 should compare observed clearances with the model and requirement.
