# Income of April 2026 to March 2027

Returns for this income are filed from about April 2027, under the Income-tax Act, 2025. Its rules are in `prosperr/rules/ty_2026_27.json`.

## Which year

"Assessment year 2026-27" (income of April 2025 to March 2026, 1961 Act) and "tax year 2026-27" (income of April 2026 to March 2027, 2025 Act) look the same.
So the engine and the app name a year by when the income was earned: `income_year` is `2025-26` or `2026-27`.

- The app makes the user choose the year for each case. It cannot be changed later, and nothing is preselected.
- A document of another year is refused. So is a sale or an advance tax payment dated outside the year.
- The engine asks for the year if it is not given, and the result stays a draft until then.

## What changed in the law

| Point | Income of 2025-26 | Income of 2026-27 | Source |
|---|---|---|---|
| Family pension deduction, new regime | Rs 15,000 | Rs 25,000 | s.93(1)(d) |
| Interest on a loan for shares, against the dividend | Up to 20% of it | Not allowed | s.93(2) |
| Unexplained income | 60%, with 25% surcharge | 30%, with 25% surcharge | s.195 |
| Entertainment allowance, government staff, old regime | Up to Rs 5,000 | Not allowed | s.19 |
| HRA at 50% of basic pay | 4 cities | Also Hyderabad, Pune, Ahmedabad, Bengaluru | Rule 279 |
| Shares bought back by the company | Dividend, and the cost is a loss | Capital gain. Promoters pay extra tax | s.69 |
| Care of a dependant with a disability, old regime | Flat Rs 75,000 or Rs 1,25,000 | What was spent, up to that | s.127 |
| Earlier minimum tax credit, new regime | Not allowed | Allowed | s.206(2)(i) |
| Interest on an award for land under the 2013 Act | Half is taxed | Exempt, and so is the gain | Schedule III, no. 38C |
| Government securities of a foreign portfolio investor | Taxed | Exempt | Schedule VI, no. 13D |
| Gold bonds redeemed by RBI | Tax free | Only if held since they were issued | s.70(1)(x) |
| Cost inflation index | 376 | 384 | Notification 85/2026 |
| Loss against lottery winnings | Allowed by the Act | Not allowed: our reading of "irrespective of any other provision" | s.194(1) |
| ITR-1 with a listed share gain up to Rs 1.25 lakh | On the form, but not in the rule | In the rule itself | Rule 164 |
| Foreign tax form | Form 67 by 31 Mar 2027 | Form 44 by 31 Mar 2028 | Rule 76(12) |

Slabs, rebate, surcharge, cess, standard deduction, house property, the other 80C to 80U limits, gains rates and exemptions, residence, loss years, interest and late fee are
the same amounts. Only the section numbers changed: `prosperr/sections.py` puts every message into the new ones.

Dates: due 31 Jul 2027; late until 31 Dec 2027; revised until 31 Mar 2028 (fee after 31 Dec 2027); updated until 31 Mar 2032.
Advance tax: 15 Jun, 15 Sep and 15 Dec 2026, 15 Mar 2027.

## How it was checked

1. **Official text.** Each rule was read in the Act, the Rules of 2026 or the Finance Act 2026. `sources` in the rules file gives the place.
2. **By hand.** `tests/test_next_year.py` has a case for nearly every change above, worked out by hand.
3. **Second calculator.** `tests/test_second_calculator.py` runs for both years.
4. **ITR-2 calculator.** `tests/second_calculator/itr2.py` works out the tax of random people with mixed income a second time. Planted mistakes
   show that it notices a wrong rule (`tests/test_next_year_itr2.py`). It leaves out mixed income just above a surcharge limit.
5. **At the limits.** `tests/test_next_year_limits.py` tries a rupee or a day either side of each limit, wrong years and odd mixes.
6. **The department's formulas.** There is no utility for this year yet. So invented people go into the formulas for 2025-26, and the engine works out the same
   people a year later. The tax must be equal, as the test leaves out what the law changed.
7. **A second reader.** Agents that saw only the law answered 74 questions, and a script compared 1,097 cases with the engine. It found five
   mistakes, all corrected (`rule_checker/results/2026-27/FINDINGS.md`).

## Still open

- **The department's utility, forms and validation rules for this year.** None was on its downloads page on 29 Dec 2026. When they are out: compare as for
  2025-26, set `portal_is_known`, and check the figures marked "not out" in `sources`.
- **Form 130 and Form 168** (the new Form 16 and 26AS). Nobody has a real one yet, so the readers were not tested on them. Typing the figures works.
- **Extra tax of promoters on a buy-back (s.69(2)).** Built. The Act does not say how losses and exemptions reduce the gain it is on: ask a chartered accountant.
- **Losses against winnings.** Ask a chartered accountant whether they read s.194(1) as we do.
- **Surcharge on unexplained income, old regime, total income up to Rs 5 lakh.** We charge the 25% before the rebate is taken off. Ask a chartered accountant.
- **Other passages with two readings.** `rule_checker/results/2026-27/FINDINGS.md` lists ten for a chartered accountant, with the reading we took.
