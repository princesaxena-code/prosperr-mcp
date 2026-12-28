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

## Not checked

- The lowest percentage that counts as a disability: it is in the Persons with Disabilities Act, 1995, which is not in `reference/`.
- Age on a 1 April birthday (Circular 28/2016): the text is missing from `reference/`.
- Two houses u/s 54 with a gain above Rs 2 crore: the Act gives no single figure. We allow nothing and say why.
- Tax put off on start-up shares, foreign retirement accounts, provident fund withdrawn early, exchange rates (Rule 115A), pass-through income, returns after a notice or with permission, and the marginal relief on surcharge when there is income at special rates.
- Figures the user enters as final, such as gratuity or section 89 relief.
