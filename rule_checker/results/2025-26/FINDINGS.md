# What the differences mean

`REPORT.md` lists every case. This page looks at the rules where the law-reading agent and our engine differ, with the passages read again by hand on 28 Dec 2026.
The engine follows the Act on all of these but row 7, decided on 28 Dec 2026. The portal still works out its own figures, so when its total is
another by more than Rs 10 the result says what the portal will show and why (`prosperr/act_differences.py`). `prosperr/basis.py` runs the same
code as on the portal, for that warning and for the tests against the department's utilities.

## Where the Act and the portal differ

| # | Point | The Act, and our engine | The portal | Effect |
|---|---|---|---|---|
| 1 | **Rs 12 lakh rebate limit, new regime, with gains, winnings or unexplained money** | s.87A counts *total income*. ITR-2 validation rule 484 says the same | Counts only income taxed at slab rates (`TotalIncome.INCD_New`). ITR-1 rule 191 leaves out long-term gains too | Interest of Rs 12 lakh and a gold gain of Rs 1 lakh: tax before cess is Rs 72,500, on the portal Rs 12,500. Interest of Rs 11.5 lakh and a tax-free share gain of Rs 1 lakh: Rs 50,000, on the portal nil |
| 2 | **Earlier minimum tax credit, old regime** | s.115JD(5) allows it only up to normal tax less minimum tax (18.5%), and s.115JEE(3) applies that even to someone who claims nothing now | No minimum tax without a royalty claim or up to Rs 20 lakh, so all the normal tax can be covered | Income of Rs 30 lakh, credit of Rs 5 lakh: Rs 1,63,800 is used, on the portal Rs 5,00,000 |
| 3 | **Family pension, new regime** | s.57(iia) gives Rs 25,000 only under *clause (ii)* of s.115BAC(1A). This year falls under clause (iii), so by the words it is Rs 15,000. s.16(ia) was corrected for this, s.57(iia) was not: it looks like a drafting slip | Rs 25,000 (ITR-1 rule 214) | Up to Rs 10,000 less deduction |
| 4 | **Interest for late instalments (s.234C) on a gain late in the year** | The relief needs the tax on the gain to be paid in the remaining instalments or by 31 March. Payments made after the gain arose count for it, as the Act does not say which tax a payment is for | The gain counts from the next instalment, paid or not (offline utility v1.2.5) | Rs 10,504, on the portal Rs 2,080, on a gain of Rs 10 lakh |
| 4c | **s.234C on a crypto gain late in the year** | A capital gain like any other, so the relief of point 4 is for it too | The offline utility gives no relief by date for crypto (ITR-2 and ITR-3) | A few months' interest on the tax of the gain |
| 4a | **September instalment** | Due by 15 September 2025 | Counted until 20 September 2025. No official order for that date was found | 1% a month for 3 months on the shortfall |
| 4b | **Interest for a late return (s.234A) after a part payment** | Only advance tax, TDS and the listed credits reduce the tax it runs on. We also count tax paid by the due date | Tax paid after 31 July 2026 reduces it from the next month | Rs 10,400, on the portal Rs 2,080, on tax of Rs 2,08,000 paid on 15 August and filed on 28 December |
| 5 | **House or other-source loss against lottery winnings (s.115BB)** | s.70 and 71 do not forbid it, and s.58(4) bars only expenditure and allowances. Disputed. Not for online games (s.115BBJ taxes the net winnings whatever else the Act says), crypto or unexplained money | No place for it in the schedules | Less tax than on the portal. The return may not accept it |
| 6 | **Royalty deductions (80QQB, 80RRB) in a return of August 2026** | Late for royalty from other sources (due 31 July), which is all that ITR-2 can have. Royalty that is professional income has until 31 August, and needs ITR-3. No change was needed; the warning now says this | The same | None. The rule check still shows 2 cases, as the agent took the royalty as professional income |
| 7 | **ITR-1 with a share gain up to Rs 1.25 lakh** | Rule 12(1)(a) names only salary, house property and other sources. **Not followed:** the ITR-1 form, which is part of the same Rules, has a place for this gain. The result says that ITR-2 is right by both | Allowed (ITR-1 rule 217) | Form only, no tax |
| 8 | **Updated return when tax is nil before and after** | s.139(8A) does not forbid it, so it is allowed, with a warning | Not known. It may not accept one with no tax to pay | No tax |
| 9 | **Rounding of tax and cess** | s.288B rounds only the final amount and drops paise. Lines are shown in whole rupees, so they can add up to a rupee or two more or less | Every line is rounded to the rupee | Rs 10 |
| 10 | **Half of a shared rupee, Goa couples** | Paise are dropped at total income (s.288A) | Whole rupees | Rs 10 |

For point 1, the other reading has some support: s.111A, 112, 112A, 115BB and 115BBE work out the slab part of the tax *as if* total income were less the special-rate income. But s.87A itself names total income.

For point 4, on income that came before an instalment the engine works the surcharge out again, and the portal takes the rate of the whole year.
That can make our interest a little lower.

`final_amount` also has a case with paise in the income. The engine takes whole rupees only, so that case did not run.

## The law itself is unclear, but every case agrees

- Bonds u/s 54EC and residential status: see their notes in `REPORT.md`.
- Entertainment allowance below the limits; expected rent higher than the rent received; how slab tax is split between dividend and interest above Rs 2 crore.
- Section 234B in the month a payment is made: counted once.
- Moving from the new to the old regime in a revised return, by 31 July.
- Fee under s.234-I: read word by word it never applies, because "nine months from the end of the assessment year" comes after the last date for revising. The portal charges it from 1 January 2027, and so do we.
- Additional tax when answering a s.148 notice after 31 March 2030.

## Business rules (ITR-3 and ITR-4), checked on 30 Dec 2026

27 rules, 312 cases. No rule of ours was found wrong. 5 cases differ:

| Rule | Agent | Ours | Why |
|---|---|---|---|
| Pay of partners, 2 cases with a book profit of Rs 13,000 | Up to Rs 3,00,000 (s.40(b)(v)) | Rs 13,000 | The limit is the same. The engine meets it only on goods carriage income in ITR-4, which cannot show a loss, and it warns |
| Tax of a firm, 1 case | Rs 3,74,420 | Rs 3,74,430 | Rounding: point 9 above |
| Zone unit begun on 1 April 2020, 1 case | Nil, by the words of s.10AA | Allowed | The relief law of 2020 gave a year more. It is not in `reference/`, so the result warns |
| Business loss of 2017-18, 1 case | Nil | Not accepted as an input | The eight years are over, so both give nothing |

Rubber is marked unclear only because Rule 7A does not name sheets, which the question did.

## ITR-3 and ITR-4 beside the department's offline app (v1.2.5)

What the comparison found wrong in our engine, all corrected:

- Tax paid from 1 to 21 November, by the due date of a return with an audit, still bore s.234A interest.
- 80TTA was given to a firm, and to interest that losses had already used up. 80GG was given to a family.
- Some orders of loss set-off were dearer than the app's own.

What is left differs for these reasons:

| Point | The Act, and our engine | The app |
|---|---|---|
| Deductions on the profit of units (s.10AA, 80-IA to 80JJAA) when losses use up the business profit | Up to the total income: Explanation to s.10AA(1). For s.80-IA, the Supreme Court in CIT v Reliance Energy (2021): its text is not in `reference/`, so confirm before relying on it | Up to the business profit left after losses, without presumptive income |
| 80TTA of a non-resident | Allowed: s.80TTA names no residence | Refused in ITR-3, allowed in ITR-2 |
| 80TTA and 80TTB when losses or interest costs have used up the interest | Nothing: the gross total income must include the interest (s.80TTA(1), 80TTB(1)) | The same in ITR-3, but its ITR-2 gives the deduction. The result warns |
| s.234C with income u/s 44AD or 44ADA and other income | All advance tax is due once, by 15 March (s.211(1)(b)) | Four instalments for the tax on the other income |
| Rebate u/s 87A just above Rs 12 lakh with farm income above Rs 5,000 | Compared with the tax after the relief for farm income, as in the ITR-3 app | The ITR-2 app forgets that relief, so its rebate is too high |
| s.234B and 234C for a senior citizen whose only business result is a loss from speculation | Charged: a loss is income of the head too, so s.207(2) does not exempt | Not charged |
| Tax paid early in November, due date 21 November | Clears what was due on that day | Clears the fee and interest that arise after the 21st too: up to a few hundred rupees |
| Surcharge on minimum tax near its limits, ITR-3 | Marginal relief from the minimum tax at the limit, as in the ITR-2 app and by the formulas of the Excel ITR-3 | Marginal relief from a tax of zero, so too little surcharge |
| Minimum tax when the deductions on units are more than the income at slab rates | Only the part that reduced the income is added back (s.115JC(2)) | All of it is added back |
| Surcharge just above a limit, with interest at 9% u/s 194LC | Marginal relief from the whole tax at the limit | Its tax at the limit leaves this one kind of interest out, so too little surcharge. With interest at 4% or 5% it agrees with us |
| Limit of the first row, with 80QQB or 80RRB and s.44ADA | - | The app forgets to leave out income u/s 44ADA; the Excel ITR-3 does not |

The results give the portal's total and the reason for the first three rows. The other rows are slips of the
app or rare, and nobody can say what the portal itself will show: no warning is given.

## Not checked

- The lowest percentage that counts as a disability: it is in the Persons with Disabilities Act, 1995, which is not in `reference/`.
- Age on a 1 April birthday (Circular 28/2016): the text is missing from `reference/`.
- Two houses u/s 54 with a gain above Rs 2 crore: the Act gives no single figure. We allow nothing and say why.
- Tax put off on start-up shares, foreign retirement accounts, provident fund withdrawn early, exchange rates (Rule 115A), pass-through income, returns after a notice or with permission, and the marginal relief on surcharge when there is income at special rates.
- Figures the user enters as final, such as gratuity or section 89 relief.
