# Rule check

An agent read only the law and worked out what each rule should give. A script then ran the same cases through our engine. The agent is an AI too: a match is a second opinion, not a sign-off by a chartered accountant.

- **Rules:** 8 matches, 2 unclear
- **Cases:** 116 of 116 give the same result
- **Quotes:** 90 of 90 are really in the law's text
- **Planted mistakes:** 19 of 19 caught

| Rule | Form | Result | Cases | Same |
|---|---|---|---|---|
| Rebate for smaller incomes, new regime | ITR-1 | matches | 12 | 12 |
| Loan interest on a home lived in, old regime | ITR-1 | matches | 12 | 12 |
| Deduction for rent when there is no HRA | ITR-1 | matches | 11 | 11 |
| Income limit of ITR-1 | ITR-1 | matches | 9 | 9 |
| Fee for filing late | ITR-1 | matches | 12 | 12 |
| Tax on long-term gains on listed shares | ITR-2 | matches | 12 | 12 |
| Cost of shares bought long ago | ITR-2 | matches | 12 | 12 |
| Exemption for putting a land gain into bonds | ITR-2 | unclear | 12 | 12 |
| Surcharge on high incomes, new regime | ITR-2 | matches | 12 | 12 |
| Residential status | ITR-2 | unclear | 12 | 12 |

## Would it notice a mistake?

Each mistake was put into the engine for a moment. It is caught if a case that agreed no longer does.

| Rule | Mistake | Caught? |
|---|---|---|
| Rebate for smaller incomes, new regime | Limit of Rs 7 lakh, from the year before | yes |
| Rebate for smaller incomes, new regime | No relief just above the limit | yes |
| Loan interest on a home lived in, old regime | Repair loans get the full limit | yes |
| Loan interest on a home lived in, old regime | Limit of Rs 1.5 lakh, from before 2014 | yes |
| Deduction for rent when there is no HRA | Yearly limit, whatever the number of months (we really made this one) | yes |
| Deduction for rent when there is no HRA | Limit of Rs 2,000 a month, from before 2016 | yes |
| Income limit of ITR-1 | Tax-free share gains left out of the limit (we really made this one) | yes |
| Fee for filing late | The same fee for smaller incomes | yes |
| Fee for filing late | Due date a month late | yes |
| Tax on long-term gains on listed shares | Tax-free part of Rs 1 lakh, from before July 2024 | yes |
| Tax on long-term gains on listed shares | Rate of 10%, from before July 2024 | yes |
| Cost of shares bought long ago | Value of 2018 not limited to the sale price | yes |
| Cost of shares bought long ago | Used for shares bought after January 2018 too | yes |
| Exemption for putting a land gain into bonds | No limit on the bonds | yes |
| Exemption for putting a land gain into bonds | A year to buy the bonds | yes |
| Surcharge on high incomes, new regime | 37% above Rs 5 crore, as in the old regime | yes |
| Surcharge on high incomes, new regime | No marginal relief | yes |
| Residential status | 120 days for visitors never applied | yes |
| Residential status | Ten non-resident years needed instead of nine | yes |

## Rebate for smaller incomes, new regime (ITR-1): matches

**What the agent read in the law:** Tax is worked out on the section 115BAC(1A)(iii) slabs for assessment year 2026-27: nil to 4,00,000; 5% to 8,00,000; 10% to 12,00,000; 15% to 16,00,000; 20% to 20,00,000; 25% to 24,00,000; 30% above. A resident individual then gets the section 87A deduction. If total income is not above 12,00,000, the deduction is the whole tax, up to 60,000 (the tax at 12,00,000 is exactly 60,000, so nothing is left). If total income is above 12,00,000 and the tax is more than the excess of income over 12,00,000, the deduction is tax minus that excess, so the tax left equals the excess. Once the tax is not more than the excess (from 12,70,590), there is no rebate. The rebate cannot exceed the tax at the section 115BAC(1A) rates, which does not bite when all income is taxed at those rates. No surcharge arises up to 50 lakh.

**The source we noted:** s.115BAC(1A)(iii) and (2); s.87A as amended by FA 2025; s.80CCD(2); VR 191, 214, 215, 216

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "(a) does not exceed 2[twelve] hundred thousand rupees, the assessee shall be entitled to a deduction from the amount of income-tax (as computed before"
- `law/income_tax_act_1961.txt`: "hundred per cent of such income-tax or an amount of 3[sixty] thousand rupees, whichever is less;"
- `law/income_tax_act_1961.txt`: "(b) exceeds 2[twelve] hundred thousand rupees and the income-tax payable on such total income exceeds the amount by which the total income is in"
- `law/income_tax_act_1961.txt`: "income is in excess of the amount by which the total income exceeds 4[twelve] hundred thousand rupees:"
- `law/income_tax_act_1961.txt`: "2. Sub. for "seven" by Act No. 7 of 2025, w.e.f. 1-4-2026."
- `law/income_tax_act_1961.txt`: "[(iii) for any previous year relevant to the assessment year beginning on or after the 1st April, 2026, shall be computed at the rate of tax given in the"
- `law/finance_act_2025.txt`: "Upto Rs. 4,00,000 Nil"
- `law/finance_act_2025.txt`: "From Rs. 4,00,001 to Rs. 8,00,000 5 per cent."
- `law/finance_act_2025.txt`: "From Rs. 8,00,001 to Rs. 12,00,000 10 per cent."
- `law/finance_act_2025.txt`: "From Rs. 12,00,001 to Rs. 16,00,000 15 per cent."
- `law/finance_act_2025.txt`: "From Rs. 16,00,001 to Rs. 20,00,000 20 per cent."
- `law/income_tax_act_1961.txt`: "From Rs. 20,00,001 to Rs. 24,00,000 25 per cent"
- `law/income_tax_act_1961.txt`: "Above Rs. 24,00,000 30 per cent."

| total income | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|
| 400,000 | 0 | 0 | yes | Within the nil slab. |
| 750,000 | 0 | 0 | yes | Tax 5% of 3,50,000 = 17,500, all rebated. Last year's 7,00,000 limit would leave tax. |
| 1,199,990 | 0 | 0 | yes | Tax 20,000 + 39,999 = 59,999, all rebated. |
| 1,200,000 | 0 | 0 | yes | Tax 20,000 + 40,000 = 60,000; rebate is the full 60,000. |
| 1,200,010 | 10 | 10 | yes | Tax 60,001.50 is more than the excess of 10, so the tax left is 10. |
| 1,250,000 | 50,000 | 50,000 | yes | Tax 60,000 + 7,500 = 67,500; excess 50,000; rebate 17,500. |
| 1,270,580 | 70,580 | 70,580 | yes | Tax 60,000 + 10,587 = 70,587; excess 70,580; rebate 7. |
| 1,270,600 | 70,590 | 70,590 | yes | Tax 60,000 + 10,590 = 70,590, not above the excess of 70,600: no rebate. |
| 1,300,000 | 75,000 | 75,000 | yes | Tax 60,000 + 15,000 = 75,000, below the excess of 1,00,000: no rebate. |
| 1,600,000 | 120,000 | 120,000 | yes | 60,000 + 15% of 4,00,000 = 1,20,000; no rebate. |
| 2,400,000 | 300,000 | 300,000 | yes | 1,20,000 + 80,000 + 1,00,000 = 3,00,000; no rebate. |
| 5,000,000 | 1,080,000 | 1,080,000 | yes | 3,00,000 + 30% of 26,00,000 (7,80,000) = 10,80,000; not above 50 lakh, so no surcharge. |

**Notes from the agent**

- At 12,70,590 the tax is 70,588.50 against an excess of 70,590, so there is no rebate. No case uses it because the law in these passages does not say how to round a half rupee at this step.
- The ITR-1 validation rule 191 bars the rebate only when total income excluding LTCG is more than 12,70,590. At exactly 12,70,590 the Act already gives none. ITR-2 rule 484 states the 12,00,000 limit with marginal relief, as the Act does.

## Loan interest on a home lived in, old regime (ITR-1): matches

**What the agent read in the law:** Both houses are self-occupied, so section 23(2) and (4) give both a nil annual value. Interest is deductible under section 24(b) within limits. For self-occupied property the general limit is 30,000 in aggregate. The higher limit of 2,00,000 applies only where the property is acquired or constructed with a loan taken on or after 1 April 1999 and the work is completed within five years from the end of the year of borrowing. A repair loan never gets the higher limit. So purchase interest is allowed up to 2,00,000 and repair interest up to 30,000. The last proviso then limits the sum of the two to 2,00,000 for both houses together. Result: the lower of 2,00,000 and (purchase interest + the lower of repair interest and 30,000).

**The source we noted:** s.24, s.25A, s.71(3A); VR 43, 48

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "56[(2) The annual value of the property consisting of a house or any part thereof shall be taken as nil, if the owner occupies it for his own residence or"
- `law/income_tax_act_1961.txt`: "(a) the provisions of that sub-section shall apply only in respect of two of such houses, which the assessee may, at his option, specify in this behalf;"
- `law/income_tax_act_1961.txt`: "(b) where the property has been acquired, constructed, repaired, renewed or reconstructed with borrowed capital, the amount of any interest payable on"
- `law/income_tax_act_1961.txt`: "amount of deduction shall not exceed thirty thousand rupees :"
- `law/income_tax_act_1961.txt`: "Provided further that where the property referred to in the first proviso is acquired or constructed with capital borrowed on or after the 1st day of"
- `law/income_tax_act_1961.txt`: "April, 1999 and such acquisition or construction is completed within five years from the end of the financial year in which capital was borrowed, the"
- `law/income_tax_act_1961.txt`: "amount of deduction or, as the case may be, the aggregate of the amounts of deduction under this clause shall not exceed two lakh rupees."
- `law/income_tax_act_1961.txt`: "Provided also that the aggregate of the amounts of deduction under the first and second provisos shall not exceed two lakh rupees."

| interest purchase | interest repairs | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|
| 199,999 | 0 | 199,999 | 199,999 | yes | Below the 2,00,000 limit. |
| 200,000 | 0 | 200,000 | 200,000 | yes | Exactly at the limit. |
| 200,001 | 0 | 200,000 | 200,000 | yes | Limited to 2,00,000. |
| 0 | 29,999 | 29,999 | 29,999 | yes | Below the 30,000 repair limit. |
| 0 | 30,000 | 30,000 | 30,000 | yes | Exactly at the repair limit. |
| 0 | 30,001 | 30,000 | 30,000 | yes | Repair interest limited to 30,000. |
| 0 | 250,000 | 30,000 | 30,000 | yes | A repair loan never gets the 2,00,000 limit. |
| 100,000 | 50,000 | 130,000 | 130,000 | yes | 1,00,000 + 30,000 = 1,30,000, not 1,50,000. |
| 169,999 | 30,000 | 199,999 | 199,999 | yes | The sum is 1,99,999, just below the joint limit. |
| 170,000 | 30,000 | 200,000 | 200,000 | yes | The sum is exactly 2,00,000. |
| 170,001 | 30,000 | 200,000 | 200,000 | yes | The sum of 2,00,001 is limited to 2,00,000. |
| 250,000 | 50,000 | 200,000 | 200,000 | yes | 2,00,000 + 30,000 = 2,30,000, limited to 2,00,000 for both houses together, not 2,30,000. |

**Notes from the agent**

- The second proviso also needs the lender's certificate of the interest. The question does not mention it; the cases assume the person has it.
- Interest is taken as the current year's only, with no instalment of interest from before the purchase.
- The first proviso, read alone, could put both houses under one 30,000 limit. The second proviso replaces that for the purchase loan, and the last proviso adds the amounts under the two, so repair interest is allowed on top of purchase interest.
- The validation rules (ITR-1 rule 48, ITR-2 rule 72) only check the 2,00,000 limit. They do not check the 30,000 limit for repairs.

## Deduction for rent when there is no HRA (ITR-1): matches

**What the agent read in the law:** Section 80GG allows the rent paid above 10% of total income, to the extent it does not exceed the lower of 5,000 a month and 25% of total income. Total income here means total income before this deduction. The monthly limit is counted for the months for which rent was paid for the home lived in. Result: the lowest of (rent - 10% of income), 5,000 x months, and 25% of income, and never below nil. Rule 11B also requires a declaration in Form 10BA.

**The source we noted:** s.80C to 80U and s.16(ii); HRA: Rule 2A; VR 1-3, 5-7, 11-16, 57, 114, 115, 119, 121-124, 127-136, 186, 200, 201, 203, 204, 221

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "deducted any expenditure incurred by him in excess of ten per cent of his total income towards payment of rent (by whatever name called) in respect of any"
- `law/income_tax_act_1961.txt`: "exceed five thousand rupees per month or twenty-five per cent of his total income for the year, whichever is less, and subject to such other conditions or"
- `law/income_tax_act_1961.txt`: "twenty-five per cent, as the case may be, of the assessee's total income before allowing deduction for any expenditure under this section."
- `law/income_tax_rules_1962.txt`: "unfurnished accommodation occupied by him for the purposes of his own residence shall be allowed subject to the condition that the assessee files the"

| rent paid | months | income | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|---|
| 119,000 | 12 | 600,000 | 59,000 | 59,000 | yes | 1,19,000 - 60,000 = 59,000; limits 60,000 and 1,50,000. |
| 120,000 | 12 | 600,000 | 60,000 | 60,000 | yes | 1,20,000 - 60,000 = 60,000, exactly the 12-month limit. |
| 121,000 | 12 | 600,000 | 60,000 | 60,000 | yes | Excess 61,000, limited to 60,000. |
| 120,000 | 12 | 239,000 | 59,750 | 59,750 | yes | Excess 96,100; 60,000; 25% = 59,750, the lowest. |
| 120,000 | 12 | 240,000 | 60,000 | 60,000 | yes | Excess 96,000; 60,000; 25% = 60,000. |
| 96,000 | 12 | 200,000 | 50,000 | 50,000 | yes | Excess 76,000; 60,000; 25% = 50,000, the lowest. |
| 90,000 | 6 | 500,000 | 30,000 | 30,000 | yes | Excess 40,000; 5,000 x 6 = 30,000, the lowest; 25% = 1,25,000. A flat 60,000 would give 40,000. |
| 40,000 | 1 | 300,000 | 5,000 | 5,000 | yes | Excess 10,000; 5,000 x 1 = 5,000, the lowest; 25% = 75,000. |
| 49,000 | 12 | 500,000 | 0 | 0 | yes | Rent is below 10% of income (50,000). |
| 50,000 | 12 | 500,000 | 0 | 0 | yes | Rent equals 10% of income, so there is no excess. |
| 50,100 | 12 | 500,000 | 100 | 100 | yes | Excess 100, the lowest. |

**Notes from the agent**

- The Act says 'five thousand rupees per month' without saying which months count. I read it as the months for which rent was paid for the home lived in, because the limit applies to that rent. A flat 60,000 a year would change the two cases with fewer than 12 months, but it ignores the words 'per month', so I did not treat it as a real second reading.
- ITR-1 validation rule 114 gives the limit as 60,000 or 25% of total income, whichever is less. That is the 12-month figure, and it leaves out both the month count and the rent above 10% of income.
- ITR-1 validation rule 114 takes total income excluding LTCG. The question gives one income figure, so the cases do not test this.

## Income limit of ITR-1 (ITR-1): matches

**What the agent read in the law:** Rule 12(1)(a) puts a resident individual in ITR-1, but its proviso (IV) shuts out a person whose total income exceeds fifty lakh rupees. Total income is all income computed under the Act. A gain within section 112A is part of it: section 112A(2) only leaves the first 1,25,000 of the gain untaxed and does not take it out of total income. So ITR-1 is allowed on the income limit if interest plus the gain is not more than 50,00,000. Exactly 50,00,000 is allowed.

**The source we noted:** Rule 12(1)(a) proviso (IV), with s.112A(1): total income includes tax-free LTCG. VR 117 leaves it out

**Passages it relied on**

- `law/income_tax_rules_1962.txt`: "[(IV) has total income, exceeding fifty lakh rupees;"
- `law/income_tax_rules_1962.txt`: "Provided that the provisions of this clause shall not apply to a person who,—"
- `law/income_tax_act_1961.txt`: "(45) "total income" means the total amount of income referred to in section 5, computed in the manner laid down in this Act ;"
- `law/income_tax_act_1961.txt`: "(i) the total income includes any income chargeable under the head "Capital gains";"
- `law/income_tax_act_1961.txt`: "[(i) the amount of income-tax calculated on such long-term capital gains exceeding one lakh twenty-five thousand rupees––"
- `law/income_tax_act_1961.txt`: "(ii) the amount of income-tax payable on the total income as reduced by the amount of long-term capital gains referred to in sub-section (1) as if the"

| other income | gain 112a | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|
| 4,999,990 | 0 | yes | yes | yes | Total 49,99,990, below 50,00,000. |
| 5,000,000 | 0 | yes | yes | yes | Total exactly 50,00,000, which does not exceed the limit. |
| 5,000,010 | 0 | no | no | yes | Total 50,00,010 exceeds 50,00,000. |
| 4,874,990 | 125,000 | yes | yes | yes | Total 49,99,990. |
| 4,875,000 | 125,000 | yes | yes | yes | Total exactly 50,00,000. |
| 4,875,010 | 125,000 | no | no | yes | Total 50,00,010 with the gain, though interest alone is below 50,00,000. |
| 5,000,000 | 10 | no | no | yes | Total 50,00,010. Leaving the gain out would wrongly allow ITR-1. |
| 4,950,000 | 100,000 | no | no | yes | Total 50,50,000. |
| 1,000,000 | 125,000 | yes | yes | yes | Total 11,25,000. |

**Notes from the agent**

- The CBDT's ITR-1 validation rule 117 differs: 'Total income excluding LTCG C3 (a)(iii) should not be greater than Rs 50 lakhs.' It leaves the section 112A gain out, so the portal's check would pass the three cases where only the gain takes the total above 50,00,000. The cases follow the Rules, as instructed.
- Rule 12(1)(a) as given in the folder lists salaries or family pension, house property and other sources. It does not mention a section 112A gain at all, though the validation rules provide for one in ITR-1. The question says nothing else rules out ITR-1, so I tested only the income limit. The notified ITR-1 form is not in the folder, so I could not check its heading.

## Fee for filing late (ITR-1): matches

**What the agent read in the law:** Section 234F charges a fee only to a person required to furnish a return under section 139 who does not do so by the due date in section 139(1). On these facts a return is required only if total income exceeds the amount not chargeable to tax, which is 4,00,000 under section 115BAC(1A) for assessment year 2026-27. The due date is 31 July 2026 (any other assessee: no business, no audit). A return filed on or before that date, or with total income up to 4,00,000, carries no fee. A later return carries 5,000, but only 1,000 if total income does not exceed 5,00,000. The section 87A rebate does not matter, because the test is income and not tax.

**The source we noted:** s.234F; who must file: s.139(1) and its seventh proviso

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "234F. (1) Without prejudice to the provisions of this Act, where a person required to furnish a return of income under section 139, fails to do so within the time"
- `law/income_tax_act_1961.txt`: "prescribed in sub-section (1) of the said section, he shall pay, by way of a fee, a sum of five thousand rupees :"
- `law/income_tax_act_1961.txt`: "Provided that if the total income of the person does not exceed five lakh rupees, the fee payable under this section shall not exceed one thousand rupees."
- `law/income_tax_act_1961.txt`: "Act during the previous year exceeded the maximum amount which is not chargeable to income-tax,"
- `law/finance_act_2026.txt`: "Any other assessee. 31st July.’;"
- `law/finance_act_2025.txt`: "Upto Rs. 4,00,000 Nil"
- `law/income_tax_act_1961.txt`: "before three months prior to the end of the relevant assessment year or before the completion of the assessment, whichever is earlier."

| filed on | total income | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|
| 2026-06-01 | 5,000,000 | 0 | 0 | yes | Filed before 31 July 2026. |
| 2026-07-31 | 600,000 | 0 | 0 | yes | Filed on the due date. |
| 2026-08-01 | 600,000 | 5,000 | 5,000 | yes | One day late, income above 5,00,000. |
| 2026-08-01 | 500,000 | 1,000 | 1,000 | yes | Late; income does not exceed 5,00,000. |
| 2026-08-01 | 500,010 | 5,000 | 5,000 | yes | Late; income exceeds 5,00,000. |
| 2026-08-01 | 400,000 | 0 | 0 | yes | Income does not exceed 4,00,000, so no return is required and no fee arises. |
| 2026-08-01 | 400,010 | 1,000 | 1,000 | yes | Income exceeds 4,00,000, so a return is required; not above 5,00,000. |
| 2026-09-15 | 300,000 | 0 | 0 | yes | Below 4,00,000. The old regime's 2,50,000 limit would wrongly charge 1,000. |
| 2026-08-31 | 800,000 | 5,000 | 5,000 | yes | 31 August is the due date only for those with business income or partners of firms. |
| 2026-10-01 | 1,000,000 | 5,000 | 5,000 | yes | The rebate brings the tax to nil, but a return is still required and is late. |
| 2026-12-31 | 450,000 | 1,000 | 1,000 | yes | Late, last day of the range; income between 4,00,000 and 5,00,000. |
| 2026-12-31 | 1,250,000 | 5,000 | 5,000 | yes | Late; there is no higher fee for later months. |

**Notes from the agent**

- The due date is the one in the Act. The folder has no CBDT order, so I could not check whether the date was extended for this year. An extension would change the results for the days it covers.
- The proviso to section 139(1) that looks at income before Chapter VI-A deductions and some exemptions could require a return at a total income of 4,00,000 or less. The question rules that out by saying no other condition applies.
- The validation rules I searched for section 234F only add the fee into the totals. They do not state its amount or conditions.

## Tax on long-term gains on listed shares (ITR-2): matches

**What the agent read in the law:** Section 112A applies: long-term gain on listed equity shares with securities transaction tax paid. For a transfer on or after 23 July 2024 the tax is 12.5% of the gain above Rs 1,25,000. A resident individual whose other total income is below the maximum amount not chargeable to tax first reduces the gain by that shortfall, and the Rs 1,25,000 limit is then applied to what is left. For AY 2026-27 under section 115BAC(1A) the amount not chargeable is Rs 4,00,000. So tax = 12.5% x max(0, gain - max(0, 4,00,000 - other income) - 1,25,000). The section 87A rebate never reduces this tax: section 112A(6) gives the rebate only from the tax on the total income as reduced by the tax on these gains.

**The source we noted:** s.111A, 112, 112A, 115A, 115AC, 115ACA, 115AD, 115BB, 115BBA, 115BBE, 115BBF, 115BBG, 115BBH, 115BBJ, 115E; surcharge: FA 2026 s.2(4) table

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "[(i) the amount of income-tax calculated on such long-term capital gains exceeding one lakh twenty-five thousand rupees––"
- `law/income_tax_act_1961.txt`: "(b) on long-term capital gains, at the rate of twelve and one-half per cent for any transfer which takes place on or after the 23rd day of July,"
- `law/income_tax_act_1961.txt`: "Provided that in the case of an individual or a Hindu undivided family, being a resident, where the total income as reduced by such long-term capital gains"
- `law/income_tax_act_1961.txt`: "is below the maximum amount which is not chargeable to income-tax, then, the long-term capital gains, for the purposes of clause (i), shall be reduced by"
- `law/income_tax_act_1961.txt`: "the amount by which the total income as so reduced falls short of the maximum amount which is not chargeable to income-tax."
- `law/income_tax_act_1961.txt`: "[(iii) for any previous year relevant to the assessment year beginning on or after the 1st April, 2026, shall be computed at the rate of tax given in the"
- `law/finance_act_2026.txt`: "4. Assessee whose income is chargeable to tax Rs. 4,00,000."
- `law/income_tax_act_1961.txt`: "(6) Where the total income of an assessee includes any long-term capital gains referred to in sub-section (1), the rebate under section 87A shall be allowed"
- `law/income_tax_act_1961.txt`: "from the income-tax on the total income as reduced by tax payable on such capital gains."

| other income | gain | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|
| 1,000,000 | 124,920 | 0 | 0 | yes | No shortfall. The gain is just below 1,25,000. |
| 1,000,000 | 125,000 | 0 | 0 | yes | The gain is exactly 1,25,000, so nothing exceeds the limit. |
| 1,000,000 | 125,080 | 10 | 10 | yes | 80 above the limit x 12.5% = 10. No rebate against it, though total income is under 12 lakh. |
| 400,000 | 525,000 | 50,000 | 50,000 | yes | Shortfall 0. 5,25,000 - 1,25,000 = 4,00,000 x 12.5% = 50,000. |
| 399,920 | 525,000 | 49,990 | 49,990 | yes | Shortfall 80. 5,24,920 - 1,25,000 = 3,99,920 x 12.5% = 49,990. |
| 400,080 | 525,000 | 50,000 | 50,000 | yes | Other income is just above 4 lakh, so no shortfall. 4,00,000 x 12.5% = 50,000. |
| 0 | 525,000 | 0 | 0 | yes | Shortfall 4,00,000 leaves 1,25,000, which does not exceed the limit. |
| 0 | 525,080 | 10 | 10 | yes | Shortfall 4,00,000 leaves 1,25,080. 80 x 12.5% = 10. |
| 300,000 | 600,000 | 46,875 | 46,875 | yes | Shortfall 1,00,000 (last year's 3 lakh limit would give none). 5,00,000 - 1,25,000 = 3,75,000 x 12.5% = 46,875. |
| 500,000 | 325,000 | 25,000 | 25,000 | yes | 2,00,000 x 12.5% = 25,000. Total income 8,25,000 is below 12 lakh, but the 87A rebate does not reach this tax. |
| 1,200,000 | 1,125,000 | 125,000 | 125,000 | yes | 10,00,000 x 12.5% = 1,25,000. The slab position of other income does not matter. |
| 4,000,000 | 2,125,000 | 250,000 | 250,000 | yes | 20,00,000 x 12.5% = 2,50,000, before surcharge. |

**Notes from the agent**

- Section 112A also needs securities transaction tax on the purchase of shares, except for notified kinds of acquisition. The question says only that it was paid on the sale; I took this condition as met.
- Total income is rounded to the nearest Rs 10 under section 288A, so a gain that is not a multiple of 10 could shift the result by about a rupee. The cases avoid this.
- The two passages from section 112A(2) on the 1,25,000 limit carry footnote 21: they apply from 23 July 2024. The 4 lakh slab applies from 1 April 2026, that is AY 2026-27.

## Cost of shares bought long ago (ITR-2): matches

**What the agent read in the law:** The gain is the sale price less the cost of acquisition (section 48). If the shares were acquired before 1 February 2018, the cost is the higher of (i) the actual cost and (ii) the lower of the fair market value on 31 January 2018 and the sale price (section 55(2)(ac)). If they were acquired on or after 1 February 2018, the cost is the price paid and the 31 January 2018 value is ignored. There is no indexation. The substituted cost can bring a gain down to nil but cannot itself create a loss: a loss arises only when the actual cost is above the sale price.

**The source we noted:** s.2(42A), 45 to 50CA (debt funds: 50AA), 54, 54B, 54EC, 54F, 55, 111A, 112, 112A, 115BBH; cost inflation index: CBDT notification; order of using the exemption limit and rounding: ITR-2 utility V1.5

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "of an equity oriented fund or a unit of a business trust referred to in section 112A, acquired before the 1st day of February, 2018, shall be higher of"
- `law/income_tax_act_1961.txt`: "(i) the cost of acquisition of such asset; and"
- `law/income_tax_act_1961.txt`: "(A) the fair market value of such asset; and"
- `law/income_tax_act_1961.txt`: "(B) the full value of consideration received or accruing as a result of the transfer of the capital asset."
- `law/income_tax_act_1961.txt`: "(i) in a case where the capital asset is listed on any recognised stock exchange as on the 31st day of January, 2018, the highest price of the"
- `law/income_tax_act_1961.txt`: "Provided also that nothing contained in the first and second provisos shall apply to the capital gains arising from the transfer of a long-term capital asset being"
- `law/income_tax_act_1961.txt`: "48. The income chargeable under the head "Capital gains" shall be computed, by deducting from the full value of the consideration received or accruing as a"

| bought on | sale price | cost | value 31 jan 2018 | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|---|---|
| 2010-05-10 | 500,000 | 100,000 | 300,000 | 200,000 | 200,000 | yes | Lower of 3,00,000 and 5,00,000 = 3,00,000; higher than cost. 5,00,000 - 3,00,000. |
| 2010-05-10 | 250,000 | 100,000 | 300,000 | 0 | 0 | yes | Lower of 3,00,000 and 2,50,000 = 2,50,000, higher than cost. Gain nil, not a loss of 50,000. |
| 2010-05-10 | 80,000 | 100,000 | 300,000 | -20,000 | -20,000 | yes | Lower of 3,00,000 and 80,000 = 80,000; actual cost 1,00,000 is higher. 80,000 - 1,00,000. |
| 2014-08-20 | 500,000 | 350,000 | 300,000 | 150,000 | 150,000 | yes | Actual cost 3,50,000 is higher than the January 2018 value 3,00,000. 5,00,000 - 3,50,000. |
| 2018-01-31 | 500,000 | 200,000 | 300,000 | 200,000 | 200,000 | yes | Last day that is before 1 February 2018. Cost becomes 3,00,000. |
| 2018-02-01 | 500,000 | 200,000 | 300,000 | 300,000 | 300,000 | yes | Not acquired before 1 February 2018, so actual cost. 5,00,000 - 2,00,000. |
| 2016-03-15 | 300,000 | 100,000 | 300,000 | 0 | 0 | yes | Sale price equals the January 2018 value, so cost is 3,00,000. |
| 2016-03-15 | 301,000 | 100,000 | 300,000 | 1,000 | 1,000 | yes | Sale price just above the January 2018 value: 3,01,000 - 3,00,000. |
| 2012-11-05 | 250,000 | 280,000 | 300,000 | -30,000 | -30,000 | yes | Lower of 3,00,000 and 2,50,000 = 2,50,000; actual cost 2,80,000 is higher. The loss is 30,000, not 50,000. |
| 2005-06-01 | 1,000,000 | 50,000 | 400,000 | 600,000 | 600,000 | yes | Cost becomes 4,00,000, with no indexation. 10,00,000 - 4,00,000. |
| 2018-02-01 | 250,000 | 260,000 | 300,000 | -10,000 | -10,000 | yes | Bought on 1 February 2018, so actual cost: 2,50,000 - 2,60,000. |
| 2020-07-01 | 150,000 | 200,000 | 100,000 | -50,000 | -50,000 | yes | Bought after January 2018, so actual cost: 1,50,000 - 2,00,000. |

**Notes from the agent**

- The fair market value is the highest price quoted on the exchange on 31 January 2018 (or the last earlier trading day), not the closing price. The input is taken to be that figure.
- The inputs have no selling expenses, bonus or rights shares, gifts or inheritance; each would change the cost or the date of acquisition.
- The result is the gain before the Rs 1,25,000 limit of section 112A, which affects the tax and not the gain.

## Exemption for putting a land gain into bonds (ITR-2): unclear

**What the agent read in the law:** Section 54EC: if the gain on land or building held long term is put into the specified bonds within six months after the date of transfer, the gain is exempt up to the amount invested, and never more than the gain. The investment counts only up to Rs 50 lakh, both in one financial year and in the year of sale and the next year taken together. So exempt gain = lower of the gain, the amount invested and Rs 50,00,000 if the bonds were bought after the sale and not later than the same date six months later; otherwise nil. The six months may run into the next financial year.

**The source we noted:** s.2(42A), 45 to 50CA (debt funds: 50AA), 54, 54B, 54EC, 54F, 55, 111A, 112, 112A, 115BBH; cost inflation index: CBDT notification; order of using the exemption limit and rounding: ITR-2 utility V1.5

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "hereafter in this section referred to as the original asset) and the assessee has, at any time within a period of six months after the date of such transfer,"
- `law/income_tax_act_1961.txt`: "(a) if the cost of the long-term specified asset is not less than the capital gain arising from the transfer of the original asset, the whole of such capital"
- `law/income_tax_act_1961.txt`: "(b) if the cost of the long-term specified asset is less than the capital gain arising from the transfer of the original asset, so much of the capital gain as"
- `law/income_tax_act_1961.txt`: "Provided that the investment made on or after the 1st day of April, 2007 in the long-term specified asset by an assessee during any financial year does not"
- `law/income_tax_act_1961.txt`: "exceed fifty lakh rupees :"
- `law/income_tax_act_1961.txt`: "assets, during the financial year in which the original asset or assets are transferred and in the subsequent financial year does not exceed fifty lakh rupees."

| gain | sold on | bonds on | invested | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|---|---|
| 3,000,000 | 2025-06-15 | 2025-09-01 | 3,000,000 | 3,000,000 | 3,000,000 | yes | Invested in time and equal to the gain, so all of it is exempt. |
| 3,000,000 | 2025-06-15 | 2025-09-01 | 2,990,000 | 2,990,000 | 2,990,000 | yes | Invested a little less than the gain, so only the amount invested is exempt. |
| 3,000,000 | 2025-06-15 | 2025-09-01 | 3,500,000 | 3,000,000 | 3,000,000 | yes | Invested more than the gain; the exemption stops at the gain. |
| 8,000,000 | 2025-06-15 | 2025-09-01 | 4,990,000 | 4,990,000 | 4,990,000 | yes | Just under the 50 lakh limit: the amount invested. |
| 8,000,000 | 2025-06-15 | 2025-09-01 | 5,000,000 | 5,000,000 | 5,000,000 | yes | Exactly 50 lakh: the amount invested. |
| 8,000,000 | 2025-06-15 | 2025-09-01 | 6,000,000 | 5,000,000 | 5,000,000 | yes | Above 50 lakh: only 50 lakh counts (see notes). |
| 2,000,000 | 2025-06-15 | 2025-12-14 | 2,000,000 | 2,000,000 | 2,000,000 | yes | One day before six months end. |
| 2,000,000 | 2025-06-15 | 2025-12-15 | 2,000,000 | 2,000,000 | 2,000,000 | yes | Six months after 15 June 2025 end on 15 December 2025, so still in time. |
| 2,000,000 | 2025-06-15 | 2025-12-16 | 2,000,000 | 0 | 0 | yes | One day after six months ended. |
| 12,000,000 | 2025-12-10 | 2026-06-10 | 5,000,000 | 5,000,000 | 5,000,000 | yes | Last day, in the next financial year. In time; 50 lakh is the limit across both years. |
| 4,000,000 | 2026-03-10 | 2026-09-11 | 4,000,000 | 0 | 0 | yes | Six months ended on 10 September 2026, one day earlier. |
| 2,000,000 | 2025-08-20 | 2025-08-10 | 2,000,000 | 0 | 0 | yes | Bought before the sale, so not within six months after the date of transfer. |

**Notes from the agent**

- Unclear only at the edges. (1) The Act in the folder does not define 'month'. For a sale at the end of a month (for example 28 February 2026) six months could end on the same date (28 August) or at the month end (31 August). No case tests this.
- (2) The text says 'after the date of such transfer', which does not say plainly whether bonds bought on the day of sale count. No case tests this. Bonds bought before the sale fail on the words of the section; whether money received in advance changes that is not covered in the folder.
- (3) The 50 lakh limit is worded as a condition ('Provided that the investment ... does not exceed fifty lakh rupees'). I read it as a cap, so an investment of 60 lakh still gives 50 lakh. A strict reader could say the condition fails. One case (60 lakh) rests on the cap reading.
- ITR-2 validation rule 591 says the amount invested under section 54EC should not be more than 50L, so the portal expects at most 50 lakh to be entered. This fits the cap.
- The exemption is withdrawn later if the bonds are sold, or a loan is taken against them, within five years. The inputs do not cover this.
- The Finance Acts of 2025 and 2026 in the folder do not mention section 54EC.

## Surcharge on high incomes, new regime (ITR-2): matches

**What the agent read in the law:** For AY 2026-27 section 2 of the Finance Act 2026 fixes the surcharge for a person taxed under section 115BAC(1A). With only ordinary interest: no surcharge up to Rs 50 lakh; 10% of income-tax above Rs 50 lakh and up to Rs 1 crore; 15% above Rs 1 crore and up to Rs 2 crore; 25% above Rs 2 crore, with no higher rate (37% is only for the old regime). Marginal relief: above each limit (50 lakh, 1 crore, 2 crore), income-tax plus surcharge cannot exceed the income-tax plus surcharge payable at that limit plus the income above it. Income-tax uses the AY 2026-27 slabs: nil to 4 lakh, 5% to 8 lakh, 10% to 12 lakh, 15% to 16 lakh, 20% to 20 lakh, 25% to 24 lakh, 30% above. That is Rs 3,00,000 on 24 lakh, plus 30% of the rest.

**The source we noted:** FA 2026 s.2(4) table row 10 and s.2(5) (new regime); First Schedule Part I-A Paragraph F (old regime)

**Passages it relied on**

- `law/finance_act_2026.txt`: "assessment year commencing on the 1st day of April, 2026, income-tax shall be"
- `law/finance_act_2026.txt`: "112 and 112A of the said Act) exceeds Rs. 2,00,00,000, at the rate of twenty-five per cent.;"
- `law/finance_act_2026.txt`: "whether incorporated or (ii) where the total income"
- `law/finance_act_2026.txt`: "Act) exceeds Rs. 50,00,000"
- `law/finance_act_2026.txt`: "companies as its members, ten per cent.;"
- `law/finance_act_2026.txt`: "Act) exceeds Rs. 1,00,00,000"
- `law/finance_act_2026.txt`: "juridical person referred to Rs. 2,00,00,000, at the rate of"
- `law/finance_act_2026.txt`: "in section 2(31)(vii) of the fifteen per cent.;"
- `law/finance_act_2026.txt`: "thereof, the total amount payable as income-tax and surcharge thereon shall not"
- `law/finance_act_2026.txt`: "So = the total income – amount as specified in column C of the said Table."
- `law/income_tax_act_1961.txt`: "2. From Rs. 4,00,001 to Rs. 8,00,000 5 per cent"
- `law/income_tax_act_1961.txt`: "3. From Rs. 8,00,001 to Rs. 12,00,000 10 per cent"
- `law/income_tax_act_1961.txt`: "4. From Rs. 12,00,001 to Rs. 16,00,000 15 per cent"
- `law/income_tax_act_1961.txt`: "5. From Rs. 16,00,001 to Rs. 20,00,000 20 per cent"
- `law/income_tax_act_1961.txt`: "6. From Rs. 20,00,001 to Rs. 24,00,000 25 per cent"
- `law/income_tax_act_1961.txt`: "7. Above Rs. 24,00,000 30 per cent."

| total income | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|
| 5,000,000 | 0 | 0 | yes | Not above 50 lakh. Tax is 3,00,000 + 30% x 26,00,000 = 10,80,000, with no surcharge. |
| 5,001,000 | 700 | 700 | yes | Tax 10,80,300. Limit 10,80,000 + 1,000 = 10,81,000. Surcharge 700, not 10% (1,08,030). |
| 5,161,000 | 112,700 | 112,700 | yes | Tax 11,28,300; 10% = 1,12,830. Limit 10,80,000 + 1,61,000 = 12,41,000, leaving 1,12,700. The lower applies. |
| 5,162,000 | 112,860 | 112,860 | yes | Tax 11,28,600; 10% = 1,12,860. The limit leaves 1,13,400, so there is no relief. |
| 10,000,000 | 258,000 | 258,000 | yes | Tax 3,00,000 + 30% x 76,00,000 = 25,80,000. At exactly 1 crore the rate is still 10%. |
| 10,001,000 | 258,700 | 258,700 | yes | Tax 25,80,300. Limit = 25,80,000 + 2,58,000 + 1,000 = 28,39,000. Surcharge 2,58,700. |
| 10,196,000 | 395,200 | 395,200 | yes | Tax 26,38,800; 15% = 3,95,820. Limit 28,38,000 + 1,96,000 = 30,34,000, leaving 3,95,200. |
| 10,197,000 | 395,865 | 395,865 | yes | Tax 26,39,100; 15% = 3,95,865. The limit leaves 3,95,900, so there is no relief. |
| 20,000,000 | 837,000 | 837,000 | yes | Tax 3,00,000 + 30% x 1,76,00,000 = 55,80,000. At exactly 2 crore the rate is still 15%. |
| 20,892,000 | 1,461,400 | 1,461,400 | yes | Tax 58,47,600; 25% = 14,61,900. Limit 64,17,000 + 8,92,000 = 73,09,000, leaving 14,61,400. |
| 20,893,000 | 1,461,975 | 1,461,975 | yes | Tax 58,47,900; 25% = 14,61,975. The limit leaves 14,62,100, so there is no relief. |
| 60,000,000 | 4,395,000 | 4,395,000 | yes | Tax 3,00,000 + 30% x 5,76,00,000 = 1,75,80,000 x 25%. There is no 37% rate above 5 crore in this regime. |

**Notes from the agent**

- The rates for AY 2026-27 are in section 2(4) and (5) of the Finance Act 2026 (Table, Sl. No. 10; relief table, Sl. No. 6). The Finance Act 2025 has the rates for AY 2025-26 and for advance tax and TDS during 2025-26.
- The rate table in the Finance Act 2026 is printed in columns that run into each other in the text file, so some quotes contain words from two columns.
- Dividends and capital gains would change the result (the 15% ceiling, and the 2 crore test that leaves them out). The question has only interest.

## Residential status (ITR-2): unclear

**What the agent read in the law:** Section 6. Step 1, resident: 182 days or more in India in the year; or 365 days or more in the four years before it and at least 60 days in the year. The 60 days becomes 182 for a citizen who left India in the year for a job abroad. For a citizen or person of Indian origin who lives outside India and came on a visit, it becomes 182, or 120 if total income other than from foreign sources is more than Rs 15 lakh. Step 2, deemed resident: a citizen who is not resident under step 1 is still resident if income other than from foreign sources is more than Rs 15 lakh and they are not liable to tax in any other country because of domicile, residence or the like. Otherwise the person is a non-resident. Step 3, a resident is not ordinarily resident if any of these holds: non-resident in at least nine of the ten years before; in India 729 days or less in the seven years before; a citizen or person of Indian origin on a visit with that income above Rs 15 lakh and 120 to 181 days in India; or resident only under step 2. Any other resident is ordinarily resident.

**The source we noted:** s.6(1), (1A) and (6)

**Passages it relied on**

- `law/income_tax_act_1961.txt`: "(a) is in India in that year for a period or periods amounting in all to one hundred and eighty-two days or more ; or"
- `law/income_tax_act_1961.txt`: "(c) having within the four years preceding that year been in India for a period or periods amounting in all to three hundred and sixty-five days"
- `law/income_tax_act_1961.txt`: "or more, is in India for a period or periods amounting in all to sixty days or more in that year."
- `law/income_tax_act_1961.txt`: "3 of the Merchant Shipping Act, 1958 (44 of 1958), or for the purposes of employment outside India, the provisions of sub-clause (c) shall"
- `law/income_tax_act_1961.txt`: ""sixty days", occurring therein, the words "one hundred and eighty-two days" had been substituted and in case of such person having total"
- `law/income_tax_act_1961.txt`: "income, other than the income from foreign sources, exceeding fifteen lakh rupees during the previous year, for the words "sixty days""
- `law/income_tax_act_1961.txt`: "occurring therein, the words "one hundred and twenty days" had been substituted."
- `law/income_tax_act_1961.txt`: "(1A) Notwithstanding anything contained in clause (1), an individual, being a citizen of India, having total income, other than the income from foreign"
- `law/income_tax_act_1961.txt`: "sources, exceeding fifteen lakh rupees during the previous year shall be deemed to be resident in India in that previous year, if he is not liable to tax"
- `law/income_tax_act_1961.txt`: "(a) an individual who has been a non-resident in India in nine out of the ten previous years preceding that year, or has during the seven"
- `law/income_tax_act_1961.txt`: "previous years preceding that year been in India for a period of, or periods amounting in all to, seven hundred and twenty-nine days or less;"
- `law/income_tax_act_1961.txt`: "rupees during the previous year, as referred to in clause (b) of Explanation 1 to clause (1), who has been in India for a period or periods"
- `law/income_tax_act_1961.txt`: "amounting in all to one hundred and twenty days or more but less than one hundred and eighty-two days; or"
- `law/income_tax_act_1961.txt`: "(d) a citizen of India who is deemed to be resident in India under clause (1A)."

| days this year | days in last 4 years | days in last 7 years | non resident years in last 10 | nationality | left for work abroad | lives abroad and visited | income except foreign | taxed in another country | Law, by the agent | Our engine | Same? | How the agent worked it out |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 182 | 480 | 900 | 5 | citizen | no | yes | 2,000,000 | no | resident | resident | yes | 182 days makes a resident at once. The 120 to 181 day rule and the deemed rule do not apply; 900 days and 5 years pass both ordinary-residence tests. |
| 60 | 365 | 730 | 8 | other | no | yes | 500,000 | yes | resident | resident | yes | Exactly 60 and 365 days; the visitor relief is not for foreigners. 730 days and 8 non-resident years are both just outside 'not ordinarily resident'. |
| 59 | 1,000 | 1,700 | 0 | other | no | no | 500,000 | yes | non_resident | non_resident | yes | One day short of 60, and not a citizen, so the deemed rule cannot apply. |
| 181 | 364 | 900 | 5 | other | no | no | 500,000 | yes | non_resident | non_resident | yes | One day short of 182, and one day short of 365 in the four years before. |
| 200 | 400 | 729 | 8 | citizen | no | no | 800,000 | no | not_ordinarily_resident | not_ordinarily_resident | yes | Resident with 200 days, but only 729 days in the seven years before. |
| 200 | 350 | 800 | 9 | other | no | no | 800,000 | no | not_ordinarily_resident | not_ordinarily_resident | yes | Resident with 200 days, but non-resident in 9 of the 10 years before. Either test is enough. |
| 181 | 1,400 | 2,500 | 0 | citizen | yes | no | 2,000,000 | yes | non_resident | non_resident | yes | Left for a job abroad, so 182 days are needed whatever the income; the 120-day rule is only for visitors. Taxed abroad, so not deemed resident. |
| 119 | 480 | 900 | 6 | citizen | no | yes | 1,500,010 | yes | non_resident | non_resident | yes | Visitor with income above 15 lakh needs 120 days; one day short. Taxed abroad, so not deemed resident. |
| 120 | 480 | 900 | 6 | citizen | no | yes | 1,500,010 | yes | not_ordinarily_resident | not_ordinarily_resident | yes | 120 days with 365 in four years makes a resident; 6(6)(c) makes it not ordinary even though 900 days and 6 years pass the other tests. |
| 150 | 480 | 900 | 6 | indian_origin | no | yes | 1,500,000 | yes | non_resident | non_resident | yes | Income is exactly 15 lakh, not more, so the visitor needs 182 days. |
| 10 | 100 | 900 | 4 | citizen | no | yes | 1,500,010 | no | not_ordinarily_resident | not_ordinarily_resident | yes | Not resident by days, but a citizen above 15 lakh and taxed nowhere else is deemed resident, always as not ordinarily resident. |
| 10 | 100 | 900 | 4 | indian_origin | no | yes | 1,500,010 | no | non_resident | non_resident | yes | The deemed rule is only for citizens, not for persons of Indian origin. |

**Notes from the agent**

- Unclear only in one corner. Section 6(6)(c) speaks of a citizen or person of Indian origin with income above 15 lakh 'as referred to in clause (b) of Explanation 1' and in India 120 to 181 days. I read this as visitors only. Read by its bare words it could also catch someone who was not on a visit, for example a citizen with 20 lakh, 150 days this year and long stays before: ordinarily resident on my reading, not ordinarily resident on the other. No case rests on this.
- If both left_for_work_abroad and lives_abroad_and_visited are true, with income above 15 lakh and 120 to 181 days, the two parts of Explanation 1 give different day limits (182 and 120) and the Act does not say which wins. No case tests this.
- Special day counting for crew of ships leaving India (Explanation 2 and the Rules) is outside the inputs.
- The Finance Acts of 2025 and 2026 in the folder do not amend section 6 of the 1961 Act for this year.
- The ITR-2 validation rules do not test these day counts in the parts I searched.
