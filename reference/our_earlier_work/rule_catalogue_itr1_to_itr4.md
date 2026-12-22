# Tax engine: complete rule catalogue

7 December 2026

To match a full package like WinMan for individuals and HUFs in FY 2025-26 (AY 2026-27), the engine needs 354 tax law rules, must pass about 2,600 Department checks, and must fill up to 2,798 return fields. Today 40 rules are built and 10 are partly built. Part D (rest of the product) adds 272 rules and Part E 130 scenarios; see the end of this file.

## Overview

The work has three layers. The list was checked against the Income Tax Department's own ITR-1 to ITR-4 JSON schemas and validation rules for AY 2026-27, downloaded from the e-filing portal and saved in the project under `docs/official`.

| Layer | What it is | Size | Built today |
| --- | --- | --- | --- |
| 1. Tax law rules | How each figure is computed: income, exemptions, set-off, deductions, tax, interest (Part A) | 354 rules in 27 areas | 40 built, 10 partly |
| 2. Department checks | Checks the portal runs on every return: Category A blocks upload, B brings a defect notice, D questions a claim (Part B) | ITR-1: 349, ITR-2: 789, ITR-3: 1,086, ITR-4: 406 | None run yet |
| 3. Return fields | Every field of the return JSON the engine fills or accepts (Part C) | ITR-1: 448, ITR-2: 1,596, ITR-3: 2,798, ITR-4: 499 | No JSON output yet |

Layer 1 is the engine. Layer 2 repeats many layer 1 rules as cross-checks and adds data checks such as PAN, dates and mandatory details. Layer 3 is the output. ITR-3 contains almost all of ITR-1, 2 and 4, so building to ITR-3 covers the other three.

Not in scope: firms, LLPs, companies and trusts (ITR-5, 6, 7), TDS returns and audit reports. Section numbers are from the 1961 Act; the 2025 Act renumbering is already handled for FY 2026-27. The same catalogue is also saved as a PDF in the project at `docs/rule_catalogue.pdf`.

## Summary by area

Business from books (33 rules), salary (23) and capital gains (47 across three areas) are the largest gaps; interest and fees (13) have nothing built.

| Code | Area | Rules | Built | Partly | To build |
| --- | --- | --- | --- | --- | --- |
| GEN | Taxpayer, residence and regime | 16 | 2 | 1 | 13 |
| SAL | Salary | 23 | 3 | 0 | 20 |
| EXS | Exempt salary allowances | 16 | 1 | 0 | 15 |
| HP | House property | 21 | 6 | 0 | 15 |
| PRE | Business: presumptive income | 12 | 0 | 1 | 11 |
| BKS | Business: regular books | 33 | 0 | 0 | 33 |
| DEP | Depreciation | 9 | 0 | 0 | 9 |
| SPC | Speculation, F&O and specified business | 7 | 0 | 0 | 7 |
| CG | Capital gains: computation | 30 | 4 | 0 | 26 |
| CGX | Capital gains: exemptions | 10 | 0 | 0 | 10 |
| CGS | Capital gains: set-off and quarterly split | 7 | 0 | 0 | 7 |
| VDA | Virtual digital assets | 5 | 0 | 0 | 5 |
| OS | Other sources | 17 | 1 | 0 | 16 |
| CLB | Clubbing and other persons' income | 6 | 0 | 0 | 6 |
| EI | Exempt income | 9 | 0 | 0 | 9 |
| CYL | Current-year set-off | 10 | 2 | 1 | 7 |
| BFL | Brought-forward losses | 12 | 0 | 0 | 12 |
| DED | Deductions (Chapter VI-A) | 28 | 7 | 3 | 18 |
| TI | Total income | 7 | 2 | 1 | 4 |
| TAX | Tax on total income | 17 | 9 | 2 | 6 |
| REL | Reliefs and foreign income | 6 | 0 | 0 | 6 |
| PAY | Taxes paid | 9 | 1 | 0 | 8 |
| INT | Interest and fees | 14 | 0 | 0 | 14 |
| FIN | Final position | 4 | 1 | 0 | 3 |
| DIS | Disclosures | 6 | 0 | 0 | 6 |
| RET | Return type and form | 8 | 0 | 0 | 8 |
| OUT | Output, checks and data | 12 | 1 | 1 | 10 |
|  | **Total** | **354** | **40** | **10** | **304** |

Built = in the engine and tested. Partly = the engine takes the final amount but does not compute it. To build = not in the engine yet. Amounts and limits are for FY 2025-26 and must be confirmed against the Act before each rule is built.

## Part A: taxpayer, salary and house property

### GEN: Taxpayer, residence and regime

Who the taxpayer is decides every rate and limit that follows.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| GEN-01 | Taxpayer type: individual or HUF (firm, company, trust out of scope for ITR-1 to 4) | s.2(31) | Part A General | Partly | - |
| GEN-02 | Residential status from days in India: 182 days, or 60 days plus 365 days in the 4 earlier years | s.6(1) | Part A General | To build | Act text |
| GEN-03 | 60-day test becomes 120 days for a citizen / PIO visiting India with Indian income over Rs 15 lakh; 182 days for crew and those leaving for employment | s.6(1) Expl. 1 | Part A General | To build | Act text |
| GEN-04 | Deemed resident: Indian citizen with Indian income over Rs 15 lakh not taxable in any other country | s.6(1A) | Part A General | To build | Act text |
| GEN-05 | RNOR test: non-resident in 9 of 10 earlier years, or 729 days or less in 7 earlier years, or deemed resident / 120-day case | s.6(6) | Part A General | To build | Act text |
| GEN-06 | HUF residence and RNOR status by control and management and karta's history | s.6(2), 6(6)(b) | Part A General | To build | Act text |
| GEN-07 | Scope of income by status: resident all income; RNOR Indian income plus foreign income from a business controlled in India; non-resident Indian income only | s.5, s.9 | Part B-TI | To build | Act text |
| GEN-08 | Age band on the last day of the year: below 60, 60-79, 80 and above | Finance Act, Part I | Part A General | Built | - |
| GEN-09 | Age worked out from date of birth (a person is treated as attaining an age on the day before the birthday) | Finance Act; case law | Part A General | To build | - |
| GEN-10 | Regime choice: new regime default; old regime by choice | s.115BAC(1A) | Part A General / Filing status | Built | - |
| GEN-11 | Business-income taxpayers: opting out of the new regime by Form 10-IEA before the due date, and the once-only right to come back | s.115BAC(6) | Part A General | To build | - |
| GEN-12 | Salaried / no business: regime chosen in each return; old regime only if the return is filed by the s.139(1) due date | s.115BAC(6) proviso | Part A General | To build | - |
| GEN-13 | Portuguese Civil Code spouses: split income from other than salary between spouses (Schedule 5A) | s.5A | Schedule 5A | To build | - |
| GEN-14 | Representative assessee details (legal heir, guardian) | s.160 | Part A General / Verification | To build | - |
| GEN-15 | Seventh proviso to s.139(1): return compulsory despite income below exemption (deposits over Rs 1 crore, foreign travel over Rs 2 lakh, electricity over Rs 1 lakh, other notified tests) | s.139(1) | Part A General | To build | - |
| GEN-16 | Director in a company / held unlisted equity shares: disclosure tables and ITR-1/ITR-4 ineligibility | Rule 12 | Part A General | To build | - |

### SAL: Salary

Schedule S. Today the CA enters gross salary and the final exempt figure.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| SAL-01 | Gross salary entered as a single total | s.15, s.17(1) | Schedule S | Built | - |
| SAL-02 | Salary broken up per employer: basic, DA, allowances, bonus, commission, perquisites, profits in lieu | s.17(1)-(3) | Schedule S | To build | - |
| SAL-03 | Several employers in the year: add each Form 16; standard deduction once only | s.15-17 | Schedule S | To build | - |
| SAL-04 | Employer category (Central / State Government, PSU, pensioner, other) drives exemption limits | s.10, s.16 | Schedule S | To build | - |
| SAL-05 | Standard deduction: Rs 75,000 new regime, Rs 50,000 old regime, capped at salary | s.16(ia) | Schedule S | Built | Act text |
| SAL-06 | Professional tax deduction, old regime only | s.16(iii) | Schedule S | Built | Act text |
| SAL-07 | Entertainment allowance deduction, Government employees, old regime | s.16(ii) | Schedule S | To build | - |
| SAL-08 | Perquisite: rent-free / concessional accommodation by city population and ownership | s.17(2)(i)-(ii), Rule 3(1) | Schedule S | To build | - |
| SAL-09 | Perquisite: motor car by engine size and use (official / mixed / personal) | Rule 3(2) | Schedule S | To build | - |
| SAL-10 | Perquisite: interest-free or concessional loans above Rs 20,000 at SBI rate | Rule 3(7)(i) | Schedule S | To build | - |
| SAL-11 | Perquisite: gifts and vouchers above Rs 5,000, club, credit card, free meals above the limit | Rule 3(7) | Schedule S | To build | - |
| SAL-12 | Perquisite: ESOP / sweat equity, FMV on exercise minus amount paid | s.17(2)(vi), Rule 3(8)-(9) | Schedule S | To build | - |
| SAL-13 | ESOP tax deferral for eligible start-up employees: tax deferred to the earliest of 5 years, leaving, or sale | s.140A, s.191(2), s.192(1C) | Schedule ESOP, Part B-TTI | To build | - |
| SAL-14 | Employer PF + NPS + superannuation contributions above Rs 7.5 lakh, and the annual accretion on them | s.17(2)(vii), (viia), Rule 3B | Schedule S | To build | - |
| SAL-15 | Employer PF above 12% of salary and interest above 9.5% taxable | Fourth Schedule, Part A | Schedule S | To build | - |
| SAL-16 | Profits in lieu of salary: termination compensation, keyman policy, payments before joining / after leaving | s.17(3) | Schedule S | To build | - |
| SAL-17 | Taxable portion of PF interest on employee contribution above Rs 2.5 lakh (Rs 5 lakh if no employer contribution) | s.10(11), 10(12), Rule 9D | Schedule OS | To build | - |
| SAL-18 | Withdrawal from PF before 5 years of service taxed as salary / other sources | Fourth Schedule, Rule 8-9 | Schedule S / OS | To build | - |
| SAL-19 | Leave salary, pension and gratuity received by legal heirs and family members | s.56, s.57(iia) | Schedule OS | To build | - |
| SAL-20 | Foreign salary converted at SBI TT buying rate of the last day of the month before the month salary is due | Rule 115 | Schedule S | To build | - |
| SAL-21 | Arrears and advance salary taxed when due or received, whichever earlier | s.15 | Schedule S | To build | - |
| SAL-22 | Relief for arrears: recompute tax in the earlier years and give relief (Form 10E) | s.89, Rule 21A | Part B-TTI | To build | - |
| SAL-23 | Relief for income from a foreign retirement benefit account | s.89A, Rule 21AAA | Schedule OS | To build | - |

### EXS: Exempt salary allowances

Schedule S, exempt allowances. Most apply only in the old regime.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| EXS-01 | Exempt allowances entered as one total | s.10 | Schedule S | Built | - |
| EXS-02 | House rent allowance: least of HRA received, rent minus 10% of salary, 50% / 40% of salary (metro / other) | s.10(13A), Rule 2A | Schedule S (EA 10(13A)) | To build | - |
| EXS-03 | HRA for part of the year / change of city month by month | Rule 2A | Schedule S | To build | - |
| EXS-04 | Leave travel: actual fare by shortest route, two journeys in a block of four calendar years, carry-over rule | s.10(5), Rule 2B | Schedule S | To build | - |
| EXS-05 | Gratuity: Government fully exempt; covered by Gratuity Act 15/26 x salary x years; others half-month per year; overall Rs 20 lakh | s.10(10) | Schedule S | To build | Act text |
| EXS-06 | Leave encashment on retirement: Government fully exempt; others least of four limits, overall Rs 25 lakh | s.10(10AA) | Schedule S | To build | Act text |
| EXS-07 | Commuted pension: Government fully; others one-third (with gratuity) or one-half | s.10(10A) | Schedule S | To build | Act text |
| EXS-08 | Retrenchment compensation exempt up to the lower of the formula and Rs 5 lakh | s.10(10B) | Schedule S | To build | Act text |
| EXS-09 | VRS compensation exempt up to Rs 5 lakh, once in life, no s.89 relief on the same | s.10(10C) | Schedule S | To build | Act text |
| EXS-10 | Children education Rs 100 / month per child, hostel Rs 300 / month per child, two children | s.10(14), Rule 2BB | Schedule S | To build | - |
| EXS-11 | Transport allowance Rs 3,200 / month for blind or orthopaedically disabled employees (both regimes) | s.10(14), Rule 2BB | Schedule S | To build | Official file |
| EXS-12 | Tour, travel on transfer, daily allowance, conveyance in duty: exempt to the extent spent (both regimes) | s.10(14)(i) | Schedule S | To build | - |
| EXS-13 | Other Rule 2BB allowances: uniform, helper, research, underground, tribal area, high altitude, border area | Rule 2BB | Schedule S | To build | - |
| EXS-14 | Allowances to MPs / MLAs, judges, UN staff, foreign diplomats | s.10(17), 10(6) | Schedule EI | To build | - |
| EXS-15 | Pension of gallantry award winners, armed forces disability pension | s.10(18), circulars | Schedule EI | To build | - |
| EXS-16 | New regime: block every exemption not allowed under s.115BAC(2) | s.115BAC(2) | Schedule S | To build | - |

### HP: House property

Schedule HP. Today: one let-out and one self-occupied house entered as amounts.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| HP-01 | Let-out house: annual value = rent minus municipal taxes paid | s.23(1)(b) | Schedule HP | Built | - |
| HP-02 | 30% standard deduction on net annual value | s.24(a) | Schedule HP | Built | Act text |
| HP-03 | Interest on borrowed capital: no cap on let-out | s.24(b) | Schedule HP | Built | Act text |
| HP-04 | Self-occupied: annual value nil; interest up to Rs 2 lakh (old regime), nil in new regime | s.23(2), s.24(b) | Schedule HP | Built | Act text |
| HP-05 | Any number of houses, each with its own annual value, co-owners and tenants | s.22-27 | Schedule HP | To build | - |
| HP-06 | Annual value = higher of expected rent (higher of municipal and fair rent, capped at standard rent) and actual rent | s.23(1)(a)-(b) | Schedule HP | To build | - |
| HP-07 | Vacancy allowance: rent lower because the house was vacant | s.23(1)(c) | Schedule HP | To build | - |
| HP-08 | Unrealised rent excluded when Rule 4 conditions are met | s.23 Expl., Rule 4 | Schedule HP | To build | - |
| HP-09 | Up to two houses self-occupied; others deemed let out at expected rent | s.23(2), 23(4) | Schedule HP | To build | Act text |
| HP-10 | House held as stock-in-trade and not let out: nil annual value for two years after completion | s.23(5) | Schedule HP | To build | Act text |
| HP-11 | Self-occupied interest cap Rs 30,000 when loan is for repair / renewal or construction not finished in 5 years | s.24(b) proviso | Schedule HP | To build | Act text |
| HP-12 | Pre-construction interest: total before completion year claimed in 5 equal parts, within the Rs 2 lakh cap for self-occupied | s.24(b) Expl. | Schedule HP | To build | Act text |
| HP-13 | Combined Rs 2 lakh cap for both self-occupied houses together | s.24(b) | Schedule HP | To build | Act text |
| HP-14 | Co-owned property: each co-owner's share of income and own interest cap | s.26 | Schedule HP | To build | Act text |
| HP-15 | Arrears of rent and unrealised rent recovered: taxed in year received, less 30% | s.25A | Schedule HP | To build | Act text |
| HP-16 | Deemed owner: transfer to spouse without consideration, member of a co-op society, power-of-attorney holder | s.27 | Schedule HP | To build | Act text |
| HP-17 | Interest not allowed if TDS on it is not deducted for a non-resident lender | s.25 | Schedule HP | To build | Act text |
| HP-18 | Rental income of a business property or let as part of business: move to business head | s.22 | Schedule BP | To build | - |
| HP-19 | First-time home loan interest: 80EE (Rs 50,000) and 80EEA (Rs 1.5 lakh) for eligible older loans, not with 24(b) for the same amount | s.80EE, 80EEA | Schedule 80EE/80EEA | To build | - |
| HP-20 | House-property loss set off against other heads only up to Rs 2 lakh; rest carried forward | s.71(3A) | Schedule CYLA / CFL | Built | Act text |
| HP-21 | New regime: house-property loss not set off against other heads and not carried forward | s.115BAC(2) | Schedule CYLA | Built | Act text |

## Part A: business income

### PRE: Business: presumptive income

Schedule BP and the presumptive part of Part A P&L. Used by most small business clients and professionals.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| PRE-01 | Business income entered as one net figure | s.28 | Schedule BP | Partly | - |
| PRE-02 | 44AD: 6% of receipts by bank / digital mode, 8% of other turnover; higher actual income allowed | s.44AD(1) | Part A P&L 61, Schedule BP | To build | Act text |
| PRE-03 | 44AD eligibility: resident individual / HUF / firm (not LLP); turnover up to Rs 2 crore, or Rs 3 crore when cash receipts are 5% or less | s.44AD(1), (6) | Part A P&L 61 | To build | Act text |
| PRE-04 | 44AD exclusions: agency, commission, brokerage, s.44AA(1) professions | s.44AD(6) | Part A P&L 61 | To build | - |
| PRE-05 | 44AD five-year lock-in: opting out bars the scheme for the next 5 years and brings audit if income is above the exemption limit | s.44AD(4)-(5) | Part A P&L | To build | Secondary |
| PRE-06 | 44ADA: 50% of gross receipts of a specified profession; limit Rs 50 lakh, or Rs 75 lakh when cash receipts are 5% or less | s.44ADA | Part A P&L 62, Schedule BP | To build | Act text |
| PRE-07 | 44AE: goods carriages, up to 10 vehicles; heavy vehicles Rs 1,000 per ton per month, others Rs 7,500 per month; part months count as full | s.44AE | Part A P&L 63, Schedule BP | To build | Act text |
| PRE-08 | Presumptive income deemed to include all deductions under ss.30-38; WDV treated as if depreciation allowed | s.44AD(2)-(3), 44AE(3)-(4) | Schedule BP | To build | - |
| PRE-09 | A firm under 44AD gets no further deduction for partners' salary or interest (proviso removed from AY 2017-18) | s.44AD(2) | Schedule BP | To build | - |
| PRE-10 | Minimum financial details for presumptive filers: debtors, creditors, stock, cash | ITR-4 / ITR-3 | Part A P&L / Schedule BP | To build | - |
| PRE-11 | Business code (nature of business) for each presumptive business | ITR | Part A P&L | To build | - |
| PRE-12 | Validation: presumptive income cannot exceed gross receipts / turnover | ITR rule | Part A P&L | To build | - |

### BKS: Business: regular books

Part A BS, Part A P&L, Part A OI and Schedule BP for clients who keep books.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| BKS-01 | Balance sheet: capital, loans, fixed assets, investments, current assets and liabilities, totals tally | ITR | Part A BS | To build | - |
| BKS-02 | Manufacturing account, trading account and profit and loss account | ITR | Part A Mfg / Trading / P&L | To build | - |
| BKS-03 | Start from net profit before tax per books | s.28-29 | Schedule BP 1 | To build | - |
| BKS-04 | Remove income credited to P&L but taxable under other heads (rent, capital gains, interest, dividends, exempt income) | s.14 | Schedule BP 2-7 | To build | - |
| BKS-05 | Add back expenses relating to exempt income | s.14A, Rule 8D | Schedule BP / OI | To build | - |
| BKS-06 | Add depreciation per books; allow depreciation per Income-tax Act | s.32 | Schedule BP | To build | - |
| BKS-07 | Deductions allowed: rent, repairs, insurance, scientific research, bad debts, employer contributions, interest | s.30-36 | Schedule BP / OI | To build | - |
| BKS-08 | Section 37 general expenses; disallow capital, personal, CSR, illegal-purpose payments and penalties | s.37(1) | Part A OI 7 | To build | - |
| BKS-09 | Disallowance for TDS failure: 100% on payments to non-residents, 30% on residents | s.40(a)(i), 40(a)(ia) | Part A OI 8A | To build | - |
| BKS-10 | Equalisation levy failure | s.40(a)(ib) | Part A OI 8A | To build | - |
| BKS-11 | Partner remuneration and interest limits (12% interest; remuneration formula) | s.40(b) | Part A OI 8A | To build | - |
| BKS-12 | Payments to relatives / related persons above fair value | s.40A(2) | Part A OI 9 | To build | - |
| BKS-13 | Cash payments above Rs 10,000 a day to a person (Rs 35,000 for transporters) disallowed | s.40A(3), 40A(3A) | Part A OI 9 | To build | - |
| BKS-14 | Provision for gratuity and contributions to non-approved funds disallowed | s.40A(7), 40A(9) | Part A OI 9 | To build | - |
| BKS-15 | Payment-basis items: taxes, PF, bonus, leave encashment, bank interest allowed only when paid by the return due date | s.43B | Part A OI 10-11 | To build | - |
| BKS-16 | Dues to micro and small enterprises paid late (beyond 15 / 45 days) disallowed until paid | s.43B(h) | Part A OI 11h | To build | - |
| BKS-17 | Employee PF / ESI contributions deposited late disallowed for good | s.36(1)(va) | Part A OI 6 | To build | - |
| BKS-18 | Deemed income: remission of liabilities, recovered bad debts | s.41 | Part A OI 14 | To build | - |
| BKS-19 | ICDS adjustments to book profit | s.145(2) | Schedule ICDS | To build | - |
| BKS-20 | Stock valuation including taxes | s.145A | Part A OI | To build | - |
| BKS-21 | Presumptive taxation for non-residents (shipping, oil, airlines) | s.44B, 44BB, 44BBA | Schedule BP | To build | - |
| BKS-22 | Business of owning and maintaining race horses: separate income and loss | s.74A | Schedule BP / OS | To build | - |
| BKS-23 | Tax audit flag: turnover above Rs 1 crore (Rs 10 crore when cash is 5% or less); professions above Rs 50 lakh; presumptive opt-out | s.44AB | Part A General 2 | To build | - |
| BKS-24 | Audit details: auditor, date, Form 3CD figures matched to Part A OI | s.44AB, Rule 6G | Part A General 2 | To build | - |
| BKS-25 | Books of account requirement and the s.44AA limits | s.44AA | Part A General 2 | To build | - |
| BKS-26 | Partner's share of profit from a firm exempt; salary, interest, bonus from the firm taxable | s.10(2A), 28(v) | Schedule BP / EI | To build | - |
| BKS-27 | Business deductions u/s 35 (scientific research) and ESR schedule | s.35 | Schedule ESR | To build | - |
| BKS-28 | Profit-linked deduction for units in SEZ | s.10AA | Schedule 10AA | To build | - |
| BKS-29 | Business income of an HUF karta / proprietor with multiple businesses | s.28 | Schedule BP | To build | - |
| BKS-30 | GST turnover reported matches the turnover in P&L | ITR | Schedule GST | To build | - |
| BKS-31 | Quantitative details of goods (trading / manufacturing) | ITR | Part A QD | To build | - |
| BKS-32 | Partner in firms: firm name, PAN, profit share, capital balance | s.10(2A) | Schedule IF | To build | - |
| BKS-33 | Donations to research associations and universities claimed against business income | s.35(1)(ii)-(iii), 35(2AA) | Schedule RA | To build | - |

### DEP: Depreciation

Schedules DPM, DOA, DEP and DCG.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| DEP-01 | Block of assets: opening WDV plus additions minus sale money, by rate | s.32, s.43(6) | Schedule DPM / DOA | To build | - |
| DEP-02 | Half depreciation for assets put to use for under 180 days | s.32(1) 2nd proviso | Schedule DPM | To build | - |
| DEP-03 | Additional depreciation 20% on new plant for manufacturers (35% in notified backward areas) | s.32(1)(iia) | Schedule DPM | To build | - |
| DEP-04 | Block ceasing to exist or WDV negative: short-term capital gain | s.50 | Schedule DCG / CG | To build | - |
| DEP-05 | Terminal depreciation for power companies on straight-line method | s.32(1)(i) | Schedule DPM | To build | - |
| DEP-06 | Intangible assets depreciation (goodwill not depreciable) | s.32(1)(ii) | Schedule DPM | To build | - |
| DEP-07 | Unabsorbed depreciation carried forward without limit | s.32(2) | Schedule CFL / UD | To build | - |
| DEP-08 | New-regime business taxpayers: no additional depreciation; WDV adjusted | s.115BAC(2), Rule 5 | Schedule DPM 3b | To build | - |
| DEP-09 | Assets bought in cash above Rs 10,000 excluded from actual cost | s.43(1) proviso | Schedule DPM | To build | - |

### SPC: Speculation, F&O and specified business

Schedule BP parts B, C and D.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| SPC-01 | Intraday share trading is speculative business, computed separately | s.43(5) | Schedule BP B | To build | - |
| SPC-02 | Speculative loss set off only against speculative income; carried forward 4 years | s.73 | Schedule CYLA / CFL | To build | - |
| SPC-03 | F&O, commodity and currency derivatives on recognised exchanges: non-speculative business | s.43(5) proviso | Schedule BP A | To build | - |
| SPC-04 | Turnover for derivatives (sum of absolute profit and loss) for audit and 44AD checks | ICAI guidance | Part A General 2 | To build | - |
| SPC-05 | Specified business (cold chain, warehousing, hospitals and others): investment-linked deduction | s.35AD | Schedule BP C | To build | - |
| SPC-06 | Specified business loss set off only against specified business; carried forward indefinitely | s.73A | Schedule CYLA / CFL | To build | - |
| SPC-07 | Income from patent (10%) and carbon credits (10%) | s.115BBF, 115BBG | Schedule BP / SI | To build | - |

## Part A: capital gains and other income

### CG: Capital gains: computation

Schedules CG, 112A, 115AD and DCG. Today the CA enters only the net gains under three heads.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CG-01 | Net STCG on listed equity (111A) at 20% | s.111A | Schedule CG / SI | Built | Act text |
| CG-02 | Net LTCG on listed equity (112A) at 12.5% above Rs 1.25 lakh | s.112A | Schedule CG / SI | Built | Act text |
| CG-03 | Other LTCG (112) at 12.5% without indexation | s.112 | Schedule CG / SI | Built | Act text |
| CG-04 | Basic-exemption shortfall used against special-rate gains for residents | s.111A, 112, 112A provisos | Part B-TTI | Built | Act text |
| CG-05 | Asset-by-asset computation: full value of consideration, cost of acquisition, cost of improvement, transfer expenses | s.45, s.48 | Schedule CG | To build | Act text |
| CG-06 | Holding period: listed securities and units 12 months, everything else 24 months | s.2(42A) | Schedule CG | To build | Act text |
| CG-07 | Holding period of inherited / gifted assets includes the previous owner's holding | s.2(42A) Expl. 1 | Schedule CG | To build | Act text |
| CG-08 | Cost of inherited / gifted assets = previous owner's cost | s.49(1) | Schedule CG | To build | Act text |
| CG-09 | Cost for assets held before 1 April 2001: higher of actual cost and FMV on 1 April 2001 | s.55(2)(b) | Schedule CG | To build | - |
| CG-10 | Indexation for land / building bought before 23 July 2024 (resident individual / HUF): tax is lower of 12.5% without and 20% with indexation | s.112(1) proviso | Schedule CG | To build | Act text |
| CG-11 | Cost Inflation Index table by year | s.48 Expl. | Schedule CG | To build | - |
| CG-12 | Stamp-duty value as sale price where consideration is lower by more than 10% | s.50C | Schedule CG A1/B1 | To build | - |
| CG-13 | Buyer side: property bought below stamp value taxed as other income | s.56(2)(x) | Schedule OS | To build | - |
| CG-14 | Unquoted shares sold below fair market value | s.50CA | Schedule CG | To build | - |
| CG-15 | Grandfathering of listed equity bought before 1 Feb 2018: cost = higher of cost and lower of FMV on 31 Jan 2018 and sale price | s.55(2)(ac) | Schedule 112A | To build | - |
| CG-16 | Schedule 112A per-scrip details: ISIN, units, sale price, cost, FMV, expenses | ITR | Schedule 112A | To build | - |
| CG-17 | Specified mutual funds / market-linked debentures bought after 1 April 2023: always short-term at slab rates | s.50AA | Schedule CG A | To build | - |
| CG-18 | Unlisted shares, foreign shares, property, gold, debt held long: LTCG at 12.5% | s.112 | Schedule CG B | To build | - |
| CG-19 | Bonus shares at nil cost; rights shares at price paid; renouncement at nil cost | s.55(2)(aa) | Schedule CG | To build | - |
| CG-20 | Share buyback from 1 Oct 2024: money taxed as dividend; cost of shares allowed as a capital loss | s.2(22)(f), s.46A | Schedule OS / CG | To build | - |
| CG-21 | Slump sale gains on net worth | s.50B | Schedule CG | To build | - |
| CG-22 | Depreciable assets always short-term | s.50 | Schedule CG / DCG | To build | - |
| CG-23 | Sovereign gold bond redemption by individuals exempt | s.47(viic) | Schedule CG / EI | To build | - |
| CG-24 | Conversion of capital asset into stock-in-trade: gain in the year of sale | s.45(2) | Schedule CG | To build | - |
| CG-25 | Compulsory acquisition and enhanced compensation taxed on receipt | s.45(5) | Schedule CG | To build | - |
| CG-26 | Capital gain on joint development agreement taxed when completion certificate is issued | s.45(5A) | Schedule CG | To build | - |
| CG-27 | Insurance (ULIP and non-ULIP) maturity above premium limits taxable as capital gain / other income | s.45(1B), 10(10D) | Schedule CG / OS | To build | - |
| CG-28 | Non-residents: currency conversion rule for shares of Indian company, different rates under s.112 / 115E | s.48 1st proviso, 115E | Schedule CG | To build | Act text |
| CG-29 | Dates: transfer date and quarterly breakup for 234C | s.234C | Schedule CG Table F | To build | - |
| CG-30 | Transfers between holding and subsidiary, gifts, wills not treated as transfer | s.47 | Schedule CG | To build | - |

### CGX: Capital gains: exemptions

Schedule CG, deductions u/s 54 to 54GB.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CGX-01 | 54: LTCG on a house reinvested in one house (two houses once in life if gain up to Rs 2 crore); cap Rs 10 crore | s.54 | Schedule CG D | To build | Act text |
| CGX-02 | 54B: agricultural land reinvested in agricultural land | s.54B | Schedule CG D | To build | Act text |
| CGX-03 | 54D: compulsory acquisition of industrial land / building | s.54D | Schedule CG D | To build | Act text |
| CGX-04 | 54EC: LTCG on land / building in specified bonds within 6 months, up to Rs 50 lakh | s.54EC | Schedule CG D | To build | Act text |
| CGX-05 | 54F: LTCG on other assets reinvested in one house; proportionate exemption; owner of more than one house not eligible; cap Rs 10 crore | s.54F | Schedule CG D | To build | Act text |
| CGX-06 | 54G / 54GA: industrial undertaking shifting to rural area / SEZ | s.54G, 54GA | Schedule CG D | To build | - |
| CGX-07 | 54GB: residential property sale invested in eligible start-up shares | s.54GB | Schedule CG D | To build | - |
| CGX-08 | Capital Gains Accounts Scheme deposit before the return due date; unused amount taxed after 2 / 3 years | s.54(2), 54F(4) | Schedule CG D | To build | Act text |
| CGX-09 | Withdrawal of exemption on sale of the new asset within 3 years | s.54(1), 54F(3) | Schedule CG | To build | Act text |
| CGX-10 | Exemptions claimed in earlier years that are now taxable | s.54 etc. | Schedule CG A/B | To build | - |

### CGS: Capital gains: set-off and quarterly split

Schedule CG Table E and Table F.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CGS-01 | Short-term loss set off against any capital gain (short or long) | s.70(2) | Schedule CG Table E | To build | Act text |
| CGS-02 | Long-term loss set off only against long-term gains | s.70(3) | Schedule CG Table E | To build | Act text |
| CGS-03 | Set-off within capital gains in the order that saves most tax (30%, slab, 20%, 12.5% buckets) | s.70 | Schedule CG Table E | To build | - |
| CGS-04 | Remaining capital losses carried forward 8 years | s.74 | Schedule CFL | To build | Act text |
| CGS-05 | Net gain by rate bucket: STCG 20% / 30% / slab / DTAA; LTCG 12.5% / 20% (indexation choice) / DTAA | s.111A, 112, 112A | Schedule CG Table E | To build | - |
| CGS-06 | Quarter-wise split of gains (up to 15 Jun, 15 Sep, 15 Dec, 15 Mar, 31 Mar) for 234C | s.234C | Schedule CG Table F | To build | - |
| CGS-07 | 112A exemption of Rs 1.25 lakh applied once across all 112A gains | s.112A(2) | Schedule SI | To build | - |

### VDA: Virtual digital assets

Schedule VDA.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| VDA-01 | Transfer of crypto / NFTs: gain = consideration minus cost of acquisition only | s.115BBH(2)(a) | Schedule VDA | To build | - |
| VDA-02 | Tax at 30% flat, no basic exemption, no deductions | s.115BBH(1) | Schedule SI | To build | Secondary |
| VDA-03 | Loss from VDA not set off against anything and not carried forward | s.115BBH(2)(b) | Schedule VDA / CYLA | To build | - |
| VDA-04 | Gift of VDA taxed in the hands of the receiver | s.56(2)(x) | Schedule OS | To build | - |
| VDA-05 | VDA held as business income: same 30% rule | s.115BBH | Schedule BP | To build | - |

### OS: Other sources

Schedule OS.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| OS-01 | Savings and deposit interest, dividends, other income as totals | s.56 | Schedule OS | Built | - |
| OS-02 | Interest split: savings, deposits, refund interest, family pension, other (each separately reported) | s.56 | Schedule OS 1 | To build | - |
| OS-03 | Dividend: from domestic company, deemed dividend s.2(22)(e), buyback dividend s.2(22)(f) | s.2(22), 56(2)(i) | Schedule OS 1a | To build | - |
| OS-04 | Interest expense against dividend / units up to 20% of the income | s.57 proviso | Schedule OS 3 | To build | - |
| OS-05 | Family pension deduction: one-third or Rs 15,000 (old) / Rs 25,000 (new), lower | s.57(iia) | Schedule OS 3 | To build | Official file |
| OS-06 | Lottery, crossword, races, card games: 30% flat | s.115BB | Schedule OS 2a / SI | To build | Unclear |
| OS-07 | Online gaming net winnings: 30% flat | s.115BBJ | Schedule OS 2a(ii) / SI | To build | Unclear |
| OS-08 | Unexplained cash credits, investments, money, expenditure: 60% from tax year 2026-27 falls to 30%; 25% surcharge; no deduction or set-off | s.68-69D, 115BBE; Income-tax Act 2025 s.195 | Schedule SI | To build | Corrected |
| OS-09 | Gifts above Rs 50,000 a year from non-relatives (money, property, shares); exemptions for relatives, marriage, will | s.56(2)(x) | Schedule OS 1d | To build | - |
| OS-10 | Interest on enhanced compensation: taxed on receipt, 50% deduction | s.56(2)(viii), 57(iv) | Schedule OS | To build | - |
| OS-11 | Keyman insurance receipts, and life insurance receipts with high premiums | s.56(2)(iv), 56(2)(xiii) | Schedule OS | To build | - |
| OS-12 | Income from letting machinery / plant with building | s.56(2)(iii) | Schedule OS | To build | - |
| OS-13 | Accumulated PF balance taxable on premature withdrawal | Fourth Schedule | Schedule OS 2c / SI | To build | - |
| OS-14 | Race horses income and loss (separate) | s.74A | Schedule OS 8 | To build | - |
| OS-15 | Quarter-wise split of dividends, lottery and gaming income for 234C | s.234C | Schedule OS 10 | To build | - |
| OS-16 | Dividend and interest of non-residents at special rates (s.115A) or DTAA rate | s.115A, s.90 | Schedule OS / SI | To build | - |
| OS-17 | Deductions u/s 57: commission for collecting dividend / interest, depreciation on let machinery | s.57(i)-(iii) | Schedule OS 3 | To build | - |

### CLB: Clubbing and other persons' income

Schedule SPI.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CLB-01 | Income of spouse from assets transferred without adequate consideration added to the transferor | s.64(1)(iv) | Schedule SPI | To build | - |
| CLB-02 | Spouse's salary from a concern where the taxpayer has substantial interest | s.64(1)(ii) | Schedule SPI | To build | - |
| CLB-03 | Minor child's income added to the parent with higher income; Rs 1,500 per child exempt | s.64(1A), 10(32) | Schedule SPI / EI | To build | - |
| CLB-04 | Income from assets transferred to daughter-in-law, or to a person for the benefit of spouse | s.64(1)(vi)-(viii) | Schedule SPI | To build | - |
| CLB-05 | Revocable transfers: income stays with the transferor | s.60-63 | Schedule SPI | To build | - |
| CLB-06 | Clubbed income keeps its head of income | s.64 | Schedule SPI | To build | - |

### EI: Exempt income

Schedules EI and PTI.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| EI-01 | PPF, SSY, EPF interest (within limits), tax-free bonds and other exempt interest | s.10(15), 10(11) | Schedule EI | To build | - |
| EI-02 | Life insurance maturity within limits | s.10(10D) | Schedule EI | To build | - |
| EI-03 | Agricultural income: exempt; net figure reported | s.10(1) | Schedule EI 2 | To build | - |
| EI-04 | Agricultural land details when net agricultural income exceeds Rs 5 lakh | ITR | Schedule EI | To build | - |
| EI-05 | Partner's share of firm profit | s.10(2A) | Schedule EI | To build | - |
| EI-06 | Income from a business trust / investment fund: pass-through split by head | s.115UA, 115UB | Schedule PTI | To build | - |
| EI-07 | DTAA-exempt income with treaty article | s.90 | Schedule EI 4 | To build | - |
| EI-08 | Any other exempt income by section from a fixed list, each section once | s.10 | Schedule EI 3 | To build | - |
| EI-09 | Exempt income does not reduce total income but agricultural income is used for rate | Finance Act | Part B-TI | To build | - |

## Part A: set-off, deductions and tax

### CYL: Current-year set-off

Schedule CYLA. Losses of this year against income of this year.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CYL-01 | House-property loss set off against other heads up to Rs 2 lakh | s.71(3A) | Schedule CYLA | Built | Act text |
| CYL-02 | Business loss never set off against salary | s.71(2A) | Schedule CYLA | Built | Act text |
| CYL-03 | Business loss against other heads except salary | s.71(1) | Schedule CYLA | Partly | Act text |
| CYL-04 | Loss from one source set off against another source under the same head first | s.70 | Schedule CYLA | To build | Act text |
| CYL-05 | Speculative, specified business, race-horse and VDA losses kept apart | s.73, 73A, 74A, 115BBH | Schedule CYLA | To build | - |
| CYL-06 | Capital loss never set off against other heads | s.71(3) | Schedule CYLA | To build | Act text |
| CYL-07 | Losses not set off against 115BBE, 115BB, 115BBJ income | s.115BBE(2), 58(4) | Schedule CYLA | To build | - |
| CYL-08 | Losses set off first against slab-rate income, then special-rate income in the cheapest order | s.71 | Schedule CYLA | To build | - |
| CYL-09 | Other sources loss (other than lottery) set off against other heads | s.71 | Schedule CYLA | To build | - |
| CYL-10 | Remaining loss of each type to Schedule CFL | s.72-74A | Schedule CYLA / CFL | To build | - |

### BFL: Brought-forward losses

Schedules BFLA, CFL and UD. Today nothing comes in from earlier years.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| BFL-01 | Loss register by year and type for the last 8 years (4 for speculation) | s.72-74A | Schedule CFL | To build | Act text |
| BFL-02 | Brought-forward business loss against business income only, within 8 years | s.72 | Schedule BFLA | To build | Act text |
| BFL-03 | Brought-forward HP loss against HP income only, within 8 years | s.71B | Schedule BFLA | To build | Act text |
| BFL-04 | Brought-forward STCL against any capital gain; LTCL against LTCG only | s.74 | Schedule BFLA | To build | Act text |
| BFL-05 | Speculation loss against speculation income only, 4 years | s.73(4) | Schedule BFLA | To build | Act text |
| BFL-06 | Specified business loss without time limit | s.73A | Schedule BFLA | To build | Act text |
| BFL-07 | Race horses loss 4 years | s.74A | Schedule BFLA | To build | Act text |
| BFL-08 | Unabsorbed depreciation against any head except salary, no time limit, after current year's depreciation | s.32(2) | Schedule BFLA / UD | To build | - |
| BFL-09 | Order: current year losses first, then brought-forward losses, then unabsorbed depreciation | s.32(2), 72 | Schedule BFLA | To build | - |
| BFL-10 | Losses carried forward only if the loss-year return was filed by the s.139(1) due date (not for HP loss and depreciation) | s.80, 139(3) | Schedule CFL | To build | - |
| BFL-11 | New regime: losses from additional depreciation / disallowed deductions cannot be used | s.115BAC(2)(ii) | Schedule BFLA | To build | Act text |
| BFL-12 | Losses adjusted after assessment / rectification in earlier years | s.72 | Schedule CFL | To build | - |

### DED: Deductions (Chapter VI-A)

Schedule VI-A and each deduction schedule.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| DED-01 | 80C overall cap Rs 1.5 lakh (with 80CCC and 80CCD(1)) | s.80C, 80CCE | Schedule VI-A | Built | Act text |
| DED-02 | 80C item list: PF, PPF, ELSS, life insurance, NSC, SSY, 5-year FD, tuition (two children), home-loan principal, stamp duty, SCSS, ULIP | s.80C(2) | Schedule 80C | To build | - |
| DED-03 | Life insurance premium allowed only up to 10% of sum assured (20% for older policies, 15% for disability) | s.80C(3) | Schedule 80C | To build | - |
| DED-04 | Reversal of 80C if house sold within 5 years or policy stopped early | s.80C(5) | Schedule VI-A | To build | - |
| DED-05 | 80CCC pension fund contributions | s.80CCC | Schedule VI-A | To build | - |
| DED-06 | 80CCD(1): own NPS up to 10% of salary (20% of GTI if self-employed), within the Rs 1.5 lakh total | s.80CCD(1) | Schedule VI-A | To build | - |
| DED-07 | 80CCD(1B): extra NPS up to Rs 50,000, old regime | s.80CCD(1B) | Schedule VI-A | Built | Act text |
| DED-08 | 80CCD(2): employer NPS up to 14% (new regime, Government in old) / 10% (others, old) of salary | s.80CCD(2) | Schedule VI-A | Built | Act text |
| DED-09 | 80CCH: Agniveer Corpus Fund, both regimes | s.80CCH | Schedule VI-A | To build | - |
| DED-10 | 80D amount entered with limits | s.80D | Schedule 80D | Partly | Act text |
| DED-11 | 80D detail: self/family Rs 25,000 (Rs 50,000 senior), parents Rs 25,000 (Rs 50,000 senior), preventive check-up Rs 5,000 within, medical bills for uninsured seniors, no cash premium | s.80D | Schedule 80D | Partly | Act text |
| DED-12 | 80DD: dependant with disability Rs 75,000 / Rs 1.25 lakh (severe), Form 10-IA | s.80DD | Schedule 80DD | To build | Act text |
| DED-13 | 80DDB: specified diseases Rs 40,000 / Rs 1 lakh (senior), less insurance reimbursement | s.80DDB | Schedule VI-A | To build | Act text |
| DED-14 | 80E: education loan interest, 8 years, no cap | s.80E | Schedule 80E | Built | Act text |
| DED-15 | 80EE / 80EEA / 80EEB with loan sanction-date conditions | s.80EE, 80EEA, 80EEB | Schedules 80EE, 80EEA, 80EEB | To build | Act text |
| DED-16 | 80G amount entered | s.80G | Schedule 80G | Partly | - |
| DED-17 | 80G detail: 100% / 50% with or without qualifying limit of 10% of adjusted GTI; cash up to Rs 2,000; donee PAN and ARN | s.80G(1)-(5) | Schedule 80G | To build | - |
| DED-18 | 80GG: rent paid without HRA, least of Rs 5,000 a month, 25% of adjusted total income, rent minus 10%; Form 10BA | s.80GG, Rule 11B | Schedule VI-A | To build | Act text |
| DED-19 | 80GGA: donations for scientific research / rural development (not for business income) | s.80GGA | Schedule 80GGA | To build | - |
| DED-20 | 80GGC: political party contributions not in cash | s.80GGC | Schedule 80GGC | To build | - |
| DED-21 | 80-IA, 80-IAB, 80-IAC, 80-IB, 80-IBA, 80-IC, 80-IE profit-linked deductions with audit forms | s.80-IA etc. | Schedules 80-IA, 80-IB, 80-IC | To build | - |
| DED-22 | 80JJA, 80JJAA (new employees, both regimes), 80LA, 80P, 80QQB, 80RRB | s.80JJA etc. | Schedule VI-A | To build | - |
| DED-23 | 80TTA up to Rs 10,000 (non-seniors), 80TTB up to Rs 50,000 (seniors) | s.80TTA, 80TTB | Schedule VI-A | Built | Act text |
| DED-24 | 80U: self disability Rs 75,000 / Rs 1.25 lakh | s.80U | Schedule 80U | To build | Official file |
| DED-25 | Total deductions capped at gross total income excluding special-rate income | s.80A(2), 80AB | Part B-TI | Built | - |
| DED-26 | No VI-A deduction against 111A, 112, 112A, 115BB, 115BBE, 115BBH income | s.111A(1), 112(2), 112A(4) | Part B-TI | To build | - |
| DED-27 | New regime: only 80CCD(2), 80CCH, 80JJAA allowed | s.115BAC(2) | Schedule VI-A | Built | Official file |
| DED-28 | Profit-linked deductions only if the return is filed by the due date | s.80AC | Schedule VI-A | To build | - |

### TI: Total income

Part B-TI.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| TI-01 | Income by heads, current-year set-off, gross total income | s.14, 80B(5) | Part B-TI | Built | - |
| TI-02 | Total income rounded to nearest Rs 10 | s.288A | Part B-TI | Built | - |
| TI-03 | Brought-forward losses set off before gross total income | s.72-74 | Part B-TI | To build | - |
| TI-04 | Losses to be carried forward shown from CFL; current year carry-forward blocked for late returns (except HP loss) | s.80 | Part B-TI | Partly | - |
| TI-05 | Deemed total income for AMT | s.115JC | Part B-TI / Schedule AMT | To build | - |
| TI-06 | Net agricultural income for rate purposes | Finance Act | Part B-TI | To build | - |
| TI-07 | Income chargeable at special rates shown separately and tied to Schedule SI | s.111A etc. | Part B-TI / SI | To build | - |

### TAX: Tax on total income

Part B-TTI and Schedule SI.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| TAX-01 | Slab tax, new regime: 0-4L nil, 5% up to 8L, 10% to 12L, 15% to 16L, 20% to 20L, 25% to 24L, 30% above | s.115BAC(1A) | Part B-TTI | Built | Act text |
| TAX-02 | Slab tax, old regime: by age band | Finance Act, Part I | Part B-TTI | Built | Act text |
| TAX-03 | Special-rate tax on 111A, 112A, 112 | s.111A, 112, 112A | Schedule SI | Built | - |
| TAX-04 | Special-rate tax on every SI item: 115BB, 115BBJ, 115BBE, 115BBH, 115A, 115AC, 115AD, 115E, 115BBF, 115BBG, accumulated PF, DTAA rates | s.115A-115BBJ | Schedule SI | To build | - |
| TAX-05 | Agricultural income partial integration (above Rs 5,000 and non-agri income above basic exemption) | Finance Act, Part I | Part B-TTI 1a/1b | To build | - |
| TAX-06 | Rebate 87A: old regime up to Rs 12,500 if total income up to Rs 5 lakh | s.87A | Part B-TTI | Built | Act text |
| TAX-07 | Rebate 87A: new regime up to Rs 60,000 if total income up to Rs 12 lakh, with marginal relief; only on slab tax | s.87A | Part B-TTI | Built | Act text |
| TAX-08 | Rebate only for resident individuals (not HUF, not non-residents) | s.87A | Part B-TTI | Partly | Act text |
| TAX-09 | Surcharge 10% / 15% / 25% / 37% (new regime capped at 25%) with marginal relief | Finance Act, Part I | Part B-TTI | Built | Act text |
| TAX-10 | Surcharge on dividend and 111A / 112 / 112A income capped at 15% | Finance Act, Part I | Part B-TTI | Partly | Act text |
| TAX-11 | Surcharge on 115BBE tax at 25% flat | Finance Act | Part B-TTI | To build | Act text |
| TAX-12 | Health and education cess 4% | Finance Act | Part B-TTI | Built | Secondary |
| TAX-13 | Tax on deemed total income (AMT) and higher of normal and AMT | s.115JC | Part B-TTI 1d/2i | To build | - |
| TAX-14 | AMT credit set off and carried forward 15 years | s.115JD | Schedule AMTC | To build | - |
| TAX-15 | Additional tax on secondary transfer pricing adjustment | s.92CE | Schedule TPSA | To build | - |
| TAX-16 | Net tax rounded to nearest Rs 10 | s.288B | Part B-TTI | Built | - |
| TAX-17 | Non-residents: basic exemption shortfall not usable against special-rate gains | s.111A, 112, 112A provisos | Part B-TTI | Built | - |

## Part A: reliefs, payments, interest and filing

### REL: Reliefs and foreign income

Schedules FSI, TR1, FA and Part B-TTI reliefs.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| REL-01 | Relief for salary arrears | s.89 | Part B-TTI | To build | - |
| REL-02 | Foreign tax credit under a treaty (Form 67), country by country, source by source, lower of Indian and foreign tax | s.90, Rule 128 | Schedule FSI / TR | To build | - |
| REL-03 | Unilateral relief where no treaty exists | s.91 | Schedule FSI / TR | To build | - |
| REL-04 | Foreign income by country and head | s.5 | Schedule FSI | To build | - |
| REL-05 | Foreign assets disclosure: bank accounts, equity, custodial, insurance, other assets, signing authority, trusts (calendar-year basis) | Black Money Act | Schedule FA | To build | - |
| REL-06 | Relief on foreign retirement account income | s.89A | Schedule OS | To build | - |

### PAY: Taxes paid

Schedules TDS1, TDS2, TDS3, TCS and IT.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| PAY-01 | TDS, TCS, advance tax and self-assessment tax as totals | s.199, 206C | Part B-TTI 10 | Built | - |
| PAY-02 | TDS on salary per employer (TAN, amount, tax) | s.192 | Schedule TDS1 | To build | - |
| PAY-03 | TDS on other income per deductor with section, year of deduction, amount claimed and carried forward | s.194-195 | Schedule TDS2 | To build | - |
| PAY-04 | TDS on rent / property (Form 26QC / 26QB) by buyer or tenant PAN | s.194-IA, 194-IB | Schedule TDS3 | To build | - |
| PAY-05 | TDS claimed in a different person's hands (clubbing, joint holder) | Rule 37BA | Schedule TDS2 | To build | - |
| PAY-06 | TDS carried forward to a later year when income is taxed later | Rule 37BA(3) | Schedule TDS2 | To build | - |
| PAY-07 | TCS credit with collector TAN, claimed and carried forward | s.206C | Schedule TCS | To build | - |
| PAY-08 | Advance tax and self-assessment tax challans: BSR code, date, serial, amount | s.140A, 208 | Schedule IT | To build | - |
| PAY-09 | Match claimed credits against 26AS / AIS; flag differences | s.199, Rule 37BA | Schedules TDS / IT | To build | - |

### INT: Interest and fees

Part B-TTI 7. None of these are built yet.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| INT-01 | Advance tax required when tax after TDS / TCS is Rs 10,000 or more | s.208 | Part B-TTI | To build | Secondary |
| INT-02 | Resident senior citizen with no business income: no advance tax | s.207(2) | Part B-TTI | To build | Secondary |
| INT-03 | Instalments: 15% by 15 June, 45% by 15 September, 75% by 15 December, 100% by 15 March; presumptive taxpayers 100% by 15 March | s.211 | Schedule IT | To build | Secondary |
| INT-04 | 234A: 1% a month on tax unpaid after the s.139(1) due date until filing; part month counts as full | s.234A | Part B-TTI 7 | To build | Act text |
| INT-05 | 234B: 1% a month from 1 April if advance tax paid is under 90% of assessed tax | s.234B | Part B-TTI 7 | To build | Act text |
| INT-06 | 234C: 1% a month for 3 months on each short instalment (1 month for March), with 12% and 36% tolerance | s.234C | Part B-TTI 7 | To build | Act text |
| INT-07 | 234C: capital gains, lottery, dividends and new business income counted only from the quarter they arise | s.234C proviso | Schedule CG Table F, OS | To build | - |
| INT-08 | Rounding for interest: tax down to nearest Rs 100, part months count as full months | Rule 119A | Part B-TTI 7 | To build | - |
| INT-09 | 234F: late fee Rs 5,000; Rs 1,000 if total income up to Rs 5 lakh | s.234F | Part B-TTI 7 | To build | Act text |
| INT-10 | 234-I: fee for a revised return filed after 31 December: Rs 1,000 if total income is up to Rs 5 lakh, Rs 5,000 above | s.234-I | Part B-TTI | To build | Corrected |
| INT-11 | 244A interest on refund at 0.5% a month (not computed in the return, shown for estimates) | s.244A | Info only | To build | - |
| INT-12 | 234D interest on excess refund | s.234D | Info only | To build | - |
| INT-13 | Self-assessment tax: interest and fee paid first, then tax | s.140A(2) | Schedule IT | To build | - |

### FIN: Final position

Part B-TTI, refund and payable.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| FIN-01 | Net payable or refund | s.140A, 237 | Part B-TTI | Built | - |
| FIN-02 | Aggregate liability = net tax + interest and fees | ITR | Part B-TTI | To build | - |
| FIN-03 | Refund to a pre-validated bank account; bank details list | s.237 | Part B-TTI | To build | - |
| FIN-04 | Updated return additional tax: 25% / 50% / 60% / 70% of tax plus interest by year of filing | s.140B | ITR-U Part B-ATI | To build | - |

### DIS: Disclosures

Schedules AL, FA, GST, director and unlisted shares.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| DIS-01 | Schedule AL: assets and liabilities when total income exceeds the ITR threshold | ITR | Schedule AL | To build | - |
| DIS-02 | Schedule FA: all foreign assets for residents (not RNOR / non-residents) | ITR | Schedule FA | To build | - |
| DIS-03 | Unlisted shares held: opening, bought, sold, closing per company | ITR | Part A General | To build | - |
| DIS-04 | Directorships: company name, PAN, DIN, listed or not | ITR | Part A General | To build | - |
| DIS-05 | Schedule GST: turnover by GSTIN | ITR | Schedule GST | To build | - |
| DIS-06 | Bank account details, at least one for refund | ITR | Part B-TTI | To build | - |

### RET: Return type and form

Choosing and filing the correct return.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| RET-01 | ITR form selection: ITR-1 (resident, income up to Rs 50 lakh, salary, house property, other sources, 112A up to Rs 1.25 lakh), ITR-2 (no business), ITR-3 (business, books), ITR-4 (presumptive) | Rule 12 | Form choice | To build | - |
| RET-02 | Filing section: 139(1) original, 139(4) belated, 139(5) revised, 139(8A) updated, 139(9) defective, 142(1) / 148 notices | s.139, 142, 148 | Filing status | To build | - |
| RET-03 | Due dates: 31 July non-audit, 31 October audit, 30 November transfer pricing; belated / revised till 31 December | s.139(1), (4), (5) | Filing status | To build | - |
| RET-04 | Revised return cannot follow a return filed after a 142(1) notice | s.139(5) | Filing status | To build | - |
| RET-05 | Updated return limits: not for losses, not when tax falls, not after search / survey | s.139(8A) | ITR-U | To build | - |
| RET-06 | Return filed after due date: current-year losses (except HP) not carried forward; regime choice limited | s.80, 115BAC(6) | Part B-TI | To build | - |
| RET-07 | Return preparer details | s.139B | TRP schedule | To build | - |
| RET-08 | Verification: name, capacity, PAN, place | Rule 12 | Verification | To build | - |

### OUT: Output, checks and data

Turning a computation into a filed return.

| ID | Rule | Law | ITR place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| OUT-01 | Produce the Department's JSON for ITR-1, 2, 3, 4 that validates against the schema | Schema | JSON | To build | - |
| OUT-02 | Run the Department's Category A checks before export (would block upload) | Validation rules | JSON | To build | - |
| OUT-03 | Warn on Category B and D checks (defective-return notices / claims needing forms) | Validation rules | JSON | To build | - |
| OUT-04 | Totals and cross-schedule ties match (e.g. TI = GTI minus VI-A, within Rs 5) | Validation rules | JSON | To build | - |
| OUT-05 | Import prefill JSON and AIS / TIS; mark each value's source | - | Import | To build | - |
| OUT-06 | Read Form 16 Part A and B | - | Import | To build | - |
| OUT-07 | Read broker and CAMS / KFintech capital-gains statements | - | Import | To build | - |
| OUT-08 | Compare engine figures with 26AS / AIS and list mismatches | - | Report | To build | - |
| OUT-09 | Computation sheet printout for the client file | - | Report | To build | - |
| OUT-10 | Rule files per year (FY 2025-26 and FY 2026-27 today) | Finance Acts | Engine | Built | - |
| OUT-11 | Rule files for earlier years for belated / updated returns and notices | Finance Acts | Engine | To build | - |
| OUT-12 | Income-tax Act 2025 renumbering for tax years from 2026-27 (some section numbers still unconfirmed) | 2025 Act | Engine | Partly | - |

## Part B: the Department's checks

The portal runs 2,630 checks across ITR-1 to ITR-4 on every uploaded return; the engine must run them all before it produces the JSON. Category A refuses the upload. Category B accepts it but may bring a defective-return notice u/s 139(9). Category D accepts it but may refuse a claim without its form.

| Form | Category A | Category B | Category D | Total |
| --- | --- | --- | --- | --- |
| ITR-1 | 339 | 9 | 1 | 349 |
| ITR-2 | 764 | 25 (B and D together) | - | 789 |
| ITR-3 | 1029 | 40 | 17 | 1086 |
| ITR-4 | 399 | 5 | 2 | 406 |

The full wording is in the official PDFs saved in `docs/official`; the PDF version of this catalogue lists every rule number by schedule. "Calculation" below counts checks that test an amount, total or limit; they double as tests for Part A.

### ITR-3 checks by schedule

| Schedule | Checks | Calculation | Category A | Category B | Category D |
| --- | --- | --- | --- | --- | --- |
| General / other | 237 | 121 | 202 | 23 | 12 |
| Schedule CG | 122 | 95 | 120 | 2 | 0 |
| Schedule 80 deductions | 79 | 25 | 79 | 0 | 0 |
| Schedule BP | 68 | 56 | 67 | 0 | 1 |
| Part A P&L | 50 | 38 | 48 | 1 | 1 |
| Schedule OS | 47 | 32 | 45 | 2 | 0 |
| Schedule S | 44 | 22 | 44 | 0 | 0 |
| Schedule VI-A | 44 | 16 | 37 | 6 | 1 |
| Part B-TI | 42 | 36 | 41 | 1 | 0 |
| Schedule CYLA | 34 | 27 | 34 | 0 | 0 |
| Schedule BFLA | 31 | 28 | 31 | 0 | 0 |
| Part B-TTI | 26 | 19 | 25 | 0 | 1 |
| Part A General | 21 | 5 | 21 | 0 | 0 |
| Schedule HP | 20 | 11 | 20 | 0 | 0 |
| Schedule SI | 16 | 15 | 16 | 0 | 0 |
| Schedule TDS | 15 | 6 | 15 | 0 | 0 |
| Schedule TR / FSI | 14 | 4 | 14 | 0 | 0 |
| Part A OI | 13 | 11 | 13 | 0 | 0 |
| Schedule DEP | 13 | 13 | 13 | 0 | 0 |
| Schedule DCG | 13 | 13 | 13 | 0 | 0 |
| Schedule AMT | 13 | 9 | 11 | 1 | 1 |
| Schedule DPM | 12 | 7 | 12 | 0 | 0 |
| Schedule DOA | 9 | 6 | 9 | 0 | 0 |
| Schedule 112A | 9 | 6 | 9 | 0 | 0 |
| Schedule 115AD | 9 | 6 | 9 | 0 | 0 |
| Schedule CFL | 8 | 8 | 8 | 0 | 0 |
| Schedule AMTC | 8 | 8 | 8 | 0 | 0 |
| Schedule TCS | 8 | 3 | 8 | 0 | 0 |
| Schedule TPSA | 7 | 6 | 7 | 0 | 0 |
| Schedule EI | 7 | 6 | 7 | 0 | 0 |
| Schedule IF | 6 | 3 | 4 | 2 | 0 |
| Schedule UD | 6 | 5 | 6 | 0 | 0 |
| Schedule VDA | 5 | 3 | 5 | 0 | 0 |
| Schedule RA | 5 | 4 | 5 | 0 | 0 |
| Schedule PTI | 5 | 5 | 5 | 0 | 0 |
| Schedule ESOP | 4 | 2 | 4 | 0 | 0 |
| Schedule ESR | 3 | 3 | 3 | 0 | 0 |
| Schedule 10AA | 3 | 1 | 2 | 1 | 0 |
| Part A BS | 2 | 0 | 1 | 1 | 0 |
| Part A Trading / Mfg | 2 | 2 | 2 | 0 | 0 |
| Schedule ICDS | 2 | 2 | 2 | 0 | 0 |
| Schedule FA | 2 | 0 | 2 | 0 | 0 |
| Schedule 5A | 1 | 1 | 1 | 0 | 0 |
| Schedule AL | 1 | 1 | 1 | 0 | 0 |

Schedules are found from each check's wording; "General / other" holds personal details, filing status and checks that name no schedule.

## Part C: return fields and build order

The return JSON has 2,798 fields in ITR-3, the largest form; each schedule below is filled by the Part A areas named beside it. A dash means the form does not have that schedule. Schema versions: ITR-1 V1.1, ITR-2 V1.2, ITR-3 V1.1, ITR-4 V1.1 (AY 2026-27).

| Schedule (JSON name) | ITR-1 | ITR-2 | ITR-3 | ITR-4 | Filled by areas |
| --- | --- | --- | --- | --- | --- |
| CreationInfo | 6 | 6 | 6 | 6 | OUT |
| Form\_ITR1 / ITR2 / ITR3 / ITR4 | 5 | 5 | 5 | 5 | RET |
| PersonalInfo | 32 | - | - | 35 | GEN |
| FilingStatus | 20 | - | - | 33 | GEN, RET |
| PartA\_GEN1 | - | 89 | 111 | - | GEN, RET, DIS |
| PartA\_GEN2 | - | - | 35 | - | BKS |
| PARTA\_BS | - | - | 70 | - | BKS |
| ManufacturingAccount | - | - | 21 | - | BKS |
| TradingAccount | - | - | 45 | - | BKS |
| PARTA\_PL | - | - | 167 | - | BKS, PRE |
| PARTA\_OI | - | - | 99 | - | BKS |
| PARTA\_QD | - | - | 25 | - | BKS |
| ITR1\_IncomeDeductions / IncomeDeductions | 122 | - | - | 116 | SAL, HP, OS, PRE, DED, TI |
| ITR1\_TaxComputation / TaxComputation | 14 | - | - | 13 | TAX, INT |
| ScheduleS | - | 45 | 45 | - | SAL, EXS |
| ScheduleEA10\_13A | 9 | - | - | 9 | EXS |
| ScheduleHP | - | 43 | 43 | - | HP |
| ScheduleBP (ITR-4) | - | - | - | 49 | PRE |
| ITR3ScheduleBP | - | - | 129 | - | BKS, PRE, SPC |
| ScheduleDPM | - | - | 76 | - | DEP |
| ScheduleDOA | - | - | 98 | - | DEP |
| ScheduleDEP | - | - | 13 | - | DEP |
| ScheduleDCG | - | - | 13 | - | DEP, CG |
| ScheduleESR | - | - | 30 | - | BKS |
| ScheduleCGFor23 | - | 318 | 364 | - | CG, CGX, CGS |
| Schedule112A / LTCG112A | 3 | 23 | 22 | 3 | CG |
| Schedule115AD | - | 23 | 22 | - | CG |
| ScheduleVDA | - | 7 | 8 | - | VDA |
| ScheduleOS | - | 137 | 137 | - | OS |
| ScheduleCYLA | - | 49 | 74 | - | CYL |
| ScheduleBFLA | - | 33 | 70 | - | BFL |
| ScheduleCFL | - | 52 | 116 | - | BFL |
| ITR3ScheduleUD | - | - | 18 | - | DEP, BFL |
| ScheduleICDS | - | - | 32 | - | BKS |
| Schedule10AA | - | - | 3 | - | BKS |
| Schedule80G | 72 | 72 | 72 | 72 | DED |
| Schedule80GGA | 15 | 15 | 15 | - | DED |
| Schedule80GGC | 13 | 13 | 13 | 13 | DED |
| Schedule80C | 3 | 3 | 3 | 3 | DED |
| Schedule80D | 33 | 33 | 33 | 33 | DED |
| Schedule80DD | 8 | 10 | 10 | 8 | DED |
| Schedule80U | 5 | 7 | 7 | 5 | DED |
| Schedule80E | 8 | 8 | 8 | 8 | DED |
| Schedule80EE | 8 | 8 | 8 | 8 | DED |
| Schedule80EEA | 9 | 9 | 9 | 9 | DED |
| Schedule80EEB | 9 | 9 | 9 | 9 | DED |
| Schedule80RA | - | - | 14 | - | BKS |
| Schedule80\_IA / 80\_IB / 80\_IC | - | - | 33 | - | DED |
| ScheduleVIA | - | 55 | 75 | - | DED |
| ScheduleAMT | - | 4 | 9 | - | TAX |
| ScheduleAMTC | - | 19 | 19 | - | TAX |
| ScheduleSI | - | 7 | 7 | - | TAX |
| ScheduleSPI | - | 6 | 6 | - | CLB |
| ScheduleIF | - | - | 13 | - | BKS |
| ScheduleEI / TaxExmpIntIncDtls | - | 25 | 26 | 5 | EI |
| SchedulePTI | - | 54 | 56 | - | EI |
| ScheduleTPSA | - | - | 13 | - | TAX |
| ScheduleFSI | - | 27 | 32 | - | REL |
| ScheduleTR1 | - | 13 | 13 | - | REL |
| ScheduleFA | - | 122 | 122 | - | REL, DIS |
| Schedule5A2014 | - | 19 | 25 | - | GEN |
| ScheduleAL | - | 20 | 33 | - | DIS |
| ScheduleGST | - | - | 2 | - | DIS |
| ScheduleESOP | - | 55 | 55 | - | SAL |
| PartB-TI | - | 30 | 38 | - | TI |
| PartB\_TTI | - | 53 | 53 | - | TAX, INT, FIN |
| TaxPaid / TaxPayments | 11 | - | - | 6 | PAY |
| Refund | 6 | - | - | 6 | FIN |
| ScheduleIT | - | 5 | 5 | 5 | PAY |
| ScheduleTDS1 / TDSonSalaries | 5 | 5 | 5 | 5 | PAY |
| ScheduleTDS2 / TDSonOthThanSals | 8 | 19 | 19 | 10 | PAY |
| ScheduleTDS3 / ScheduleTDS3Dtls | 9 | 20 | 20 | 11 | PAY |
| ScheduleTCS | 7 | 12 | 12 | 6 | PAY |
| TaxReturnPreparer | 3 | 3 | 3 | 3 | RET |
| Verification | 5 | 6 | 6 | 5 | RET |
| **Total fields** | **448** | **1,596** | **2,798** | **499** |  |

### Suggested build order

1. **Salaried and investors (ITR-1, ITR-2):** SAL, EXS, HP, OS, DED in detail, capital gains computation, set-off and exemptions, brought-forward losses, special-rate tax, interest, taxes paid. Covers most CA clients.
2. **Return output and checks:** OUT, RET, DIS and the Category A checks for ITR-1 and ITR-2, so a return uploads without errors.
3. **Small business (ITR-4):** PRE, regime switching, advance tax for presumptive filers.
4. **Books of account (ITR-3):** BKS, DEP, SPC, VDA, CLB, EI, REL and the ITR-3 checks.
5. **Residence and foreign:** residential status, foreign tax credit, Schedule FA, non-resident rates.
6. **Data import and years:** prefill, AIS, Form 16 and broker statements; earlier-year rule files.

A rule counts as done when its amount or limit is confirmed against the Act, hand-worked tests and the independent reference calculator agree, and every Department check that touches it passes.

## Part D: the rest of the product, beyond individuals and HUFs

272 rules in 17 areas, none built. Written in our own words; the Checked column shows how far each was verified (see Part F).

| Code | Area | Rules |
| --- | --- | --- |
| FRM | Partnership firms and LLPs | 18 |
| CMP | Companies | 21 |
| TRS | Trusts, institutions and other bodies | 20 |
| COP | Cooperative societies | 8 |
| NRX | Non-residents, foreign income and treaties | 22 |
| YRS | Years, law versions and the Income-tax Act 2025 | 14 |
| ADV | Advance tax and planning | 8 |
| TDS | TDS and TCS returns | 27 |
| AUD | Audit reports and special forms | 17 |
| ACC | Books of account and accounting | 14 |
| TPR | Transfer pricing and international tax | 8 |
| IMP | Data import and reconciliation | 17 |
| FIL | Filing inside the platform (ERI) | 18 |
| NTC | After filing: notices, rectification, appeals | 16 |
| CAO | CA office and platform features | 24 |
| RPT | Reports and statements | 10 |
| SEC | Security, privacy and quality | 10 |
|  | **Total** | **272** |

### FRM: Partnership firms and LLPs

Return ITR-5 (a resident firm other than an LLP can use ITR-4 on presumptive income).

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| FRM-01 | Taxpayer types: partnership firm and limited liability partnership; only a resident firm other than an LLP can use presumptive income | s.2(23), 44AD | ITR-5, ITR-4 | To build | - |
| FRM-02 | Flat tax rate 30% on total income; no slabs, no basic exemption | Finance Act, Part I | ITR-5 Part B-TTI | To build | Secondary |
| FRM-03 | Surcharge 12% above Rs 1 crore with marginal relief; cess 4% | Finance Act, Part I | ITR-5 Part B-TTI | To build | Secondary |
| FRM-04 | Book profit for the partner-remuneration limit: net profit with the Act's adjustments, before partner remuneration | s.40(b), Expl. 3 | ITR-5 Schedule BP | To build | - |
| FRM-05 | Partner remuneration allowed only to working partners, only if authorised by the deed, only for the period after the deed | s.40(b)(i), (ii) | ITR-5 Schedule BP | To build | - |
| FRM-06 | Partner remuneration limit: Rs 3 lakh or 90% of book profit on the first Rs 6 lakh, 60% on the balance | s.40(b)(v) | ITR-5 Schedule BP | To build | Secondary |
| FRM-07 | Interest to partners allowed up to 12% a year simple, only if the deed provides for it | s.40(b)(iv) | ITR-5 Schedule BP | To build | Secondary |
| FRM-08 | Partner's share of the firm's profit is exempt in the partner's hands | s.10(2A) | ITR-5 / Schedule EI | To build | - |
| FRM-09 | Partner's remuneration and interest taxed as business income to the extent allowed to the firm | s.28(v) | Schedule BP (partner) | To build | - |
| FRM-10 | Presumptive income of a firm under 44AD is after all deductions including partner remuneration; no further deduction | s.44AD(2) | ITR-4 | To build | - |
| FRM-11 | Transfer of a capital asset by a partner to the firm: full value is the amount credited to the partner's capital account | s.45(3) | Schedule CG | To build | Act text |
| FRM-12 | Distribution of assets to a partner on dissolution or retirement: firm taxed on money received plus market value of assets received, minus the partner's capital account balance | s.45(4); 2025 Act s.67(10) | Schedule CG | To build | Corrected |
| FRM-13 | Conversion of a firm into a company: exemption conditions (assets, shareholding, no benefit) and consequences of breach | s.47(xiii), 47A(3) | Schedule CG | To build | - |
| FRM-14 | Loss carry-forward after a change in partners: loss of the firm is lost to the extent of a retiring partner's share | s.78 | Schedule CFL | To build | Act text |
| FRM-15 | Alternative minimum tax for an LLP (and a firm claiming profit-linked deductions): 18.5% of adjusted total income; credit for 15 years | s.115JC, 115JD | Schedule AMT, AMTC | To build | Secondary |
| FRM-16 | Tax audit limits and forms for firms and LLPs | s.44AB | Form 3CB / 3CD | To build | - |
| FRM-17 | TDS on payments to partners (salary, remuneration, interest, bonus) above the yearly limit | s.194T | TDS module | To build | Secondary |
| FRM-18 | Partner details: name, PAN, share, remuneration, interest, capital | Part A General | ITR-5 Part A, Schedule IF | To build | - |

### CMP: Companies

Return ITR-6. Domestic and foreign companies.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CMP-01 | Domestic company is an Indian company or one resident in India; a foreign company is resident only if its effective management is in India | s.2(22A), 6(3) | ITR-6 Part A General | To build | - |
| CMP-02 | Regular rate: 25% if turnover of the reference year is within Rs 400 crore, else 30% | Finance Act, Part I | ITR-6 Part B-TTI | To build | Secondary |
| CMP-03 | Option for 22% (s.115BAA): no specified deductions, no MAT, option is once only and irrevocable | s.115BAA | ITR-6, opt-in form | To build | Act text |
| CMP-04 | Option for 15% (s.115BAB): domestic company incorporated on or after 1 October 2019 that began manufacturing by 31 March 2024; the date was not extended | s.115BAB | ITR-6, opt-in form | To build | Act text |
| CMP-05 | Foreign company rate 35% | Finance Act, Part I | ITR-6 Part B-TTI | To build | - |
| CMP-06 | Surcharge by band for regular companies; one flat rate for 115BAA / 115BAB companies; lower bands for foreign companies; marginal relief | Finance Act, Part I | ITR-6 Part B-TTI | To build | Secondary |
| CMP-07 | Minimum alternate tax: 15% of book profit; 14% from tax year 2026-27; 9% for IFSC units | s.115JB; 2025 Act s.206 | ITR-6 Schedule MAT | To build | Corrected |
| CMP-08 | Book profit: profit per the statutory accounts adjusted by the Act's additions and deductions (taxes, reserves, provisions, depreciation, etc.) | s.115JB(2) | ITR-6 Schedule MAT | To build | - |
| CMP-09 | MAT credit carried forward 15 years and set off when normal tax exceeds MAT | s.115JAA | ITR-6 Schedule MATC | To build | - |
| CMP-10 | MAT not applicable to a company that has opted for 115BAA / 115BAB | s.115JB(5A) | ITR-6 Schedule MAT | To build | Secondary |
| CMP-11 | Dividend received by a domestic company: deduction for dividend paid on to its shareholders | s.80M | ITR-6 Schedule VIA | To build | - |
| CMP-12 | Deemed dividend: loans or advances to a shareholder from accumulated profits taxed in the shareholder's hands | s.2(22)(e) | Schedule OS | To build | - |
| CMP-13 | Buyback of shares taxed as dividend in the shareholder's hands (from the cut-off date); cost becomes a capital loss | s.2(22)(f), 46A | Schedule OS, CG | To build | - |
| CMP-14 | Carry-forward of loss of a closely held company lost if shareholding changes by more than the limit | s.79 | ITR-6 Schedule CFL | To build | Act text |
| CMP-15 | Share premium above fair value for closely held company (angel tax): relevant for earlier years only | s.56(2)(viib) | Schedule OS | To build | - |
| CMP-16 | Capital gains on unlisted shares: stamp-duty / fair-value rule | s.50CA | Schedule CG | To build | - |
| CMP-17 | Tonnage tax scheme for shipping companies | s.115VA onward | ITR-6 | To build | - |
| CMP-18 | Shareholder and director details, share capital, auditor details | Part A General | ITR-6 Part A | To build | - |
| CMP-19 | Statutory audit and tax audit forms; transfer pricing report where applicable | s.44AB, 92E | Form 3CA / 3CD / 3CEB | To build | - |
| CMP-20 | Return verified with a digital signature (exception: company claiming s.11 exemption) | Rule 12 | ITR-6 Verification | To build | - |
| CMP-21 | Option for 25%: domestic manufacturing company set up and registered on or after 1 March 2016, only manufacture, production or research, no specified deductions | s.115BA; 2025 Act s.199 | ITR-6, opt-in form | To build | Act text |

### TRS: Trusts, institutions and other bodies

Return ITR-7 for trusts, institutions, political parties and similar; ITR-5 for others.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| TRS-01 | Charitable or religious trust or institution: income applied for its objects is exempt; at least 85% must be applied | s.11(1)(a) | ITR-7 Schedule I | To build | - |
| TRS-02 | Accumulation of the remaining 15% for up to 5 years by notice in the prescribed form | s.11(2) | ITR-7 Schedule I | To build | - |
| TRS-03 | Voluntary contributions with a direction that they form corpus are not income | s.11(1)(d) | ITR-7 Schedule I | To build | - |
| TRS-04 | Capital expenditure for the objects counts as application; carried-forward deficit of application not allowed | s.11(1) | ITR-7 Schedule I | To build | - |
| TRS-05 | Registration and approval of the trust or institution; validity period and renewal | s.12A, 12AB | ITR-7 Part A | To build | - |
| TRS-06 | Audit report of the trust in the prescribed form when income before exemption exceeds the basic exemption | s.12A(1)(b) | Form 10B / 10BB | To build | - |
| TRS-07 | Exemption denied or taxed at the maximum rate for investments outside the permitted modes or benefit to specified persons | s.11(5), 13 | ITR-7 Schedule | To build | - |
| TRS-08 | Business income of a trust: allowed only if incidental to the objects and separate books are kept | s.11(4A) | ITR-7 Schedule | To build | - |
| TRS-09 | Anonymous donations taxed at 30% (with exceptions) | s.115BBC | ITR-7 | To build | - |
| TRS-10 | Tax on accreted income when a trust converts, merges or loses registration | s.115TD | ITR-7 | To build | - |
| TRS-11 | Institutions exempt under their own clauses: universities, hospitals, funds, local authorities | s.10(23C), 10(20) | ITR-7 | To build | - |
| TRS-12 | Donor deduction for approved trusts and funds (50% / 100%, with or without a qualifying limit) | s.80G | Schedule 80G | To build | - |
| TRS-13 | Political party: exemption conditions (contributions, accounts, audit, cash limit) | s.13A | ITR-7 | To build | - |
| TRS-14 | Electoral trust | s.13B | ITR-7 | To build | - |
| TRS-15 | Private discretionary trust taxed at the maximum marginal rate; specific trust taxed in the trustee's hands for each beneficiary | s.161, 164 | ITR-5 | To build | - |
| TRS-16 | Revocable transfers and trusts: income taxed in the settlor's hands | s.61 to 63 | Schedule OS / clubbing | To build | - |
| TRS-17 | Business trusts (REIT, InvIT): income passes through to unit-holders by head | s.115UA | ITR-5, Schedule PTI | To build | - |
| TRS-18 | Investment funds (Category I and II pass through; Category III taxed at the fund) | s.115UB | ITR-5, Schedule PTI | To build | - |
| TRS-19 | Association of persons or body of individuals: slab rates when shares are determinate; maximum rate when indeterminate; member's share of income is exempt | s.167B, 86 | ITR-5 | To build | - |
| TRS-20 | AOP with a member taxed above the slab: the maximum marginal rate rule | s.167B(2) | ITR-5 | To build | - |

### COP: Cooperative societies

Return ITR-5 (ITR-7 where claiming exemption).

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| COP-01 | Normal rates: 10% up to Rs 10,000, 20% to Rs 20,000, 30% above | Finance Act, Part I | ITR-5 Part B-TTI | To build | - |
| COP-02 | Option for 22% with no specified deductions (s.115BAD) | s.115BAD | ITR-5 opt-in form | To build | Act text |
| COP-03 | Option for 15% for new manufacturing cooperatives set up on or after 1 April 2023 and commenced by 31 March 2024; non-manufacturing income at 22% | s.115BAE | ITR-5 opt-in form | To build | Act text |
| COP-04 | Deductions for cooperative societies: banks, credit societies, agricultural produce, consumers, labour, fishermen | s.80P(2) | Schedule 80P | To build | - |
| COP-05 | 80P not available if the society has opted for 115BAD | s.115BAD(1) | Schedule 80P | To build | Secondary |
| COP-06 | Alternative minimum tax at the lower rate | s.115JC | Schedule AMT | To build | Secondary |
| COP-07 | Surcharge 12% above Rs 1 crore with marginal relief | Finance Act, Part I | ITR-5 Part B-TTI | To build | - |
| COP-08 | Tax audit limits for societies | s.44AB | Form 3CB / 3CD | To build | - |

### NRX: Non-residents, foreign income and treaties

Extra rules for non-residents and for residents with foreign income. Residence tests are in GEN.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| NRX-01 | Income deemed to accrue or arise in India: business connection, salary for work in India, interest, royalty, fees for technical services, dividend, indirect transfer | s.9(1) | Schedule NR / Part B-TI | To build | - |
| NRX-02 | Senior-citizen slab limits and 80TTB apply only to resident individuals (80TTB: Department's rule 764; slabs: one secondary source); a non-resident senior can claim 80TTA, a resident senior cannot | Finance Act, Part I; s.80TTA, 80TTB | Part B-TI | To build | Act text |
| NRX-03 | Dividend, interest, royalty and technical fees of non-residents at the special rate or the treaty rate, whichever is lower | s.115A, 90 | Schedule SI | To build | Act text |
| NRX-04 | NRI investment income from foreign-exchange assets at 20% with no deduction, long-term gains on specified assets at 12.5%; option to continue under s.115-I | s.115E, 115-I | Schedule SI | To build | Act text |
| NRX-05 | Foreign institutional / portfolio investors: gains and income at special rates | s.115AD | Schedule SI, CG | To build | Act text |
| NRX-06 | Bonds and GDRs of Indian companies bought in foreign currency: 10% | s.115AC | Schedule SI | To build | Act text |
| NRX-07 | Units of offshore funds | s.115AB | Schedule SI | To build | Act text |
| NRX-08 | Non-resident sportspersons, entertainers and artistes | s.115BBA | Schedule SI | To build | - |
| NRX-09 | Presumptive income of non-residents: shipping, oil and gas services, aircraft, turnkey projects | s.44B, 44BB, 44BBA, 44BBB | Schedule BP | To build | Act text |
| NRX-10 | Professional / technical income of a non-resident through a permanent establishment | s.44DA | Schedule BP | To build | - |
| NRX-11 | Gains on shares and debentures of an Indian company: currency conversion rule (cost and sale in foreign currency) | s.48 first proviso | Schedule CG | To build | - |
| NRX-12 | No rebate u/s 87A and no use of the unused basic exemption against special-rate gains for non-residents | s.87A; s.111A, 112 provisos | Part B-TTI | To build | Act text |
| NRX-13 | Relief for foreign tax: credit in India for tax paid abroad, limited to Indian tax on that income, by country, treaty or not | s.90, 90A, 91, Rule 128 | Schedule TR, FSI | To build | - |
| NRX-14 | Form for claiming foreign tax credit must be filed on or before the return due date | Rule 128(9) | Form 67 | To build | - |
| NRX-15 | Treaty benefit conditions: tax residency certificate and Form 10F | s.90(4), (5) | Part A General | To build | - |
| NRX-16 | Foreign assets and income of residents (not RNOR or non-residents): disclosure schedule | Black Money Act 2015; Schedule FA | Schedule FA | To build | - |
| NRX-17 | RNOR: foreign income taxed only if from a business or profession controlled from India | s.5(1)(c), 6(6) | Part B-TI | To build | - |
| NRX-18 | Tax on payments to non-residents: withholding, lower-deduction certificate, remitter's forms | s.195, 197 | Forms 15CA, 15CB | To build | - |
| NRX-19 | Sale of property by a non-resident: buyer withholds at the capital gains rate; refund claim in the return | s.195 | Schedule CG, TDS | To build | Unclear |
| NRX-20 | Non-residents not eligible for ITR-1 or ITR-4 | Rule 12 | Part A General | To build | - |
| NRX-21 | Foreign-currency items: conversion rate rules for income, tax and gains | Rule 115 | Schedule FSI | To build | - |
| NRX-22 | Ordinarily resident with foreign income and taxes paid in several countries: country-wise schedules | Schedule FSI | Schedule FSI, TR | To build | - |

### YRS: Years, law versions and the Income-tax Act 2025

Rule files for each year, so earlier and later returns are computed under the law of their time.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| YRS-01 | Rule file for each assessment year back to AY 2018-19, for belated, revised, updated and reassessment returns | Finance Acts | OUT | To build | - |
| YRS-02 | Rate tables by year: slabs, rebate, surcharge, standard deduction, deduction limits | Finance Acts | Part B-TTI | To build | - |
| YRS-03 | Default regime by year: old regime before AY 2024-25, new regime from AY 2024-25 | s.115BAC | Part A General | To build | - |
| YRS-04 | Capital gains by transfer date: rates and indexation before and after 23 July 2024; the Rs 1 lakh and Rs 1.25 lakh exemption | s.111A, 112, 112A; Finance (No. 2) Act 2024 | Schedule CG | To build | Secondary |
| YRS-05 | Cost Inflation Index for every year; fair market value on 1 April 2001 and 31 January 2018 | s.48 Expl., 55(2) | Schedule CG | To build | - |
| YRS-06 | Rule file for FY 2026-27 (AY 2027-28) when the Finance Act 2026 is notified | Finance Act 2026 | OUT | To build | - |
| YRS-07 | Income-tax Act 2025 for tax years from 1 April 2026: new section numbers, "tax year" instead of previous year / assessment year | Income-tax Act 2025 | OUT | To build | Secondary |
| YRS-08 | Mapping between old and new section numbers so every result can be shown under either | Income-tax Act 2025 | OUT | To build | - |
| YRS-09 | Updated return: up to 48 months from the end of the assessment year; extra tax on tax and interest of 25%, 50%, 60%, 70% by how late (12, 24, 36, 48 months); not for refunds or losses | s.139(8A), 140B | ITR-U | To build | Corrected |
| YRS-10 | Belated and revised return time limits and late fee by year | s.139(4), (5), 234F | Filing status | To build | - |
| YRS-11 | Reassessment: time limits from the end of the assessment year and the income threshold | s.147 to 151 | Filing status | To build | - |
| YRS-12 | Interest on refund by year | s.244A | Part B-TTI | To build | - |
| YRS-13 | Form versions: the ITR form and JSON schema of each assessment year | Rules | OUT | To build | - |
| YRS-14 | Rule selection by date: the transaction date, payment date or filing date, whichever the law uses | General | OUT | To build | - |

### ADV: Advance tax and planning

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| ADV-01 | Advance tax is payable when tax after TDS is Rs 10,000 or more | s.208 | Part B-TTI 7 | To build | Secondary |
| ADV-02 | Instalment dates and shares: 15% by 15 June, 45% by 15 September, 75% by 15 December, 100% by 15 March | s.211 | Part B-TTI 7 | To build | Secondary |
| ADV-03 | Presumptive income (44AD / 44ADA): one instalment by 15 March | s.211(1)(b) | Part B-TTI 7 | To build | Secondary |
| ADV-04 | Resident senior citizens without business income need not pay advance tax | s.207(2) | Part B-TTI 7 | To build | - |
| ADV-05 | Income that arose late (capital gains, dividend): no interest if the shortfall is paid in the next instalments | s.234C provisos | Part B-TTI 7 | To build | - |
| ADV-06 | Payment records: challan details, bank code, serial number, date, matched to the return | s.140A | Schedule IT | To build | - |
| ADV-07 | Mid-year projection of income and tax per quarter, with the amount due by each date | s.211 | Planner | To build | - |
| ADV-08 | Tax-saving plan: unused room under each deduction, regime choice, and what changes | Chapter VI-A | Planner | To build | - |

### TDS: TDS and TCS returns

Quarterly statements and certificates, by deductors. A separate module from income-tax computation.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| TDS-01 | Deductor profile: TAN, category (company, individual, government), responsible person | s.203A | TDS Part A | To build | - |
| TDS-02 | Return forms: 24Q (salary), 26Q (non-salary, residents), 27Q (non-residents), 27EQ (TCS) | s.200(3), 206C(3) | Quarterly statements | To build | - |
| TDS-03 | Payment-based forms: 26QB (property), 26QC (rent), 26QD (contractor / professional by individuals and HUFs), 26QE (virtual digital assets) | s.194IA, 194IB, 194M, 194S | Challan-cum-statement | To build | - |
| TDS-04 | Deduction sections and rates by year: salary, interest, contractor, commission, rent, professional fees, purchase of goods, e-commerce, partners, benefit or perquisite, VDA, cash withdrawal | s.192 to 194T | Rate tables | To build | Act text |
| TDS-05 | Thresholds per payee per year and per payment (single and aggregate) | s.194 series | Rate tables | To build | - |
| TDS-06 | Salary TDS: estimate of tax for the year, regime of the employee, monthly deduction, adjustment for other income and for previous employer | s.192 | Form 24Q | To build | - |
| TDS-07 | Annual salary details (annexure II): breakup of salary and deductions by employee | Rule 31A | Form 24Q Q4 | To build | - |
| TDS-08 | Higher rate when the PAN is missing or invalid | s.206AA | TDS | To build | - |
| TDS-09 | Higher rate for non-filers of returns: omitted from 1 April 2025, but still applies to earlier periods | s.206AB, 206CCA | TDS | To build | Corrected |
| TDS-10 | Lower or nil deduction by certificate; Form 15G / 15H declarations | s.197, 197A | TDS | To build | - |
| TDS-11 | Deduction at the time of credit or payment, whichever is earlier; deposit due dates | s.194, Rule 30 | Challan | To build | - |
| TDS-12 | Challan matching: BSR code, serial number, date, amount, tax / interest / fee split | Rule 30 | Challan | To build | - |
| TDS-13 | Interest on late deduction (1% a month) and late deposit (1.5% a month) | s.201(1A) | Challan | To build | - |
| TDS-14 | Late-filing fee Rs 200 a day, capped at the tax deductible | s.234E | Statement | To build | Act text |
| TDS-15 | Penalty for failure to file statement or furnish correct details | s.271H | Statement | To build | - |
| TDS-16 | Deductee details and PAN verification | s.139A | Statement | To build | - |
| TDS-17 | Statement correction: add or change challans, deductees, PAN, amounts | Rule 31A | Correction statement | To build | - |
| TDS-18 | Production of the statement in the Department's format and validation with its utility; file validation errors | Rule 31A | FVU | To build | - |
| TDS-19 | Form 16 (salary) and Form 16A (non-salary) generated and issued in time, with the Department's authentication | s.203 | Form 16 / 16A | To build | - |
| TDS-20 | Form 27D for TCS | s.206C(5) | Form 27D | To build | - |
| TDS-21 | TCS: sale of alcohol, tendu leaves, scrap, timber, minerals, overseas tour packages, remittance abroad, motor vehicles, with thresholds; several rates change to 2% from 1 April 2026 (alcohol, scrap, tendu leaves and others) | s.206C; 2025 Act s.394 | Form 27EQ | To build | Act text |
| TDS-22 | Foreign remittance: accountant's certificate and remittance form before payment | s.195(6) | Form 15CB, 15CA | To build | - |
| TDS-23 | Default reports: short deduction, short payment, interest, late fee, and how to fix them | s.201 | Default list | To build | - |
| TDS-24 | Reconciliation of 24Q / 26Q with Form 26AS and the employee's Form 16 | s.203 | Reports | To build | - |
| TDS-25 | Annual information: Form 26AS / AIS data of the deductee, to match credit | s.203AA | Reports | To build | - |
| TDS-26 | Bulk entry: import deductee lists from Excel or accounting software | General | Data import | To build | - |
| TDS-27 | Multiple TANs and branches under one login | General | Office | To build | - |

### AUD: Audit reports and special forms

Reports a chartered accountant signs and files, and other forms tied to the return.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| AUD-01 | Tax audit applicability: turnover over the limit (higher if cash receipts and payments are small), professional receipts over the limit, presumptive claims below profit | s.44AB | Part A General | To build | Secondary |
| AUD-02 | Form 3CA (accounts audited under another law) and 3CB (others) | s.44AB; Rule 6G | Form 3CA / 3CB | To build | - |
| AUD-03 | Form 3CD: statement of particulars (all clauses): books, depreciation, 40A(3) cash, 43B, TDS defaults, GST, loans, partners | s.44AB | Form 3CD | To build | - |
| AUD-04 | Audit report for deduction claims under profit-linked provisions | s.80-IA, 80-IB | Form 10CCB | To build | - |
| AUD-05 | Audit report for a trust or institution | s.12A, 10(23C) | Form 10B / 10BB | To build | - |
| AUD-06 | Audit report for MAT credit / book profit certificate | s.115JB(4) | Form 29B | To build | - |
| AUD-07 | Transfer pricing report | s.92E | Form 3CEB | To build | - |
| AUD-08 | Report on the change of accounting year, method and effect | s.44AB | Form 3CD | To build | - |
| AUD-09 | Notice to opt out of the new regime for business income; withdrawal; return to the new regime | s.115BAC(6) | Form 10-IEA | To build | - |
| AUD-10 | Form for relief on salary arrears | s.89(1) | Form 10E | To build | - |
| AUD-11 | Form for treaty benefit | s.90(5) | Form 10F | To build | - |
| AUD-12 | Claim of foreign tax credit | Rule 128 | Form 67 | To build | - |
| AUD-13 | Opt-in forms for concessional company, cooperative and new manufacturing regimes | s.115BAA, BAB, BAD, BAE | Opt-in forms | To build | - |
| AUD-14 | Tax audit report filed by the CA on the portal and accepted by the assessee before the return is filed | s.44AB | Filing | To build | - |
| AUD-15 | Digital signature or e-verification by the CA, with the CA's membership number and UDIN | ICAI | Filing | To build | - |
| AUD-16 | Audit due dates: audit report before the return date; return date for audit cases | s.44AB, 139(1) | Filing | To build | - |
| AUD-17 | Fee for not getting accounts audited or not filing the audit report: Rs 75,000 up to one month, Rs 1.5 lakh after; Rs 50,000 / Rs 1 lakh for a transfer pricing report (Income-tax Act 2025, from 1 April 2026) | 2025 Act s.428(c), (d) | Filing | To build | Act text |

### ACC: Books of account and accounting

For business clients: figures are built from the books, not typed in.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| ACC-01 | Chart of accounts and opening balances per client per year | General | Books | To build | - |
| ACC-02 | Vouchers: sales, purchases, payments, receipts, journal, contra; day book and ledgers | General | Books | To build | - |
| ACC-03 | Import of ledgers or trial balance from accounting software or spreadsheets | General | Books | To build | - |
| ACC-04 | Bank reconciliation and cash-book checks (daily cash limits) | s.269ST, 40A(3) | Books | To build | - |
| ACC-05 | Trading, profit and loss account and balance sheet in the return's own format | Schedule P&L, BS | ITR-3 Part A-P&L / BS | To build | - |
| ACC-06 | Profit as per books converted to profit as per the Act: additions and deductions by section (40(a)(ia), 40A(2), 40A(3), 43B, 14A, 37, 36) | s.28 to 44 | Schedule BP | To build | - |
| ACC-07 | Payments to micro and small enterprises beyond 45 days: allowed only on payment | s.43B(h) | Schedule BP | To build | - |
| ACC-08 | Accounting standards for income computation (ICDS) and their adjustments | s.145(2) | Schedule ICDS | To build | - |
| ACC-09 | Inventory valuation methods and closing stock | ICDS II | Schedule BP | To build | - |
| ACC-10 | Depreciation by block of assets with additions, sales, balances; unabsorbed depreciation | s.32 | Schedule DPM, DOA, DEP | To build | - |
| ACC-11 | Fixed-asset register tied to the depreciation schedule | s.32 | Schedule DEP | To build | - |
| ACC-12 | Turnover reconciliation with GST returns (GSTR-1, 3B, 9) | GST Acts | Schedule GST | To build | - |
| ACC-13 | Loan and capital accounts with related persons; interest and deemed-dividend checks | s.40A(2), 2(22)(e) | Schedule BP | To build | - |
| ACC-14 | Closing the year: carry balances forward; lock the year after finalisation | General | Books | To build | - |

### TPR: Transfer pricing and international tax

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| TPR-01 | Specified domestic and international transactions with associated enterprises | s.92, 92A, 92BA | Form 3CEB | To build | - |
| TPR-02 | Arm's-length price methods: comparable uncontrolled price, resale price, cost plus, profit split, transactional net margin, other | s.92C | Form 3CEB | To build | - |
| TPR-03 | Safe harbour rules and the range / arithmetic-mean rules for tolerance | s.92C, Rule 10CB | Form 3CEB | To build | - |
| TPR-04 | Secondary adjustment | s.92CE | Schedule | To build | - |
| TPR-05 | Limit on interest deduction to associated enterprises (30% of earnings) | s.94B | Schedule BP | To build | - |
| TPR-06 | Master file and country-by-country report | s.92D, 286 | Forms 3CEAA to 3CEAD | To build | - |
| TPR-07 | Advance pricing agreement | s.92CC | Report | To build | - |
| TPR-08 | General anti-avoidance rule | s.95 to 102 | Notes | To build | - |

### IMP: Data import and reconciliation

Removes manual entry and finds mismatches. Standard files only; no proprietary files are decoded.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| IMP-01 | Annual Information Statement and Taxpayer Information Summary of the client | s.285BA | AIS import | To build | - |
| IMP-02 | Form 26AS: TDS, TCS, tax paid, high-value transactions | s.203AA | 26AS import | To build | - |
| IMP-03 | Prefill of the return: personal details, employer, bank accounts, returns filed, tax paid | s.139 | Prefill | To build | - |
| IMP-04 | Form 16 (Part A and B) in PDF or JSON form: salary breakup, TDS, deductions | s.203 | Form 16 import | To build | - |
| IMP-05 | Form 16A, 16B, 16C and interest certificates | s.203 | Certificate import | To build | - |
| IMP-06 | Bank statements: categorise interest, rent, salary, large cash | General | Statement import | To build | - |
| IMP-07 | Broker profit-and-loss and holdings statements (equity, F&O, MF, bonds) | s.45, 43(5) | Broker import | To build | - |
| IMP-08 | Mutual fund statements from the registrars (capital gain reports, consolidated account statement) | s.45 | MF import | To build | - |
| IMP-09 | Employer share-plan statements (ESOP, RSU, ESPP) | s.17(2)(vi) | ESOP import | To build | - |
| IMP-10 | Crypto and other virtual digital asset exchange statements | s.115BBH, 194S | VDA import | To build | - |
| IMP-11 | Overseas broker and bank statements | General | Foreign import | To build | - |
| IMP-12 | Property documents: purchase, sale, loan, builder statements | s.48, 54, 24 | Document capture | To build | - |
| IMP-13 | Previous year's return (JSON) for carry-forward losses, depreciation, and personal details | s.139 | Prior-year import | To build | - |
| IMP-14 | Spreadsheet templates for bulk entry of clients, income and deductions | General | Bulk import | To build | - |
| IMP-15 | Reading PDFs and images of documents into fields, with a person's check before use | General | OCR | To build | - |
| IMP-16 | Reconciliation: income per AIS and per client documents; TDS per 26AS and per Form 16; differences listed with reasons | s.203AA | Reports | To build | - |
| IMP-17 | Feedback on AIS items: agree, disagree, with reason | s.285BA | Reports | To build | - |

### FIL: Filing inside the platform (ERI)

Needs the Department's approval as an e-return intermediary and a hosted server. Details to be confirmed with the Department's current documents.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| FIL-01 | Registration as an e-return intermediary and approval for the platform's API access | Department scheme | Organisation | To build | - |
| FIL-02 | Security requirements: audit, policies, testing in the Department's sandbox before going live | Department scheme | Organisation | To build | - |
| FIL-03 | Taxpayer consent to file on their behalf, with authentication | Department scheme | Filing | To build | - |
| FIL-04 | Fetch prefill, AIS, 26AS through the permitted interface | Department scheme | Filing | To build | - |
| FIL-05 | Run the Department's checks on the JSON before submission | Validation rules | Filing | To build | - |
| FIL-06 | Submit the return and store the acknowledgement number and date | s.139 | Filing | To build | - |
| FIL-07 | e-Verification by Aadhaar OTP, net banking, bank or demat account code, digital signature; time limit after filing | s.140, Rule 12 | Filing | To build | - |
| FIL-08 | Posting a signed ITR-V where e-verification is not used (time limit) | Rule 12 | Filing | To build | - |
| FIL-09 | Revised, belated and updated returns linked to the original | s.139(4), (5), (8A) | Filing | To build | - |
| FIL-10 | Return status tracking: filed, verified, processed, defective | s.143(1) | Filing | To build | - |
| FIL-11 | Refund status, bank account validation, refund re-issue request | s.237, 244A | Filing | To build | - |
| FIL-12 | Tax payment from the platform: challan creation and payment status | s.140A | Filing | To build | - |
| FIL-13 | Tax-audit and other forms uploaded by CA and accepted by taxpayer inside the platform | s.44AB | Filing | To build | - |
| FIL-14 | Digital signature support for companies and audit cases | Rule 12 | Filing | To build | - |
| FIL-15 | Opt-in forms for regime, concessional rates and foreign tax credit filed through the platform | Various | Filing | To build | - |
| FIL-16 | Response to a defective-return notice within the time allowed | s.139(9) | Filing | To build | - |
| FIL-17 | Consent revocation and audit trail of every action on the taxpayer's behalf | Department scheme | Filing | To build | - |
| FIL-18 | Hosted servers, availability and incident handling for filing season peaks | General | Organisation | To build | - |

### NTC: After filing: notices, rectification, appeals

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| NTC-01 | Intimation of processing: compare the return with the intimation and list differences | s.143(1) | Notices | To build | - |
| NTC-02 | Rectification of a mistake in the intimation or an order | s.154 | Notices | To build | - |
| NTC-03 | Defective return notice and reply | s.139(9) | Notices | To build | - |
| NTC-04 | Scrutiny notices and questionnaires; reply bundle with working papers | s.143(2), 142(1) | Notices | To build | - |
| NTC-05 | Reassessment notices: information, show-cause, order | s.148, 148A | Notices | To build | - |
| NTC-06 | Demand and its adjustment against refunds; request for stay | s.156, 245, 220(6) | Notices | To build | - |
| NTC-07 | Late filing penalty | s.234F, 271F | Notices | To build | - |
| NTC-08 | Penalty for under-reporting or misreporting of income | s.270A | Notices | To build | - |
| NTC-09 | Appeal to the first appellate authority within the time limit; condonation of delay | s.246A, 249 | Appeals | To build | - |
| NTC-10 | Appeal to the tribunal | s.253 | Appeals | To build | - |
| NTC-11 | Relaxation or settlement under the Board's powers | s.119(2)(b) | Notices | To build | - |
| NTC-12 | Faceless proceedings: electronic reply, hearing request, and document upload | s.144B | Notices | To build | - |
| NTC-13 | Grievances and service requests for refund, processing, and mismatch | Department portal | Notices | To build | - |
| NTC-14 | Notice calendar with due dates and reminders | General | Office | To build | - |
| NTC-15 | Letters and drafts: standard replies for common notices, edited by the CA | General | Office | To build | - |
| NTC-16 | Link between each notice and the return version it relates to | General | Office | To build | - |

### CAO: CA office and platform features

What a CA practice needs around the computation.

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| CAO-01 | Client master: PAN validation, family and group links, categories, contact details | General | Clients | To build | - |
| CAO-02 | Aadhaar and PAN link status and other client-readiness checks | s.139AA | Clients | To build | - |
| CAO-03 | Several years per client with comparison and carry-forward between years | General | Clients | To build | - |
| CAO-04 | Staff users with roles (partner, manager, staff) and what each may see and change | General | Office | To build | - |
| CAO-05 | Work status per client: documents pending, in preparation, review, filed, verified, closed | General | Office | To build | - |
| CAO-06 | Checklists per return type | General | Office | To build | - |
| CAO-07 | Document vault with categories, versions, and sharing with the client | General | Office | To build | - |
| CAO-08 | Document request to clients by link, email or message, with status | General | Office | To build | - |
| CAO-09 | Due-date calendar for returns, audits, advance tax, TDS, with notices of extensions | General | Office | To build | - |
| CAO-10 | Reminders to staff and clients by email, SMS, message | General | Office | To build | - |
| CAO-11 | Fee, invoice and receipt tracking with tax on fees; outstanding report | General | Billing | To build | - |
| CAO-12 | Management reports: returns filed, pending, refunds due, workload, fees | General | Reports | To build | - |
| CAO-13 | Bulk operations: import many clients, bulk compute, bulk file where allowed | General | Office | To build | - |
| CAO-14 | Templates for repeat clients: copy last year's data | General | Office | To build | - |
| CAO-15 | Engagement letter and client approval of the computation with an e-sign | General | Office | To build | - |
| CAO-16 | Client portal: view the computation, upload documents, approve, pay | General | Office | To build | - |
| CAO-17 | Several firms or branches under one account | General | Office | To build | - |
| CAO-18 | Full audit trail of who changed what | General | Office | To build | - |
| CAO-19 | Backup, restore and export of all data | General | Office | To build | - |
| CAO-20 | Move-in tools: import from spreadsheets and standard return files of other packages | General | Office | To build | - |
| CAO-21 | Mobile-friendly view for clients | General | Office | To build | - |
| CAO-22 | Print and send: computation, return summary, acknowledgement, with the CA's letterhead | General | Reports | To build | - |
| CAO-23 | Help, release notes, and a rule-change log showing which rules changed in each version | General | Office | To build | - |
| CAO-24 | Support tools: remote diagnostics with the user's consent | General | Office | To build | - |

### RPT: Reports and statements

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| RPT-01 | Computation statement for both regimes side by side with the recommended regime | s.115BAC | Reports | To build | - |
| RPT-02 | Detailed explanation for every figure with the section of the Act | General | Reports | To build | - |
| RPT-03 | Capital gains statement by asset with dates, cost, indexation and rates | s.45 to 55 | Reports | To build | - |
| RPT-04 | Statement of exempt income, deductions claimed and proofs held | Chapter VI-A | Reports | To build | - |
| RPT-05 | Statement of carried-forward losses and depreciation | s.72 to 80 | Reports | To build | - |
| RPT-06 | Tax payment advice: advance tax dates and amounts, balance tax | s.211 | Reports | To build | - |
| RPT-07 | Form 16 and TDS certificate print for employers | s.203 | Reports | To build | - |
| RPT-08 | Balance sheet and profit-and-loss in standard formats for business clients | Schedule III | Reports | To build | - |
| RPT-09 | Summary by client for the practice: income, tax, refund | General | Reports | To build | - |
| RPT-10 | Year-to-year comparison with reasons for changes | General | Reports | To build | - |

### SEC: Security, privacy and quality

| ID | Rule | Law (1961 Act) | Place | Status | Checked |
| --- | --- | --- | --- | --- | --- |
| SEC-01 | Encryption of client data at rest and in transit | IT Act 2000 | Platform | To build | - |
| SEC-02 | PAN, bank and Aadhaar numbers masked on screens and never in logs | DPDP Act 2023 | Platform | To build | - |
| SEC-03 | Role-based access and two-step login | General | Platform | To build | - |
| SEC-04 | Consent, purpose and retention of personal data under the data protection law | DPDP Act 2023 | Platform | To build | - |
| SEC-05 | Data kept in India; backups; recovery tests | General | Platform | To build | - |
| SEC-06 | The Department's security requirements for intermediaries, including audits | Department scheme | Platform | To build | - |
| SEC-07 | No storage of the taxpayer's portal password; consent-based access only | Department scheme | Platform | To build | - |
| SEC-08 | Signing keys and digital signature tokens kept off shared systems | General | Platform | To build | - |
| SEC-09 | Release testing against the Department's checks, a reference calculator and tax-advisor cases before each rule change | General | Platform | To build | - |
| SEC-10 | Each rule change has a test, a reference to the law, and an entry in the change log | General | Platform | To build | - |

## Part E: scenarios the finished product must handle

130 taxpayer cases. Each becomes a test case, compared with the tax advisor's WinMan results and the reference calculator.


### Salaried people

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S001 | Salary only, one employer, new regime, income up to the rebate limit (no tax) | Handled | SAL, TAX |
| S002 | Salary above the rebate limit, both regimes compared, cheaper one shown | Handled | SAL, TAX |
| S003 | Salary with employer NPS contribution, old and new regime limits (14% / 10%) | Handled | DED |
| S004 | Salary with 80C, 80D, 80E, 80G, NPS 80CCD(1B) in the old regime | Handled | DED |
| S005 | High salary: surcharge with marginal relief, new-regime 25% cap | Handled | TAX |
| S006 | Salary with HRA (typed exempt amount; no HRA calculator yet) | Partly | EXS |
| S007 | HRA calculation from rent, basic, DA, city | Not yet | EXS |
| S008 | Two employers in one year (standard deduction once, TDS from both) | Not yet | SAL, PAY |
| S009 | Job change mid-year with a previous-employer Form 16 | Not yet | SAL, IMP |
| S010 | Salary with arrears and relief under s.89 (Form 10E) | Not yet | SAL, AUD |
| S011 | Gratuity, leave encashment, voluntary retirement, commuted pension on leaving | Not yet | EXS |
| S012 | Perquisites: company car, rent-free house, loans, club fees | Not yet | SAL |
| S013 | ESOP or RSU: perquisite on exercise, capital gain on sale, foreign shares | Not yet | SAL, CG, IMP |
| S014 | Employer contribution over Rs 7.5 lakh to PF / NPS / superannuation | Not yet | SAL |
| S015 | Leave travel concession | Not yet | EXS |
| S016 | Foreign salary or work abroad; resident but not ordinarily resident | Not yet | NRX |
| S017 | Professional tax by state | Not yet | SAL |

### Pensioners and senior citizens

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S018 | Pension, interest, 80TTB, 80D at the senior limit, old regime | Handled | DED, TAX |
| S019 | Super senior (80 and above) slabs in the old regime | Handled | TAX |
| S020 | Non-resident aged 60 or more (senior slabs must not apply; to be checked) | Partly | NRX |
| S021 | Family pension and its standard deduction | Not yet | SAL |
| S022 | Senior citizen (75+) exempt from filing under s.194P | Not yet | GEN |
| S023 | Form 15H and bank TDS on interest | Not yet | PAY |

### Investors and capital gains

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S024 | Listed shares: short and long term gains entered as totals | Partly | CG |
| S025 | Listed shares from broker statements with each trade, FIFO, charges | Not yet | CG, IMP |
| S026 | Gains split by transfer date around 23 July 2024 (two rates) | Not yet | CG, YRS |
| S027 | Equity mutual fund redemptions with grandfathering to 31 January 2018 | Not yet | CG |
| S028 | Debt mutual funds, bonds, gold funds, ETFs | Not yet | CG |
| S029 | Unlisted shares and fair-value rule | Not yet | CG |
| S030 | Residential property bought before 2001, cost at 1 April 2001, indexation choice | Not yet | CG |
| S031 | Property sold after July 2024: 12.5% without indexation or 20% with (property bought before the cut-off) | Not yet | CG |
| S032 | Exemption on house to house, or other asset to house (54, 54F) | Not yet | CGX |
| S033 | Exemption by 54EC bonds, 54B agricultural land, 54GB | Not yet | CGX |
| S034 | Capital gains account scheme and later withdrawal | Not yet | CGX |
| S035 | Capital loss carried forward 8 years and set-off order | Not yet | CGS, BFL |
| S036 | Bonus shares, rights, splits, mergers: cost and holding period | Not yet | CG |
| S037 | Share buyback loss | Not yet | CG |
| S038 | Jointly owned property sold: shares and exemptions | Not yet | CG |
| S039 | Intra-day equity trades (speculative business) | Not yet | SPC |
| S040 | Futures and options with turnover rules and audit applicability | Not yet | SPC, AUD |
| S041 | Crypto and virtual digital assets: 30%, no loss set-off, TDS | Not yet | VDA |
| S042 | Dividend with TDS; foreign dividend | Not yet | OS, NRX |
| S043 | Interest from bonds, T-bills, bank deposits with TDS | Not yet | OS |
| S044 | Foreign shares, RSUs and foreign bank accounts: foreign asset schedule | Not yet | NRX |
| S045 | Agricultural income with partial integration | Not yet | EI |
| S046 | Lottery, game and online-game winnings | Not yet | OS |
| S047 | Gifts above the limit from non-relatives; inheritance | Not yet | OS |
| S048 | Unexplained money or investments | Not yet | OS |

### House property

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S049 | One let-out house with municipal tax and interest | Handled | HP |
| S050 | One self-occupied house with interest up to Rs 2 lakh | Handled | HP |
| S051 | House property loss set off up to Rs 2 lakh and carried forward | Handled | HP, CYL |
| S052 | Two self-occupied houses | Partly | HP |
| S053 | Third house deemed let out | Not yet | HP |
| S054 | Co-owned house (share-wise) | Not yet | HP |
| S055 | Vacancy for part of the year; unrealised rent | Not yet | HP |
| S056 | Interest before construction ends (one-fifth over five years) | Not yet | HP |
| S057 | Arrears of rent and composite rent | Not yet | HP |
| S058 | Rent from a house held by a company or firm | Not yet | HP |

### Business and profession

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S059 | Business income typed as one net figure | Partly | PRE |
| S060 | Small shop: presumptive 6% / 8% of turnover | Not yet | PRE |
| S061 | Doctor, lawyer, consultant: presumptive 50% of receipts | Not yet | PRE |
| S062 | Goods carriage operator: presumptive per vehicle | Not yet | PRE |
| S063 | Proprietor with full books, profit and loss, balance sheet | Not yet | BKS, ACC |
| S064 | Depreciation by block, additions and sales | Not yet | DEP |
| S065 | Payments in cash above the limit and unpaid dues (40A(3), 43B) | Not yet | BKS |
| S066 | Tax audit applicability and audit report | Not yet | AUD |
| S067 | Business loss carried forward 8 years | Not yet | BFL |
| S068 | Opting out of presumptive taxation, five-year effect | Not yet | PRE |
| S069 | Opting out of the new regime by a business owner | Not yet | GEN, AUD |
| S070 | Commission agent or broker | Not yet | BKS |
| S071 | Freelancer with receipts from abroad | Not yet | BKS, NRX |
| S072 | Partner in a firm: share of profit, remuneration, interest | Not yet | FRM |

### HUF, minors and clubbing

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S073 | HUF with house property, interest and gains | Not yet | GEN, HP |
| S074 | HUF residence and karta | Not yet | GEN |
| S075 | Income of a minor child added to a parent (with the exemption) | Not yet | CLB |
| S076 | Gift or transfer to spouse and income from it | Not yet | CLB |
| S077 | Gift to son's wife or to a trust for the spouse | Not yet | CLB |
| S078 | Individual's property put into the family HUF | Not yet | CLB |

### Non-residents and foreign income

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S079 | NRI with Indian rent and NRO interest, TDS at the higher rate | Not yet | NRX |
| S080 | NRI sells property in India, buyer's TDS and refund | Not yet | NRX, CG |
| S081 | NRI with investment income taxed at 20% (115E) | Not yet | NRX |
| S082 | Returning NRI: residence tests and RNOR status | Not yet | GEN, NRX |
| S083 | Resident with foreign income and foreign tax credit | Not yet | NRX |
| S084 | Foreign assets and bank accounts: foreign asset schedule | Not yet | NRX |
| S085 | Citizen with Indian income above Rs 15 lakh and no tax abroad | Not yet | GEN |
| S086 | Borderline day-count for the 182-day and 60-day tests | Not yet | GEN |
| S087 | Expatriate working in India: treaty and tax residency certificate | Not yet | NRX |
| S088 | Payment by an Indian business to a non-resident: withholding and remittance forms | Not yet | TDS, NRX |

### Other taxpayers

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S089 | Firm with two partners: remuneration, interest, book profit | Not yet | FRM |
| S090 | Firm opting for presumptive income | Not yet | FRM |
| S091 | LLP with loss and alternative minimum tax | Not yet | FRM |
| S092 | Company opting for 22% | Not yet | CMP |
| S093 | Company on the regular rate with MAT | Not yet | CMP |
| S094 | New manufacturing company at 15% | Not yet | CMP |
| S095 | Company with brought-forward losses and a change of shareholders | Not yet | CMP |
| S096 | Foreign company with a permanent establishment | Not yet | CMP, NRX |
| S097 | Charitable trust: 85% application, accumulation | Not yet | TRS |
| S098 | Trust with business income or a breach of conditions | Not yet | TRS |
| S099 | Political party | Not yet | TRS |
| S100 | Cooperative society: 80P or 115BAD | Not yet | COP |
| S101 | AOP with determinate and indeterminate shares | Not yet | TRS |

### Losses, late returns and special years

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S102 | Current-year set-off of house property and business loss | Partly | CYL |
| S103 | Brought-forward losses by head and age; return-date condition | Not yet | BFL |
| S104 | Interest and fee for late return and shortfall of advance tax (234A/B/C/F) | Not yet | INT |
| S105 | Capital gain in March and the advance-tax interest relief | Not yet | ADV, INT |
| S106 | Belated return | Not yet | YRS, RET |
| S107 | Revised return | Not yet | YRS, RET |
| S108 | Updated return with extra tax | Not yet | YRS, RET |
| S109 | Return of a deceased person filed by a legal heir | Not yet | GEN |
| S110 | Return for an earlier assessment year under that year's law | Not yet | YRS |
| S111 | Refund with interest under s.244A | Not yet | INT, FIN |

### TDS and TCS

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S112 | Employer with many employees: quarterly salary statements and Form 16 | Not yet | TDS |
| S113 | Non-salary payments: contractors, rent, professional fees, interest, with thresholds | Not yet | TDS |
| S114 | Higher rate for missing PAN | Not yet | TDS |
| S115 | Late deduction or deposit: interest and fee | Not yet | TDS |
| S116 | Payments to non-residents with remittance forms | Not yet | TDS, NRX |
| S117 | Buyer's TDS on property purchase | Not yet | TDS |
| S118 | Correction of a filed statement | Not yet | TDS |
| S119 | Collection of tax at source by a seller | Not yet | TDS |
| S120 | Reconciliation of the statement with Form 26AS | Not yet | TDS, IMP |

### Filing and after filing

| No. | Scenario | Today | Areas |
| --- | --- | --- | --- |
| S121 | JSON for ITR-1 and ITR-2 passing all Department checks | Not yet | OUT |
| S122 | JSON for ITR-3, ITR-4, ITR-5, ITR-6, ITR-7 | Not yet | OUT |
| S123 | Prefill and AIS fetched with the taxpayer's consent | Not yet | FIL, IMP |
| S124 | Filing and e-verification inside the platform | Not yet | FIL |
| S125 | Reply to a defective-return notice | Not yet | NTC |
| S126 | Mismatch between return and intimation: rectification | Not yet | NTC |
| S127 | Scrutiny notice and reply | Not yet | NTC |
| S128 | Reassessment notice | Not yet | NTC |
| S129 | Refund failure and re-issue | Not yet | FIL |
| S130 | Appeal and stay of demand | Not yet | NTC |

## Part F: how the rules were checked

Of 626 rules, 108 were checked against the Act or Finance Act text from the Department, 4 against the Department's validation rules, 23 against secondary sources only (web pages), 6 were corrected, and 3 have sources that disagree. 482 rules are not checked yet. Secondary means likely right but not proven: confirm against the Act before the rule is built.

| Item checked | Result | Source | Note |
| --- | --- | --- | --- |
| New-regime slabs (nil to Rs 4 lakh, 5% to 30% in Rs 4 lakh steps, 30% above Rs 24 lakh) | Confirmed | Secondary, 8 pages agree | Engine matches. FY 2026-27: sources say slabs, rebate, standard deduction and surcharge are unchanged. |
| Old-regime slabs for seniors (Rs 3 lakh at 60-79, Rs 5 lakh at 80+; 5% / 20% / 30%) | Confirmed | Secondary | Engine matches for residents. |
| Senior slabs for non-residents | Confirmed, engine wrong | Finance Act 2025, First Schedule Part I and III; Income-tax Act 2025 s.2(100) | Senior slabs are for an individual resident in India only (the 2025 Act defines a senior citizen as a resident). The engine gives them to non-residents. Fix on its own branch. |
| 80TTB resident seniors only; 80TTA not for resident seniors | Confirmed, engine wrong | Official (Dept rules #763, #764) | Engine gives 80TTB to any person aged 60+, whatever the residence. Fix on its own branch. |
| Surcharge: 10% / 15% / 25% / 37% above Rs 50 lakh / 1 crore / 2 crore / 5 crore; new regime capped at 25% | Confirmed | Secondary, several pages agree | Engine matches. |
| Surcharge on dividend and on 111A / 112 / 112A gains capped at 15% | Confirmed, engine incomplete | Finance Act 2025, First Schedule Part I | Engine caps gains, but dividends are not capped. Also, the 25% and 37% bands are tested on income excluding dividend and 111A / 112 / 112A gains; if only the total including those is above Rs 2 crore the rate is 15%. The engine tests the full total, so it can charge too much. Needs a test case with Prabharan. |
| 87A rebate: Rs 12,500 up to Rs 5 lakh (old); Rs 60,000 up to Rs 12 lakh (new); not for non-residents or HUF | Confirmed | Official (Dept rules #957, #988, ITR-2 #533, #534) | Engine matches. |
| 80C Rs 1.5 lakh, 80CCD(1B) Rs 50,000, 80CCD(2) 10% (others), 80D limits Rs 25,000 / 50,000 / 1 lakh, 80TTA Rs 10,000, 80TTB Rs 50,000, 80E, 80EE Rs 50,000, 80EEA and 80EEB Rs 1.5 lakh, 80DDB Rs 40,000 / 1 lakh, 80DD and 80U Rs 75,000 / 1.25 lakh, 80GG lower of Rs 60,000 and 25% | Confirmed | Official (Dept rules, ITR-3 #693 to #776) | Amounts match the catalogue. Engine has 80C, 80CCD, 80D, 80E, 80G, 80TTA / 80TTB only. |
| House property: interest cap Rs 2 lakh; loss set-off against other heads Rs 2 lakh | Confirmed | Official (#645, #551) | Engine matches. |
| Gratuity limit Rs 25 lakh; VRS and retrenchment Rs 5 lakh; transport allowance Rs 3,200 a month (Rs 38,400 a year) | Confirmed | Official (#193, #196 and others) | Rules still to build. |
| 44ADA limits Rs 50 lakh / Rs 75 lakh | Confirmed | Official (#134, #137) and secondary | Rule still to build. |
| 44AD Rs 2 crore / Rs 3 crore, 6% / 8%; 44AB Rs 1 crore / Rs 10 crore; five-year lock-in | Confirmed | Secondary | Rules still to build. |
| Capital gains: 111A 20%, 112A 12.5% above Rs 1.25 lakh, 112 12.5% without indexation, from 23 July 2024; resident individual / HUF may choose the old method for land and buildings bought earlier | Confirmed | Secondary, including the CBDT FAQs on the PIB site | Engine matches. The land-and-building choice is not built. |
| 234A, 234B, 234C interest, advance tax Rs 10,000 limit and 15/45/75/100% dates, 234F Rs 1,000 / 5,000 | Confirmed | Secondary | Rules still to build. |
| Catalogue INT-10 said 234-I is interest on deferred ESOP tax | Corrected | Official (ITR-3 #990, #991) | 234-I is a fee for a revised return filed after 31 December: Rs 1,000 up to Rs 5 lakh income, Rs 5,000 above. Catalogue fixed. |
| Updated return: 48 months and extra tax of 25% / 50% / 60% / 70% | Corrected | Secondary | Old text had no figures. Catalogue updated. |
| Section 206AB / 206CCA | Corrected | Secondary | Omitted from 1 April 2025. Catalogue updated. |
| Section 194T: 10% on partner payments, Rs 20,000 a year per partner, from 1 April 2025 | Confirmed | Secondary | Rule still to build. |
| Firm / LLP: 30%, surcharge 12% above Rs 1 crore; partner remuneration Rs 3 lakh or 90% of first Rs 6 lakh, 60% after; interest 12% | Confirmed | Secondary | AMT at 18.5% confirmed but who is liable and the Rs 20 lakh threshold are not. |
| Companies: 22% option (115BAA, effective 25.168%), 15% option (115BAB, manufacturing began by 31 March 2024, not extended), MAT not for 115BAA / 115BAB | Confirmed | Secondary | The Rs 400 crore turnover test for the 25% rate and the foreign company rate of 35% were not confirmed. |
| Cooperatives: 115BAD 22%, 115BAE 15% (set up from 1 April 2023, began by 31 March 2024), AMT 15%, no 80P under the options | Confirmed | Secondary | Catalogue COP-03 updated. |
| Virtual digital assets 30% under 115BBH | Confirmed | Secondary | 194S rate (1%) not confirmed. |
| New-regime slabs for tax year 2026-27 (nil to Rs 4 lakh, 5% to 30%, 30% above Rs 24 lakh); 87A rebate s.156 (Rs 12,500 up to Rs 5 lakh; Rs 60,000 up to Rs 12 lakh with relief); standard deduction Rs 75,000 / Rs 50,000; 111A 20%, 112 12.5%; resident-only basic-exemption shortfall; land and building choice (s.197(3)); simple interest 1% a month | Confirmed | Income-tax Act 2025 as amended by Finance Act 2026 (Department copy) | Engine matches for the second rule set. The FY 2025-26 new-regime slab table itself was not read in the Finance Act 2025. |
| Income-tax Act 1961 PDF from India Code | Unusable | File check | That copy stops at 2019 amendments (no new regime, no 111A at 20%). Download the current consolidated 1961 Act from the Department's Acts page instead. |
| Income-tax Act 2025 takes effect 1 April 2026; new section numbers | Confirmed | Secondary | The section mapping itself was not checked. |
| NRI investment income under 115E: 20%; long-term gains 10% or 12.5% | Sources disagree | Secondary | Rate to confirm before building. |
| Tax withheld on a non-resident's property sale under s.195 | Sources disagree | Secondary | Rates quoted: 12.5%, 20%, 30%, plus surcharge. A 2026 change to the PAN used was mentioned by one source only. |
| TDS on e-commerce, purchase of goods, perquisites (194O, 194Q, 194R), 194S, 234E fee Rs 200 a day, lottery 115BB, online games 115BBJ, Form 67 due date | Not confirmed | Search returned nothing usable | Left as written; still unchecked. |
| Residence rules: 182 days; 60 days plus 365 days; 120 days for citizens / PIOs above Rs 15 lakh; crew and overseas employment; deemed resident; RNOR tests; HUF and company residence; scope of income | Confirmed | Income-tax Act 2025, ss.5, 6 | GEN-02 to GEN-07 match. The 1961 Act sections quoted in the catalogue map one to one. |
| Salary: standard deduction; tax on employment (professional tax) deductible, not in the new regime; gratuity, commuted pension, retrenchment, VRS (Rs 5 lakh), leave encashment | Confirmed | Income-tax Act 2025, s.19 and Schedules | Amounts for gratuity, leave encashment and retrenchment are set by Central Government notification, so the notified figure has to be checked each year. |
| House property: 30% deduction; interest cap Rs 2 lakh (acquired within 5 years with certificate) or Rs 30,000; two self-occupied houses; pre-construction interest in 5 parts; co-owners; deemed owner; arrears of rent with 30%; no interest allowed for non-resident lender without TDS | Confirmed | Income-tax Act 2025, ss.21 to 25 | Engine applies Rs 2 lakh to every self-occupied house, ignoring the 5-year and certificate conditions. |
| Capital gains: holding period 12 months (listed shares, UTI units, equity funds, zero-coupon bonds) or 24 months; inherited cost and holding period; non-resident currency rule; FIFO for securities; asset to a firm valued at book value | Confirmed | Income-tax Act 2025, ss.2(101), 67, 72, 73 | Part A rules CG-05 to CG-08 and CG-28 match. |
| 80D: Rs 25,000 / Rs 50,000; preventive check-up Rs 5,000; medical expenses for seniors Rs 50,000 only if no premium paid; total cap Rs 50,000 each for self and parents; HUF Rs 25,000 / Rs 50,000 | Confirmed | Income-tax Act 2025, s.126 area | Senior means a resident (s.2(100)), so a non-resident aged 60+ gets Rs 25,000. The engine ignores this: a third place where residence is missing. |
| 80C Rs 1.5 lakh; employer pension 14% (new regime) / 10% / 14% Government; own pension Rs 50,000; interest on deposits Rs 10,000 savings (individual or HUF) / Rs 50,000 any deposit (resident senior) | Confirmed | Income-tax Act 2025, ss.123, 124, 153 | 80TTA is open to HUFs too; the engine handles individuals only. |
| Brought-forward house property and business loss: eight tax years | Confirmed | Income-tax Act 2025 (loss carry-forward provisions) | Matches BFL-02 and BFL-03. |
| Fees: Rs 200 a day for late TDS statements, capped at the tax; late return Rs 1,000 up to Rs 5 lakh / Rs 5,000; new fee for a return filed more than nine months after the tax year; new fee Rs 75,000 / Rs 1.5 lakh for not getting accounts audited | Confirmed, new rules | Income-tax Act 2025, ss.427, 428 (as substituted by Finance Act 2026) | The audit-default fee and the nine-month fee are not in the catalogue yet; to add. |
| Firm: transfer of an asset to the firm valued at the book value; distribution by a firm to a partner taxed by a formula (money received + market value of assets - partner's capital balance) | Corrected | Income-tax Act 2025, s.67(9), 67(10) | FRM-11 matches. FRM-12 wording is wrong (it says market value less cost). To fix. |
| Finance Act 2026 changes for tax year 2026-27 that touch catalogue rules | Fixed in catalogue | Income-tax Act 2025 as amended by Finance Act 2026 (footnotes) | MAT rate 15% becomes 14% (CMP-07). Tax on unexplained income (OS-08) falls from 60% to 30%; the 25% surcharge on it stays. TCS rates change (alcohol, tendu leaves, scrap and others move to 2%). Add: fee for not getting accounts audited (Rs 75,000 / Rs 1.5 lakh) and for a return filed after nine months. Individual slabs, rebate, standard deduction and capital gains rates are unchanged. |
| Non-resident special rates: dividend 20%, interest 20%, royalty 20%, fees for technical services 20% (s.115A); investment income 20% and long-term gains on specified assets 12.5% (s.115E); GDR and bond interest 10%; FPI short-term gains 30% / 20% and long-term 12.5% | Confirmed | Income-tax Act 2025, ss.206 onwards (non-resident chapter) | Settles the earlier 10% versus 12.5% disagreement for 115E gains: 12.5%. |
| TDS and TCS table for tax year 2026-27: 194Q 0.1% above Rs 50 lakh; e-commerce 0.1%; VDA 1%; perquisites 10% above Rs 20,000; dividend 10%; life insurance 2% above Rs 1 lakh; rent 2% above Rs 50,000 | Confirmed | Income-tax Act 2025, s.393 | 194O, 194Q, 194R and 194S rates are now confirmed for the new Act. Not yet checked: the 194T partner rule, and the 2025-26 rates under the 1961 Act. |
| Company options: 25% for manufacturing companies set up on or after 1 March 2016; 22% option; 15% option (set up from 1 October 2019, began by 31 March 2024) | Confirmed, one option missing | Income-tax Act 2025, ss.199 to 201 | The 25% option (old s.115BA) is not in the catalogue. To add. |
| Loss set-off and carry-forward: same-head set-off; house property loss Rs 2 lakh against other heads, then eight years against house property only; business loss not against salary, eight years against business; speculation loss four years against speculation only; race-horse loss four years; specified-business loss no limit; short-term capital loss against any gain, long-term only against long-term, eight years; capital loss never against other heads; firm loses a retiring partner's share; closely held company 51% voting test | Confirmed | Income-tax Act 2025, ss.108 to 115, 119 | CYL-01 to CYL-06, BFL-01 to BFL-07, BFL-11, CGS-01, CGS-02, CGS-04, FRM-14 and CMP-14 match. |
| Capital gains exemptions: house (two houses once if gain up to Rs 2 crore; Rs 10 crore cap), agricultural land, industrial land, 54EC bonds (land or building only, six months, Rs 50 lakh), 54F (one house, ownership test, Rs 10 crore), three-year lock-in, deposit scheme | Confirmed | Income-tax Act 2025, ss.82 to 86 | CGX-01 to CGX-05, CGX-08, CGX-09 match. |
| Other 80-series deductions: 80DD Rs 75,000 / 1.25 lakh and 80DDB Rs 40,000 / 1 lakh (residents only); 80E eight years; 80EE Rs 50,000 (loan sanctioned 2016-17); 80EEA Rs 1.5 lakh (2019-22, stamp value Rs 45 lakh); 80EEB Rs 1.5 lakh (2019-23); 80GG lower of Rs 5,000 a month and 25% of total income | Confirmed | Income-tax Act 2025, ss.127 to 134 | Residence conditions (80DD, 80DDB residents only) should be added to the catalogue rules. |
| Presumptive income: 44AD 6% / 8% (banking or online mode by the due date) with Rs 2 crore or Rs 3 crore (cash up to 5%); 44ADA 50%, Rs 50 lakh or Rs 75 lakh; 44AE up to ten vehicles, Rs 1,000 a ton a month (heavy) or Rs 7,500 a vehicle a month; non-resident shipping 7.5%, aircraft 5%, and a new 20% for cruise ships | Confirmed | Income-tax Act 2025, ss.58, 61 | PRE-02, PRE-03, PRE-06, PRE-07 and NRX-09 match. The cruise-ship 20% case is not in the catalogue. |
