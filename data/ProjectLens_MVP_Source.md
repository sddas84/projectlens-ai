# Northvale Freight Carbon Intelligence Platform — April 2027 status source

Synthetic training case; reporting cutoff 30 April 2027. One curated source for ProjectLens AI. Extracted from the fictional supporting document set; section IDs retain provenance. Future periods are forecasts or plans, not actuals.

## [D07] Cost Forecast

Reporting cutoff: 30 April 2027. January–April are simulated historical observations; May–June actual EV and AC are not available. BAC €222,000. EAC = BAC / (EV/AC); VAC = BAC − EAC. Rounded for display only. Negative CV and VAC indicate unfavorable performance. April forecast assumes current cost efficiency persists, not an approved revised budget.

| Month | PV | EV | AC | CPI | SPI | CV | SV | EAC | VAC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jan | €17,000 | €17,000 | €17,500 | 0.971 | 1.000 | €-500 | €0 | €228,529 | €-6,529 |
| Feb | €45,000 | €45,000 | €46,500 | 0.968 | 1.000 | €-1,500 | €0 | €229,400 | €-7,400 |
| Mar | €74,000 | €74,000 | €77,500 | 0.955 | 1.000 | €-3,500 | €0 | €232,500 | €-10,500 |
| Apr | €144,000 | €132,000 | €140,500 | 0.940 | 0.917 | €-8,500 | €-12,000 | €236,295 | €-14,295 |

## [D09] Issue Log

Snapshot at 30 April 2027. Open issues are observed problems; they are not merely future risks. Due dates are planned resolution targets.

| ID | Issue | Severity | Owner | Due | Status / action |
| --- | --- | --- | --- | --- | --- |
| I01 | Carrier C changes schema without advance notice | High | Data Engineer | 2027-05-07 | Open; mapping workshop |
| I02 | Missing shipment weight in pilot sample | High | Data Engineer | 2027-05-10 | Open; reject/quarantine and request corrections |
| I03 | Factor version absent in 3% of records | Medium | Sustainability Lead | 2027-05-12 | Open; backfill traceability |
| I04 | Dashboard rounding mismatch | Low | Platform Engineer | 2027-04-20 | Closed; reconciliation fix |

## [D11] Milestone List

Baseline milestones are distinct from actual status. Phase completion is only confirmed through April for initiation, planning and design; build is not yet accepted.

| Milestone | Activity | Target | Status |
| --- | --- | --- | --- |
| Initiation | A02 | 2027-01-15 | Accepted |
| Planning | A05 | 2027-02-05 | Accepted |
| Design | A08 | 2027-03-05 | Accepted |
| Build | A13 | 2027-04-30 | Pending |
| Test | A17 | 2027-05-28 | Pending |
| Launch | A20 | 2027-06-18 | Pending |

## [D19] Quality Control Measurements

Pilot build snapshot as of 30 April; security and UAT not yet performed. Do not equate passing preliminary tests with go-live approval.

| ID | Metric | Target | Measured | Status | Owner |
| --- | --- | --- | --- | --- | --- |
| Q01 | Mandatory field completeness | ≥98% | 94.0% | Gap | Data Engineer |
| Q02 | Reference calculation error | ≤2% | 1.4% | Pass | Sustainability Lead |
| Q03 | Traceable factor records | 100% | 97.0% | Gap | Sustainability Lead |
| Q04 | Dashboard reconciliation error | ≤1% | 0.8% | Pass | QA Lead |
| Q05 | Critical security defects | 0 | Not tested | Pending | QA Lead |
| Q06 | UAT pass rate | ≥95% | Not tested | Pending | Operations Lead |

## [D21] Quality Report

Four preliminary metrics measured: two pass and two have gaps; two final-stage metrics remain pending. Completeness is 4 percentage points below target, factor traceability is 3 points below target. Recommend correcting I02 and I03 before build acceptance; no final security or UAT evidence exists.

| Priority | Action | Owner |
| --- | --- | --- |
| High | Correct missing weights and rerun sample | Data Engineer |
| Medium | Backfill factor version and audit lineage | Sustainability Lead |
| Gate | Complete security and UAT | QA / Operations |

## [D27] Risk Register

Risks are forward-looking residual exposures as of 30 April; I01–I03 are observed issues that may drive additional future impact. Probability score and numerical EMV probability are distinct estimates. Scores use P×I; opportunities are separately labeled.

| ID | Risk | P | I | Score | Probability | Impact EUR | Owner | Response |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RK01 | Carrier C mapping delays | 4 | 4 | 16 | 65% | €12,000 | Data Engineer | Mitigate; contract mapping |
| RK02 | Missing weights reduce coverage | 4 | 4 | 16 | 55% | €10,000 | Data Engineer | Mitigate; quarantine and correction |
| RK03 | Factor traceability gaps | 3 | 4 | 12 | 35% | €8,000 | Sustainability Lead | Mitigate; version audit |
| RK04 | Security test reveals critical defect | 2 | 5 | 10 | 20% | €15,000 | QA Lead | Mitigate; early test |
| RK05 | Operations training delay | 2 | 3 | 6 | 20% | €4,000 | Operations Lead | Mitigate; backup sessions |
| OP01 | Reuse ingestion connector | 3 | 3 | 9 | 45% | €6,000 | Platform Engineer | Enhance; reusable schema |

## [D28] Risk Report

As of 30 April 2027, five active threats and one opportunity are recorded. Two threats score high (16); two medium (12 and 10); one low (6). Threat EMV €19,900; opportunity EMV €2,700. Contingency remaining €14,000 of €18,000 (simulated €4,000 drawn within existing actual cost); management reserve €12,000 untouched. Threat EMV exceeds remaining contingency by €5,900. EMV is not a guaranteed spend. Recommend sponsor visibility and a recovery plan; do not assume reserve release.

| Decision requested | Proposed cost | Status |
| --- | --- | --- |
| Carrier C mapping assistance (CR04) | €4,500 | Pending CCB |
| Additional QA sampling | €1,800 | Proposed; PM review |
| Connector reuse investigation | Not estimated | Proposed; business case needed |

## [D29] Schedule Data

Baseline model: serial FS network; 120 working days; start 2027-01-04; finish 2027-06-18; total float zero. No calendar forecast is derivable solely from SPI. At April reporting cutoff the team estimates 7 working days of finish slippage due to carrier C recovery and testing dependencies; this is a simulated remaining-duration forecast, not an approved rebaseline.

| Item | Value |
| --- | --- |
| Critical path | A01 through A20 |
| Baseline finish | 2027-06-18 |
| Forecast slip | 7 working days |
| Forecast finish | 2027-06-29 |
| Schedule reserve | No separate reserve modeled |

## [D30] Schedule Forecast

Historical earned value schedule indicators for January–April. May–June are planned values only, not actual results. April calendar forecast is separately estimated using remaining durations (D29). SV is expressed in EUR of work, not days.

| Period | PV | EV | SV | SPI | Status |
| --- | --- | --- | --- | --- | --- |
| Jan | €17,000 | €17,000 | €0 | 1.000 | On plan |
| Feb | €45,000 | €45,000 | €0 | 1.000 | On plan |
| Mar | €74,000 | €74,000 | €0 | 1.000 | On plan |
| Apr | €144,000 | €132,000 | €-12,000 | 0.917 | Behind |
| May | €184,000 | Not available | Not available | Not available | Future plan |
| Jun | €222,000 | Not available | Not available | Not available | Future plan |

## [D33] Test and Evaluation Documents

Test plan and current evidence. Preliminary results are from the simulated build snapshot; final release tests remain pending. Release requires all Must requirements, zero critical defects, UAT ≥95% and sponsor sign-off. Test data is synthetic.

| Test | Requirement | Current result | Next action |
| --- | --- | --- | --- |
| T01 | R01 | Partial | Complete carrier C |
| T02 | R02 | 94% completeness | Correct weights |
| T03 | R03 | 1.4% error | Repeat final test |
| T04 | R04 | 97% traceability | Backfill factor versions |
| T05 | R05 | Pending | Run security tests |
| T06 | R06 | 0.8% difference | Repeat final test |
| T07 | R07 | Pending | Verify export |
| T08 | R08 | Pending | Train and sign handover |
| T09 | R09 | In progress | Complete digest |

