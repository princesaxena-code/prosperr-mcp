# ITR-2 scenarios, AY 2026-27 (FY 2025-26)

ITR-2 is for individuals and HUFs without business income who cannot use ITR-1. This is the full list, in build order.
Taken from the CBDT ITR-2 schema V1.2 (every schedule), the CBDT ITR-2 validation rules (VR) and the Income-tax Act 1961.

A scenario is **Built** only when the law was read, the rule and its source are in the code, tests pass, and the result was
compared with the official ITR-2 utility where its cells allow it. Until then the engine refuses the case instead of guessing.

## A. Base

| # | Scenario | Law | Status |
|---|---|---|---|
| 1 | Everything ITR-1 handles, for someone who must use ITR-2 (director, unlisted shares, income above Rs 50 lakh) | ITR-1 rules | Built |
| 2 | Surcharge of 10%, 15%, 25% and 37%, with marginal relief at each limit | FA 2026 s.2 and First Schedule Part I-A Para F | Built |
| 3 | More than two houses; third own-use house taxed on expected rent; house loss above Rs 2 lakh carried forward | s.23(4), 71(3A), 71B, 115BAC(2) and (3) | Built |
| 4 | Agricultural income above Rs 5,000 raises the tax rate on other income | FA 2026 s.2(2) | Built |

## B. Capital gains

| # | Scenario | Law | Status |
|---|---|---|---|
| 5 | Listed shares and equity funds sold within 12 months: 20% | s.111A | To build |
| 6 | Listed shares and equity funds held longer: 12.5% above Rs 1.25 lakh, with the 31 Jan 2018 price rule | s.112A, 55(2)(ac) | To build |
| 7 | Unused basic exemption set against gains (residents only) | provisos to s.111A, 112, 112A | To build |
| 8 | Surcharge on gains and dividends limited to 15% | FA 2026 Para F | To build |
| 9 | Land and buildings: stamp value rule, improvements, cost before 2001, choice of 12.5% or 20% with indexation | s.48, 50C, 55(2)(b), 112(1) | To build |
| 10 | Other assets: gold, bonds, unlisted and foreign shares, with their holding periods | s.2(42A), 50CA, 112 | To build |
| 11 | Debt funds, market-linked debentures and unlisted bonds: always short-term | s.50AA | To build |
| 12 | Gifted and inherited assets; bonus and rights shares | s.47, 49, 55(2)(aa) | To build |
| 13 | Exemption for buying a house, farm land or bonds, and the capital gains account | s.54, 54B, 54EC, 54F | To build |
| 14 | Earlier exemption withdrawn, or account money left unused | s.54(2), 54F(3) and (4) | To build |
| 15 | Share buyback: money taxed as dividend, cost becomes a capital loss | s.2(22)(f), 46A | To build |
| 16 | Special cases: compulsory acquisition, joint development, insurance and ULIP payouts, company liquidation, gold bonds | s.45(1A), (1B), (5), (5A), 46, 47 | To build |
| 17 | Losses set off within capital gains, in the order that saves most tax | s.70 | To build |
| 18 | Crypto and other virtual digital assets: 30%, no loss set-off | s.115BBH | To build |

## C. Losses across heads and years

| # | Scenario | Law | Status |
|---|---|---|---|
| 19 | This year's house and other-source losses against other heads | s.71 | To build |
| 20 | Losses brought forward: house, short-term, long-term, race horses; expiry after 8 or 4 years | s.71B, 74, 74A | To build |
| 21 | Losses to carry forward, and which are lost when the return is late | s.80, 139(3) | To build |

## D. Other sources

| # | Scenario | Law | Status |
|---|---|---|---|
| 22 | Dividends with interest cost up to 20%; dividend types and dates | s.56, 57 | To build |
| 23 | Lottery, betting and online games: 30% | s.115BB, 115BBJ, 58(4) | To build |
| 24 | Gifts and property received below value | s.56(2)(x) | To build |
| 25 | Unexplained income: 60% plus 25% surcharge | s.68 to 69D, 115BBE | To build |
| 26 | Interest on enhanced compensation, letting of machinery, race horses, taxable insurance payouts | s.56(2), 57, 74A | To build |
| 27 | Provident fund withdrawn early; patent royalty; carbon credits; employee GDRs | s.111, 115BBF, 115BBG, 115ACA | To build |

## E. Income through or shared with others

| # | Scenario | Law | Status |
|---|---|---|---|
| 28 | Income of spouse, minor child or others added to the taxpayer's | s.60 to 65, 10(32) | To build |
| 29 | Business trusts and investment funds (pass-through income) | s.115U, 115UA, 115UB, 115TCA | To build |
| 30 | Income shared with a spouse under the Portuguese Civil Code | s.5A | To build |
| 31 | Hindu undivided families: rates, deductions and limits | s.2(31), 80C to 80U | To build |

## F. Minimum tax

| # | Scenario | Law | Status |
|---|---|---|---|
| 32 | Author and patent royalty deductions, and minimum tax with its credit | s.80QQB, 80RRB, 115JC, 115JD | To build |

## G. Non-residents and foreign income

| # | Scenario | Law | Status |
|---|---|---|---|
| 33 | Working out residential status, including deemed residents | s.6 | To build |
| 34 | Not ordinarily resident and non-resident: what is taxed, and what is not allowed | s.5, 9, 87A, 80TTB and others | To build |
| 35 | Non-resident investment income and gains at special rates | s.115A, 115AC, 115AD, 115BBA, 115C to 115I, 48 first proviso | To build |
| 36 | Lower treaty rates | s.90, 90A | To build |
| 37 | Foreign income of residents and relief for foreign tax | s.90, 91, Rule 128 | To build |
| 38 | Foreign retirement accounts | s.89A, Rule 21AAA | To build |

## H. Tax, interest and other returns

| # | Scenario | Law | Status |
|---|---|---|---|
| 39 | Tax on start-up employee shares paid later | s.17(2)(vi), 191, 192(1C) | To build |
| 40 | Instalment interest when gains, dividends or winnings come late in the year | s.234C provisos | To build |
| 41 | TDS brought forward, carried forward or belonging to someone else; TDS on cash withdrawals | s.199, 194N, Rule 37BA | To build |
| 42 | Revised, notice, condoned and updated (ITR-U) returns on ITR-2 | s.139(5), (8A), (9), 142(1), 148, 119(2)(b) | To build |
| 43 | Disclosures the return needs: assets above Rs 1 crore of income, foreign assets, directorships, unlisted shares | VR 456, Schedules AL and FA | To build |

## Points settled from the official utility

The Act leaves these open, so the engine follows the utility (V1.5):

- **Rebate in the new regime:** the Rs 12 lakh limit looks at income taxed at slab rates only. Gains taxed at special rates are left out.
- **Dividend in the 15% surcharge limit:** its tax is its share of the slab tax, before agricultural income is added.
- **Marginal relief with special-rate income:** the tax on Rs 50 lakh, 1 crore, 2 crore or 5 crore is worked out by filling that amount with the lowest-taxed income first.
- **Unused basic exemption:** used first against 20% gains (s.111A), then 12.5% gains (s.112), then s.112A gains.

## Where the engine follows the Act and not the utility

The utility's cells have three mistakes. All need agricultural income above Rs 5,000. `tests/test_itr2_official_utility.py` has
an example of each, and will show when a new version of the utility fixes them.

| Who | What the utility does | Effect |
|---|---|---|
| Age 60 to 79, old regime, other income from Rs 3 lakh to 4 lakh | Uses an exemption of Rs 4 lakh. FA 2026 s.2(2) says Rs 3 lakh | Charges no tax |
| New regime, income just above Rs 50 lakh, 1 crore or 2 crore | Works out marginal relief with old-regime slabs | Tax too high |
| Income just above Rs 1 crore, 2 crore or 5 crore | Leaves the extra tax from agricultural income out of the surcharge at that limit | Tax slightly too low |
