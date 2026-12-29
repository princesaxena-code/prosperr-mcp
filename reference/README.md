# Reference: law and official documents for the income of 2025-26 (AY 2026-27) and 2026-27 (tax year 2026-27)

Look here first when making or checking a rule. Go to the web only for something that is missing or may have changed since the dates below.

PDFs stay on this computer: git ignores them. The `.txt` file beside each PDF is its text.

## Finding a section

`law/income_tax_act_1961_sections.tsv` gives the line range of each section, and `income_tax_rules_1962_rules.tsv` does the same for rules.

```bash
grep -E $'^44AD\t' reference/law/income_tax_act_1961_sections.tsv
sed -n '8313,8355p' reference/law/income_tax_act_1961.txt
```

Search the text file directly if a section is not in the index. Tables can lose their layout in the text: check the PDF before relying on one.

## What is here

| File | What it is | Used for |
|---|---|---|
| `law/income_tax_act_1961` | The Act as amended by the Finance Act 2026, printed 22 May 2026 | All |
| `law/income_tax_rules_1962` | The Rules as on 1 Apr 2026 (HRA 2A, perquisites 3, 80G, 80GG, relief u/s 89) | All |
| `law/finance_act_2025`, `finance_act_2026` | Gazette copies. Slab rates for AY 2026-27 are in the First Schedule, Part I, of the 2026 Act | All |
| `law/income_tax_act_2025` | The new Act, as amended by the Finance Act 2026. For income from April 2026 | 2026-27 |
| `law/income_tax_rules_2026` | The new Rules | 2026-27 |
| `notifications/cost_inflation_index_2026_27.txt` | Index 384, Notification 85/2026 of 15 Jul 2026 | 2026-27 |
| `notifications/taxation_and_other_laws_amendment_act_2026.txt` | Exempts Government securities of foreign portfolio investors. Nothing else for ITR-1 and ITR-2 individuals | 2026-27 |
| `cbdt/validation_rules/itr1` to `itr4` | Checks the portal runs on each return, v1.0 (May and June 2026) | One per form |
| `cbdt/schemas/` | Official JSON structure of ITR-1 to ITR-4, downloaded 4 Dec 2026 | Filing JSON |
| `cbdt/utilities/ITR1...` | Official ITR-1 Excel utility v1.2. `tests/test_official_utility.py` runs its formulas | ITR-1 |
| `cbdt/utilities/ITR2...` | Official ITR-2 Excel utility v1.5. `tests/test_itr2_official_utility.py` runs its formulas | ITR-2 |
| `cbdt/utilities/offline_1.2.5/` | All ITR-1 and ITR-2 formulas of the common offline utility v1.2.5. `tests/test_offline_utility.py` and `tests/test_interest_on_portal.py` run them | ITR-1, ITR-2 |
| `cbdt/form_itr_u.txt` | Form ITR-U, notified 31 Mar 2026 | ITR-U |
| `notifications/due_date_audit_cases_circular_07_2026` | Due date for audit cases moved from 31 Oct to 21 Nov 2026. Other due dates unchanged | ITR-3 |
| `notifications/cost_inflation_index_2001_to_2025.txt` | Index for capital gains, typed from a portal screenshot | ITR-2, ITR-3 |
| `notifications/icds_87_2016` | Income computation standards for business income | ITR-3 |
| `notifications/exempt_income_guide` | Department guide to exempt income | All |
| `notifications/condonation_circular_11_2024_notes.txt` | Our notes on late refund claims with permission u/s 119(2)(b) | All |
| `notifications/gratuity_*`, `leave_encashment_*`, `retrenchment_*` | Exemption limits | All |

## Before applying a passage of the Act

- **Bold square brackets in the PDF:** Finance Act 2026 changes. Check the effective date before using one for AY 2026-27.
- **Medium square brackets in the PDF:** Finance Act 2025 changes from 1 Apr 2026. These apply to AY 2026-27.
- The text file does not show which bracket is which, so check the footnote or the PDF.
- The Act text starts with a stray copy of section 139.

## `our_earlier_work/`: not a source of law

Copied from our other projects. Useful as checklists and test ideas, but confirm every figure against the law above.

| File | What it is |
|---|---|
| `rule_catalogue_itr1_to_itr4.md` | List of the rules a full ITR-1 to ITR-4 engine needs |
| `rates_ay2026_27.json` | Rates and limits, including surcharge, capital gains, 44AD, 44ADA and 44AE |
| `input_sources.md` | Which document each input comes from (Form 16, AIS, 26AS) |
| `worked_cases.md`, `cases/` | Invented cases with that engine's own results. They have not been matched with the department's utility |
| `mock_cases_itr1.md` | Invented ITR-1 cases |

## Missing

- Return forms, validation rules, schemas and utilities for tax year 2026-27: not published by 29 Dec 2026
- Offline utilities for ITR-3 and ITR-4
- Full text of CBDT circulars 11/2024 (condonation), 28/2016 (age on 1 April) and 2/2015 (interest u/s 234A)
