# Input fields and where each comes from

For the data team: every field the computation engine accepts, and the document that normally holds it.

**Read this first**

- Field names are exact. An unknown field is rejected.
- Money is in rupees (a number, or a string such as `"1234.50"`). Dates are `YYYY-MM-DD`. Years are `"2024-25"`.
- **The "Source" column comes from general knowledge of these documents, not from a check of real files.** Confirm it against sample files before building an importer.
- AIS and TIS figures are what others reported. They can be duplicated, belong to a joint holder or be wrong. The client or advisor must confirm them.
- `*` marks a field that is required when its block is present.

| Code | Document |
|---|---|
| PRE | Pre-filled return data downloaded from the e-filing portal |
| 26AS | Form 26AS |
| AIS | Annual Information Statement |
| TIS | Taxpayer Information Summary |
| F16 | Form 16, with Part B and Form 12BA; payslips |
| BRK | Broker, mutual fund (CAMS / KFintech) or exchange statement |
| BANK | Bank statement, interest certificate, loan certificate |
| PY | Previous years' returns and assessment orders |
| BOOKS | Books of account, profit and loss account, balance sheet, audit report |
| PROOF | Receipts, deeds, certificates held by the client |
| ASK | Question to the client, or the advisor's choice |

"A → B" means: take it from A if present, otherwise from B.

## 1. Individuals and HUFs

### 1.1 Return and person

| Field | Meaning | Source |
|---|---|---|
| `assessment_year`* | For example `"2026-27"` | ASK |
| `person`* | | |
| `person.type` | `individual` (default) or `huf` | PRE (from PAN) |
| `person.date_of_birth` | Required for an individual | PRE |
| `person.resident` | true / false; required unless `stay` is given | ASK |
| `person.not_ordinarily_resident` | true / false | ASK |
| `person.stay` | In place of the two above: `days_this_year`*, `days_preceding_4_years`*, `days_preceding_7_years`*, `non_resident_years_of_preceding_10`*, `citizen`*, `person_of_indian_origin`, `left_for_employment_or_as_ship_crew`, `visiting_india`, `indian_income_over_15_lakh`, `liable_to_tax_elsewhere` | ASK (passport) |
| `person.government_employer` | true / false | F16 → ASK |
| `person.treaty_dividend_percent` | Non-resident only, 0 to 20 | PROOF (residency certificate), ASK |
| `regime_choice` | `new` or `old` | ASK |
| `filing.date` | Date of filing | ASK |
| `filing.accounts_audited` | true / false | BOOKS |
| `filing.transfer_pricing_report` | true / false | BOOKS |
| `filing.updated_return`, `filing.revised_return` | true / false | ASK |
| `filing.earlier_return` | `date`*, `refund_issued` | PY |

### 1.2 Salary

| Field | Meaning | Source |
|---|---|---|
| `salaries[].gross` * | Gross salary of each employer, including exempt allowances and arrears | F16 → PRE, AIS, TIS |
| `salaries[].professional_tax` | | F16 |
| `salaries[].basic_and_da` | Basic pay plus dearness allowance | F16 / payslips |
| `salaries[].employer_nps` | Employer's NPS contribution | F16 |
| `salaries[].description` | Employer name | F16 |
| `esop_tax_deferral` | `deferred_perquisite`, `tax_now_due` | F16, employer |
| `salary_arrears[]` | `financial_year`*, `amount`*, `total_income_excluding_arrears`*, `regime`* | Employer letter; PY for the other two |

**Salary exemptions** (`salary_exemptions`). All keys of a block are required when it is used. Amounts received must be inside `salaries[].gross`.

| Block | Keys | Source |
|---|---|---|
| `hra[]` | `hra_received`, `rent_paid`, `salary`, `metro` | F16; PROOF (rent receipts) |
| `lta` | `received`, `eligible_fare`, `allowed_in_block` | F16; PROOF |
| `children_education`, `children_hostel` | `received`, `children`, `months` | F16; ASK |
| `transport_disabled` | `received`, `months` | F16; PROOF |
| `official_duty` | `received`, `spent` | F16; PROOF |
| `gratuity` | `received`, `monthly_salary`, `previously_exempted`, `years`, `months`, `category` (`government`, `covered_by_act`, `other`) | Settlement letter; PY; ASK |
| `leave_encashment` | `received`, `average_monthly_salary`, `previously_exempted`, `completed_years`, `leave_days_per_year`, `leave_days_availed` | Settlement letter; PY |
| `commuted_pension` | `received`, `percent_commuted`, `gratuity_received` | Pension order |
| `voluntary_retirement` | `received`, `first_time_claim` | Settlement letter; ASK |
| `entertainment` | `received` | F16 |
| `retrenchment` | `received`, `average_monthly_pay`, `years`, `months`, `approved_scheme` | Settlement letter |

**Perquisites** (`perquisites`). Give these only if `salaries[].gross` does **not** already include them: the engine adds the computed value to salary. Source: F16 (Form 12BA), employer.

| Block | Keys |
|---|---|
| `accommodation` | `type`* (`owned`, `government`, `leased`, `hotel`), `salary`*, `population` (`above_40_lakh`, `15_to_40_lakh`, `other`), `licence_fee`, `lease_rent`, `hotel_charges`, `furniture_cost`, `furniture_hire`, `rent_paid_by_employee` |
| `motor_car` | `use`* (`official`, `private`, `mixed`, `employee_owned_mixed`), `months`*, `running_cost`, `car_cost`, `charged_to_employee`, `engine_above_1_6_litres`, `running_met_by_employer`, `chauffeur` |
| `loan` | `monthly_balances`*, `sbi_rate_percent`*, `interest_paid` |
| `gifts`, `movable_asset_cost`, `at_cost` | Amounts |

### 1.3 House property (`house_properties[]`)

| Field | Meaning | Source |
|---|---|---|
| `use`* | `self_occupied`, `let_out`, `deemed_let_out` | ASK |
| `ownership_percent` | 1 to 100 | PROOF (deed) |
| `rent_received` | | PROOF (rent agreement); AIS, 26AS show it only if the tenant deducted tax or reported it |
| `expected_rent` | Reasonable letting value | ASK |
| `unrealised_rent`, `vacancy_reduced_rent`, `arrears_received` | | ASK |
| `municipal_taxes_paid` | | PROOF |
| `interest` | Interest on the loan for the year | BANK (loan certificate); F16 if declared to employer |
| `pre_construction_interest`, `construction_completed_fy` | The year is needed with the interest | BANK; PY |
| `qualifies_for_2_lakh_limit` | Self-occupied loan conditions met | ASK |
| `description` | Address | PROOF |

### 1.4 Capital gains

AIS shows sales of securities, mutual fund units and property. **It often lacks the cost, purchase date or expenses**, so do not compute gains from AIS alone.

| Field | Meaning | Source |
|---|---|---|
| `equity_sales[]` | | |
| `kind`* | `listed_share`, `equity_fund`, `business_trust_unit` | BRK |
| `purchase_date`*, `sale_date`*, `sale_value`*, `cost`* | One entry per lot | BRK (capital gain statement); AIS to cross-check |
| `stt_paid`* | Must be true | BRK |
| `transfer_expenses` | | BRK |
| `fmv_31_jan_2018` | Required if bought before 1 February 2018 | BRK; exchange price records |
| `asset_sales[]` | | |
| `asset_type`* | `land`, `residential_house`, `commercial_building`, `unlisted_share`, `listed_security`, `unlisted_bond`, `debt_fund`, `gold`, `other`, `undertaking` | ASK |
| `purchase_date`*, `cost`* | | PROOF (purchase deed or invoice); BRK |
| `sale_date`*, `sale_value`* | | PROOF (sale deed); AIS; 26AS (tax on property sale) |
| `stamp_duty_value` | | PROOF (sale deed); AIS |
| `fmv_1_apr_2001` | | Valuer's report |
| `transfer_expenses` | | PROOF |
| `improvements[]` | `financial_year`*, `amount`* | PROOF |
| `exemptions[]` | `section`*, `amount`*, `mode`*, `date`* | PROOF (new purchase, bonds, deposit) |
| `used_for_agriculture_2_years`, `owns_more_than_one_other_house`, `industrial_undertaking_conditions_met` | Conditions for 54B, 54F, 54D/G/GA | ASK |
| `foreign_currency` | `average_rate_on_purchase`*, `average_rate_on_sale`*, `buying_rate_on_sale`* | Bank rate records |
| `description` (both lists) | | any |
| `crypto_sales[]` | `date`*, `sale_value`*, `cost`*, `description` | Exchange statement; 26AS / AIS show tax deducted |
| `share_buybacks[]` | `listed`*, `purchase_date`*, `date`*, `amount_received`*, `cost`* | BRK; AIS |
| `withdrawn_exemptions[]` | `section`*, `amount`*, `date`* | PY; ASK |

Exemption modes: 54 and 54F: `purchase`, `construction`, `cgas_deposit`; 54B: `purchase`, `cgas_deposit`; 54EC: `bonds`; 115F: `investment`; 54D, 54G, 54GA: `purchase`, `construction`, `cgas_deposit`.

### 1.5 Other income

| Field | Meaning | Source |
|---|---|---|
| `interest.savings` | Savings account interest | AIS, TIS → BANK |
| `interest.deposits` | Fixed and recurring deposit interest | AIS, TIS, 26AS → BANK |
| `other_income.other_interest` | Other interest, such as on a refund | AIS, 26AS |
| `other_income.dividends[]` | `date`*, `amount`* | AIS, TIS; BRK for dates |
| `other_income.winnings[]` | `date`*, `amount`*, `kind`* (`lottery_or_game`, `online_game`) | 26AS, AIS |
| `other_income.family_pension` | | BANK; ASK |
| `other_income.gifts_from_non_relatives` | | ASK |
| `other_income.dividend_interest_expense` | Interest paid to earn dividends | BANK |
| `other_income.nri_investment_interest` | Non-resident Indians only | BANK |
| `other_income.other` | Anything else | ASK |
| `agricultural_income` | | ASK |
| `clubbed_income[]` | `relation`* (`spouse`, `minor_child`, `sons_wife`), `person`*, `amount`*, `description` | ASK; the relative's AIS |
| `foreign_income[]` | `country`*, `income`*, `tax_paid`* | Foreign tax statements |
| `pass_through[]` | `kind`* (`dividends`, `interest`, `rent`, `other`, `stcg_111a`, `stcg_other`, `ltcg_112a`, `ltcg_112`), `amount`*, `date`* | Form 64B / 64C from the trust or fund; AIS |
| `special_rate_income[]` | `kind`*, `amount`*, `treaty_rate_percent` | 26AS, AIS; PROOF |

`special_rate_income` kinds: `royalty`, `fees_for_technical_services`, `interest_foreign_currency_loan`, `interest_infrastructure_debt_fund`, `mutual_fund_units_foreign_currency`, `bond_interest_or_gdr_dividend`, `sportsman_or_entertainer`, `employee_gdr_dividend`, `patent_royalty`, `carbon_credits`, `unexplained_income`, `fii_securities_income`, `fii_short_term_gain`, `fii_long_term_gain`, `nri_foreign_asset_long_term_gain`, `bond_or_gdr_long_term_gain`, `employee_gdr_long_term_gain`.

### 1.6 Business and profession

GST turnover and some receipts appear in AIS. Profit, expenses and the cash / digital split do not.

| Field | Meaning | Source |
|---|---|---|
| `professions[]` (44ADA) | `nature`* (`legal`, `medical`, `engineering`, `architectural`, `accountancy`, `technical_consultancy`, `interior_decoration`, `other_notified`), `gross_receipts`*, `cash_receipts`, `declared_income`, `description` | BOOKS, BANK; 26AS, AIS to cross-check receipts |
| `businesses[]` (44AD) | `turnover`*, `digital_receipts`*, `cash_receipts`*, `commission_agency_or_profession`*, `opted_out_in_last_5_years`*, `declared_income`, `description` | BOOKS, BANK, GST returns; PY and ASK for the two flags |
| `goods_carriages[]` (44AE) | `heavy`*, `months_owned`*, `gross_weight_tons`, `declared_income`, `description` | Vehicle registration papers |
| `books_business[]` | `is_profession`*, `turnover`*, `total_receipts`*, `cash_receipts`*, `total_payments`*, `cash_payments`*, `net_profit` or `profit_and_loss` {`income`, `expenses`}, `balance_sheet` {`assets`, `liabilities_and_capital`}, `depreciation_debited`, `description` | BOOKS |
| `books_business[].add_back` | `income_tax`, `penalty_fine`, `personal`, `cash_payments_over_limit`, `payments_without_tds`, `unpaid_43b`, `late_employee_contribution`, `donations`, `icds_increase`, `transfer_pricing_adjustment`, `other` | BOOKS (audit report) |
| `books_business[].less` | `income_under_other_heads`, `exempt_income`, `paid_43b_earlier_disallowed`, `icds_decrease`, `research_expenditure_35`, `research_contributions_35`, `amortisation_35D_35DD_35DDA`, `mineral_oil_42`, `other` | BOOKS (audit report) |
| `depreciation_blocks[]` | `rate_percent`*, `opening_wdv`*, `additions_180_days_or_more`, `additions_less_than_180_days`, `sale_proceeds`, `block_empty`, `manufacturer_or_power`, `new_machinery_180_days_or_more`, `new_machinery_less_than_180_days`, `additional_balance_from_last_year`, `description` | BOOKS; PY for opening values |
| `speculative_trading.net_result` | Intraday profit or loss (may be negative) | BRK |
| `partnership_income[]` | `firm`*, `firm_is_audited`*, `remuneration`, `interest`, `share_of_profit`, `expenses` | Firm's accounts / statement to partner |
| `special_presumptive[]` | `kind`* (`shipping`, `mineral_oil_services`, `aircraft`, `turnkey_power_project`, `cruise_ships`, `electronics_manufacturing_services`), `receipts`* | BOOKS |
| `incentive_claims` | `section_10aa`, `section_35ad` {`deduction`, `depreciation_otherwise`}, `chapter_via_c[]` {`section`*, `amount`*} | Certificates and audit reports |
| `amt_credit[]` | `assessment_year`*, `amount`* | PY |

### 1.7 Losses brought forward (`brought_forward_losses[]`)

| Field | Meaning | Source |
|---|---|---|
| `head`* | `house_property`, `short_term_capital`, `long_term_capital`, `business`, `speculation`, `unabsorbed_depreciation` | PY (Schedule CFL) |
| `assessment_year`*, `amount`* | One entry per head and year | PY → PRE |
| `from_self_occupied_interest` | true / false | PY |

### 1.8 Deductions

None of these can be relied on from 26AS / AIS / TIS. Take the claim from proofs. F16 shows what the employer was told.

| Field | Meaning and keys | Source |
|---|---|---|
| `investments_80c[]` | `amount`*, `description` | PROOF, F16 |
| `deductions.pension_fund_80CCC` | | PROOF |
| `deductions.nps_own_contribution` | | NPS statement |
| `deductions.education_loan_interest` | | BANK |
| `deductions.agniveer_own`, `deductions.agniveer_government` | | F16 |
| `deductions.health_self`, `deductions.health_parents` | `insurance`, `preventive_checkup`, `medical_expense`, `senior_citizen` | PROOF; ASK |
| `deductions.disabled_dependant`, `deductions.self_disability` | `disability` or `severe` | Medical certificate |
| `deductions.specified_disease` | `paid`*, `reimbursed`*, `senior_citizen`* | PROOF |
| `deductions.affordable_home_loan` | `interest`*, `stamp_duty_value`*, `loan_sanction_date`*, `owned_no_house_on_sanction`* | BANK; PROOF |
| `deductions.electric_vehicle_loan` | `interest`*, `loan_sanction_date`* | BANK |
| `deductions.first_home_loan` | `interest`*, `loan_amount`*, `property_value`*, `loan_sanction_date`*, `owned_no_house_on_sanction`* | BANK; PROOF |
| `deductions.donations[]` | `amount`*, `rate_percent`* (50, 100), `subject_to_limit`*, `cash`*, `description` | Donation receipts (Form 10BE) |
| `deductions.political_contributions[]` | `amount`*, `cash`*, `description` | Receipts |
| `deductions.research_and_rural_donations[]` | `amount`*, `cash`*, `description` | Receipts |
| `deductions.rent_without_hra` | `rent_paid`*, `months`*, `no_hra_and_no_own_house_there`* | Rent receipts; ASK |

### 1.9 Taxes already paid

| Field | Meaning | Source |
|---|---|---|
| `taxes_paid.tds` | Total tax deducted | 26AS → AIS, F16 |
| `taxes_paid.tcs` | Total tax collected | 26AS → AIS |
| `taxes_paid.advance_tax[]` | `date`*, `amount`*, `description` | 26AS → challans |
| `taxes_paid.self_assessment_tax[]` | `date`*, `amount`*, `description` | 26AS → challans |

## 2. Firms, LLPs, companies and other entities

Source is BOOKS unless stated. Taxes paid come from 26AS, losses and credits from PY.

| Field | Meaning |
|---|---|
| `person.type`* | `firm`, `llp`, `company`, `cooperative`, `aop`, `local_authority`, `estate`, `artificial_juridical_person` |
| `person.resident`* | false only for a foreign company |
| `person.regime` | Companies: `115BAA`, `115BAB`, `normal`, `foreign`, `life_insurance`; co-operatives: `115BAD`, `normal_cooperative` |
| `person.turnover_2023_24` | Needed for a `normal` company |
| `person.shares_determinate`, `person.member_above_exemption` | AOP only |
| `books_business`*, `depreciation_blocks`, `brought_forward_losses`, `house_properties`, `equity_sales`, `asset_sales`, `special_presumptive` | As in section 1 |
| `partner_payments` | `authorised_by_deed`*, `interest[]` {`amount`*, `rate_percent`*}, `working_partner_remuneration`, `non_working_partner_remuneration` (partnership deed) |
| `other_income` | `interest`, `other` only |
| `taxes_paid`, `filing` | `filing` takes `date`, `accounts_audited`, `transfer_pricing_report` |
| `mat` | `profit_as_per_accounts`*, `additions` {`income_tax`, `reserves`, `unascertained_provisions`, `subsidiary_loss_provision`, `dividends`, `exempt_income_expense`, `depreciation`, `deferred_tax`, `asset_diminution_provision`, `other`}, `reductions` {`reserve_withdrawals`, `exempt_income`, `depreciation_without_revaluation`, `lower_of_loss_or_depreciation`, `deferred_tax_credit`, `other`} |
| `mat_credit[]` | `assessment_year`*, `amount`* |
| `deposit_schemes` | `tea_coffee_rubber_deposit`, `site_restoration_deposit` |
| `member_payments` | AOP / BOI: interest and salary paid to members |
| `deduction_80P[]` | `clause`*, `amount`* |
| `company_deductions` | `eligible_80LA`, `percent_80LA`, `profit_80IAC`, `political_contribution_80GGB` |

**Trust registered u/s 12AB** (`person`: `type`* = `trust`, `resident`*, `registered_12AB`*). The `trust` block takes `property_income`, `voluntary_contributions`, `other_income`, `corpus_donations`, `anonymous_donations`, `revenue`, `capital`, `donations_to_other_trusts`, `cash_payments_over_10000`, `paid_without_tds`, `from_corpus_or_loans`, `deemed_application_form_9A`, `accumulated_form_10`. `filing` takes `date` only.

## 3. Cross-check totals (`--warnings documents.json`)

These are separate from the facts: they are what the statements show, used to flag mismatches.

| Key | Source |
|---|---|
| `salary`, `savings_interest`, `deposit_interest`, `dividends` | AIS / TIS |
| `tds`, `tcs`, `advance_tax`, `self_assessment_tax` | 26AS |

## 4. Details needed only to produce the return file

**Form selection** (`declarations`, true / false, all from ASK): `foreign_assets`, `foreign_signing_authority`, `foreign_source_income`, `portuguese_civil_code`, `company_director`, `unlisted_shares`, `tds_in_another_name`, `tds_194n` (26AS also shows 194N).

**Profile** (`--itr-json profile.json`). Blocks use the department schema's own field names inside.

| Key | Forms | Holds | Source |
|---|---|---|---|
| `creation` | all | Software details | Your system |
| `personal` | all | Name, PAN, address, contacts, status | PRE |
| `verification` | all | Declarant, place (ITR-3 also `Date`) | PRE; ASK |
| `bank_accounts` | all | Accounts and the refund account | PRE; ASK |
| `declarations` | all | The eight answers above | ASK |
| `schedules` | all | TDS, TCS and challan schedules with deductor details | PRE, 26AS |
| `properties` | all | One property details block per house | PROOF; PRE |
| `exempt_allowances` | all | Exempt allowance rows | F16 |
| `filing_status` | 2, 3, 4 | Form 10-IEA, director and similar answers | ASK; PY |
| `business` | 4 | `NatOfBus44AD`, `NatOfBus44ADA`, `NatOfBus44AE`, `GoodsDtlsUs44AE`, `TurnoverGrsRcptForGSTIN`, `TotalTurnoverGrsRcptGSTIN`, `FinanclPartclrOfBusiness` | ASK; GST returns; BOOKS |
| `employers` | 2, 3 | Name, nature, TAN, address; one per salary | F16 |
| `securities` | 2, 3 | `ISINCode`, `ShareUnitName`, `NumSharesUnits`; one per equity sale | BRK |
| `land_buyers` | 2, 3 | Buyer details per property sold | Sale deed |
| `deduction_claims` | 2, 3 | Exemption claim details | PROOF |
| `loss_filing_dates` | 2, 3 | Filing date of each loss year | PY |
| `business_schedules` | 3 | Balance sheet, profit and loss and related schedules | BOOKS |
| `firms` | 3 | `FirmName`, `FirmPAN`, `IsLiableToAudit`, `Sec92EFirmFlag` and share | Firm |

The form-wise limits on what can be turned into a return file are in README.md, under "Filing tools".

## 5. Suggested order of collection

1. PRE: identity, bank accounts, employers, a first draft of income.
2. 26AS: tax credits. AIS and TIS: income to confirm, and items the client forgot.
3. F16: salary break-up and exemptions.
4. BRK: capital gains lot by lot.
5. PY: losses, credits, earlier exemptions.
6. Client questionnaire: residence, regime, deductions, house property, and every yes/no condition above.
