# ITR-3 and ITR-4 scenarios

ITR-3 is for individuals and Hindu undivided families with a business, a profession or a share in a firm. ITR-4 is the short form for small
residents taxed on a presumed profit; firms (not LLPs) can use it too. Both are built for 2025-26 (AY 2026-27, Act of 1961) and 2026-27 (Act of 2025).

The list is taken from the Act, the Rules, the CBDT schemas (`ITR-3_2026_Main_V1.1`, `ITR-4_2026_Main_V1.1`) and the CBDT validation rules (VR): all 1,029
for ITR-3 and 399 for ITR-4 were read. Section numbers below are those of the 1961 Act; `prosperr/sections.py` holds those of 2025.

## How it was checked

| Check | What it covers | Where |
|---|---|---|
| Worked out by hand from the Act | Every scenario below | `tests/test_itr4.py`, `test_itr3.py`, `test_itr3_units.py` |
| A second calculator, written apart from the engine | Losses across businesses, heads and years, in both regimes and years, on random invented people | `tests/test_itr3_second_calculator.py` |
| The department's offline app (v1.2.5), 2025-26 | From what is typed to net tax, then interest and the late fee, on random invented people, families, firms and non-residents | `tests/test_offline_utility_itr3.py`, `tests/test_offline_utility_business.py` |
| A second calculator for ITR-4, both years | Presumed profit, income, tax and interest u/s 234A to 234C on random invented people | `tests/test_itr4_second_calculator.py` |
| Rule checker: a reader that sees only the law | 27 rules in each year | `rule_checker/results/` |
| Winman | One real ITR-3 client, new regime with an F&O loss: income, tax and loss carried forward are the same | not in the repository |

Where the engine and the app differ, and why, is in `rule_checker/results/2025-26/FINDINGS.md`. The app covers 2025-26 only: its utility for 2026-27 is not out yet. One real client is not enough proof for the rarer rules.

What cannot be compared with the app, because it is typed in as a final figure there too: additional depreciation, the gain u/s 50, the amounts not
allowed under each section, and the profit of each unit. Those rest on the hand-worked tests and the rule checker.

## A. ITR-4

| # | Scenario | Law |
|---|---|---|
| 1 | Small business: 6% of money through a bank, 8% of the rest; limit of Rs 2 crore, or Rs 3 crore with little cash | s.44AD |
| 2 | Profession: half of the receipts; limit of Rs 50 lakh, or Rs 75 lakh with little cash | s.44ADA |
| 3 | Goods carriages: by weight and month, up to ten at a time | s.44AE |
| 4 | A firm's interest and pay to partners, off goods carriage income only | s.40(b), 44AE(3) |
| 5 | Firms: 30% from the first rupee, no choice of regime, only donations as deductions | FA 2026, VR 230, 235 |
| 6 | Who cannot use the form: income above Rs 50 lakh, directors, other gains, losses, foreign assets, tax deducted in another person's name, agents, commission, royalty or unit deductions | Rule 12(1)(ca), s.44AD(4), (6); Rule 164(6) of 2026 |
| 7 | Salary, up to two houses, other income and share gains up to Rs 1.25 lakh beside the business | as ITR-1 |
| 8 | Advance tax in one instalment by 15 March, seniors included | s.211(1)(b), 207(2) |

## B. ITR-3: profit of a business

| # | Scenario | Law |
|---|---|---|
| 9 | Profit from the books, or without books; several businesses; F&O; intraday trading as speculation | s.28, 29, 43(5) |
| 10 | Income in the books that belongs to another head or is exempt | s.10(2A), 56, VR 281 |
| 11 | Expenses not allowed: personal, capital, fines, cash, no TDS, relatives, provisions, own funds | s.36, 37, 40, 40A |
| 12 | Dues allowed only when paid; 45 days for micro and small suppliers | s.43B |
| 13 | Employees' share of provident fund: by the fund's date in 2025-26, by the due date of the return in 2026-27 | s.36(1)(va); s.29(1)(e) of 2025 |
| 14 | Costs of exempt income | s.14A, Rule 8D |
| 15 | Loans given up, bad debts recovered, benefits, non-compete money, arm's length price | s.28, 41, 92 |
| 16 | Flats held as stock and sold below stamp value | s.43CA |
| 17 | Research, preliminary expenses, voluntary retirement, minerals, tea and site restoration accounts | s.33AB, 33ABA, 35 to 35E |
| 18 | Specified businesses: the whole capital cost at once | s.35AD |
| 19 | Tea, coffee and rubber: part business, part farm income | Rules 7A, 7B, 8 |
| 20 | Business closed earlier | s.41(5), 176 |

## C. Depreciation

| # | Scenario | Law |
|---|---|---|
| 21 | Blocks: additions, sales, less than 180 days, private use, cash cost | s.32, 43(1), 43(6) |
| 22 | Additional depreciation, and the other half next year; 45% block held to 40% in the new regime | s.32(1)(iia), Rule 5 |
| 23 | Block sold out or below zero: short-term gain or loss, stamp value for buildings | s.50, 50C |
| 24 | Power companies' straight-line rates, and loss or gain on sale | s.32(1)(i), (iii), 41(2) |

## D. Losses

| # | Scenario | Law |
|---|---|---|
| 25 | Business loss against other heads but never salary; speculation and specified losses only against their own kind | s.71, 73, 73A |
| 26 | Earlier losses: 8 years, speculation 4, specified and depreciation without limit; late returns | s.32(2), 72, 73, 80 |
| 27 | Parts of old losses that the new regime ends | s.115BAC(2) |
| 28 | From April 2026 no loss against presumed income | s.58(4) of 2025 |

## E. Partners, families and non-residents

| # | Scenario | Law |
|---|---|---|
| 29 | Partner: exempt share, taxed interest and pay, and the firm's audit date | s.10(2A), 28(v), 139(1) |
| 30 | Member of an association: relief at the average rate | s.67A, 86, 110 |
| 31 | Spouse's business run on the taxpayer's money; Goa couples | s.5A, 64 |
| 32 | Non-residents: ships, cruise ships, aircraft, oil services, electronics; head office costs | s.44B to 44BBD, 44C |

## F. Deductions and minimum tax

| # | Scenario | Law |
|---|---|---|
| 33 | Power, food, housing, north-east, waste, zone developers, financial centre units; return and report on time | s.80-IA to 80-IE, 80JJA, 80LA, 80AC |
| 34 | Special economic zone exporters | s.10AA |
| 35 | New employees: 30% for three years, in both regimes | s.80JJAA |
| 36 | Minimum tax 18.5% (9% for financial centre units) and its credit | s.115JC, 115JD |

## G. Regime, audit, dates and interest

| # | Scenario | Law |
|---|---|---|
| 37 | Old regime by Form 10-IEA, which goes on until withdrawn, once; in the return itself from April 2026 | s.115BAC(6); s.202(4) of 2025 |
| 38 | Audit by turnover, cash share, low profit after leaving presumptive tax, and other laws | s.44AB, 44AD(5) |
| 39 | Due dates: 31 July, 31 August, 21 November (Circular 07/2026) and 30 November | s.139(1) |
| 40 | Late interest and fee from the right date; first-ever business income; one instalment | s.234A to 234F |
| 41 | Tax on money kept abroad after a transfer price adjustment, paid apart from the return's tax | s.92CE(2A) |
| 42 | Revised, notice, condoned and updated returns with a business | s.139(5), (8A), 142, 148 |

## H. Assets of a business

| # | Scenario | Law |
|---|---|---|
| 43 | An asset turned into stock: the gain up to that day, taxed when the stock is sold | s.45(2) |
| 44 | Land or building of an industrial undertaking taken by law, and another one bought | s.54D |
| 45 | An industrial undertaking moved out of a city, or to a special economic zone | s.54G, 54GA |
| 46 | A builder's finished house that is unsold and not let: no annual value for two years | s.23(5) |

| 47 | An asset put into a firm by a partner: the price is the amount in the firm's books | s.45(3) |

Tests: `tests/test_business_assets.py`; no. 47 in `tests/test_worked_out_facts.py`.

## I. Worked out from facts, in all four forms

| # | Scenario | Law |
|---|---|---|
| 48 | Gratuity, leave encashment, commuted pension, retrenchment and voluntary retirement: the exempt part, from what was received | s.10(10) to 10(10C); s.19(1) of 2025 |
| 49 | Employers' contributions above Rs 7.5 lakh to provident fund, NPS and superannuation, with the income on the excess | s.17(2)(vii), (viia), Rule 3B; Rule 16 of 2026 |
| 50 | Relief for arrears, gratuity, compensation and commuted pension. The tax of the earlier years is entered | s.89, Rule 21A; s.157, Rule 73 of 2026 |
| 51 | Rent below what the house could fetch, and a house that stood empty | s.23(1) |
| 52 | Interest from before the house was ready: a fifth in each of five years | s.24(b) |
| 53 | Buy-back from a promoter from April 2026: extra tax of 10% or 17.5% (ITR-2 and ITR-3). A tax treaty's rate is compared with both taxes together, and a Goa couple's gain is halved first | s.69(2), 159(4), 10 of 2025 |

Tests: `tests/test_worked_out_facts.py`, by hand. Nos. 48 to 53 have not been through the department's app, the second calculators or the rule checker yet.
The formulas of the Payment of Gratuity Act, 1972 (15 days of 26) and of s.25F of the Industrial Disputes Act are from general knowledge: neither Act is in `reference/`.

## Points a tax professional should confirm

- **Zone exporters in the new regime of 2026-27.** The Finance Act 2026 took s.144 out of the list of barred deductions, so it is allowed, with a warning.
- **Withdrawing the old regime.** The Act gives no last date for it, so a late withdrawal is accepted, with a warning.
- **Low profit from April 2026.** s.58(3) asks for an audit only if total income is above the exemption. The table in s.63(1) names no such limit. The engine
  follows s.58(3), with a warning.
- **Depreciation against other income from April 2026.** s.33(11) allows it "to the extent of the available profits and gains". The rule checker read this as
  business profit only. The engine still sets it off against rent, interest and gains, as under the 1961 Act, with a warning.
- **Audit when books show a high profit.** With turnover up to Rs 2 crore, no audit is needed if the profit is declared under s.44AD. The engine asks for one
  when the profit comes from the books, and says that presumptive tax would avoid it.
- **Zone units begun in 2020-21.** The Act stops at 31 March 2020; the relief law of 2020 gave a year more to units approved by then. That law is not in
  `reference/`. The deduction is allowed, with a warning to check the letter of approval.
- **An asset turned into stock before 23 July 2024.** This year's rates are used, with a warning.
- **Which business profit an old loss uses first.** The engine uses ordinary, then specified, then speculation profit.

- **Extra tax of a promoter.** The Act does not say how losses, the Rs 1.25 lakh or an unused basic exemption reduce the gain it is on. The engine takes off losses only, with a warning.

## Exempt income: leave it out

The engine cannot see income that was left out, and does not ask about these. They are exempt for the persons named (s.10; Schedules II to IV of 2025):

- a share from a Hindu undivided family, scholarships, awards the government approves, money for a disaster, gallantry pensions, and a family pension of the armed forces after a death in service
- income of members of Scheduled Tribes in the areas named, and of Sikkimese
- public provident fund, Sukanya Samriddhi, tax-free bonds, and a non-resident's NRE interest
- diplomats, foreign technicians, crew and others in Schedule IV
- from April 2026: disability pension of the armed forces, interest on motor accident compensation, awards under the land acquisition Act of 2013, and plots under the Andhra Pradesh capital land pooling

## Left to the user

- Whether an expense is personal, capital or above market value; the arm's length price; and the profit of each unit as if it stood alone.
- Figures taken as final, not worked out, in all four forms: the value of perquisites such as a car, a house or a cheap loan (the employer works
  it out for Form 16), leave travel and other exempt allowances, and the taxable interest of a provident fund.
- Not produced: the GST schedule of ITR-3 and the audit reports.
- The app shows ITR-3 and ITR-4 and makes their computation sheet, and for 2025-26 their return file. It asks the user for the business figures: it does not read them from documents. The README lists what the return file refuses.
