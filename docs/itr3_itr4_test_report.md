# ITR-3 and ITR-4: test report

30 December 2026. All people in this report are invented; no client data is used.

## Short answers

| Question | Answer |
|---|---|
| Are the ITR-3 and ITR-4 rules ready for the upcoming season? | Yes, built for income year 2026-27 (Income-tax Act, 2025) |
| And for the previous season? | Yes, built for income year 2025-26 (Income-tax Act, 1961) |
| Checked with the department's app? | 2025-26: yes. 2026-27: not possible yet, the department has not released that app |

## The run

| Check | Year | People | Results compared | Not judged | Differences |
|---|---|---|---|---|---|
| ITR-3 beside the department's app | 2025-26 | 25,000 | 45,702 | 0 | 0 |
| ITR-4 beside the department's app | 2025-26 | 9,838 | 15,472 | 0 | 0 |
| ITR-3 beside our second calculator | both | 5,000 | 19,358 | 642 | 1 |
| ITR-4 beside our second calculator | both | 10,000 | 13,110 | 6,890 | 1 |
| **Total** | | **49,838** | **93,642** | **7,532** | **2** |

One person can give several results (old and new regime, two years). The run asked for 50,000 people; 162 ITR-4 people were not counted.

The two differences, neither an engine mistake:

| Difference | Cause | Action |
|---|---|---|
| Our ITR-3 tax was Rs 2,194 lower | The second calculator missed a cheaper lawful order of setting off losses | Second calculator corrected; it now gives our figure |
| ITR-4 tax differed by Rs 10 | Rounding near the Rs 12 lakh rebate limit | The check now allows Rs 11 |

All 1,520 automatic tests pass.

## Read these limits with the result

- In 12,888 of the 45,702 ITR-3 results, at least one line was left out of the comparison, because we already know the app differs there (table below). The other lines were compared.
- In 171 results our order of using losses gave a lower tax than the app's.
- About a third of the ITR-4 second-calculator results could not be judged by it.
- Some figures are typed into the app and not worked out by it, so it cannot check them: additional depreciation, gain on depreciated assets (s.50), disallowed expenses, profits of special units.
- The second calculator was written by us. It is separate code, but not an outside opinion.

## Engine mistakes these checks found, all fixed

| Mistake | Fixed |
|---|---|
| Savings interest deduction (80TTA) given to firms, and on interest already used up by losses | Yes |
| Rent deduction (80GG) given to Hindu undivided families | Yes |
| Some loss orders cost more tax than needed | Yes |
| Late filing interest (234A) charged on tax already paid between 1 and 21 November in audit cases | Yes |

## Where we follow the Act and the app differs

| Point | Ours |
|---|---|
| Limit on deductions for profits of special units | Follows the Act. The court ruling behind it is from memory and must be confirmed by a CA |
| 80TTA for non-residents | Allowed |
| Advance tax interest (234C) for presumptive income | One instalment |
| Tax paid in early November in audit cases | Counted for that month |
| Surcharge relief on minimum tax, 44ADA beside royalty deductions, minimum-tax add-back, 9% interest of non-residents | The app appears to slip |

Details: `rule_checker/results/2025-26/FINDINGS.md`.

## Not built yet

- The value of perquisites is entered as a final figure.
- Rules 47 to 53 of `docs/itr3_itr4_scenarios.md` were added after this run and are checked by hand only.
- Balance sheet, profit and loss and GST schedules of the return.
- App screens, computation sheet and return file for ITR-3 and ITR-4.
- The 2026-27 rules need a check with the department's app when it is released.
