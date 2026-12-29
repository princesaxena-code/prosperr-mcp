# ITR-2 scenarios, AY 2026-27 (FY 2025-26)

ITR-2 is for individuals and HUFs without business income who cannot use ITR-1. This is the full list, in build order.
Taken from the CBDT ITR-2 schema V1.2 (every schedule), the CBDT ITR-2 validation rules (VR) and the Income-tax Act 1961.

All 43 are built. For each, the law was read, the rule and its source are in the code, and there are tests worked out by hand.
`tests/test_itr2_official_utility.py` also compares random invented taxpayers with the official ITR-2 utility (V1.5), from
income under each head to net tax. `tests/test_offline_utility.py` does so with the offline utility (v1.2.5), from sales, rent and interest
typed in, with the order of loss set-off. These parts cannot be compared, because both utilities have the user type the answer:
relief for foreign tax, residential status, and exemptions u/s 54 to 54F. Treaty rates and gains u/s 115AC, 115AD and 115E are compared
with the Excel utility only.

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
| 5 | Listed shares and equity funds sold within 12 months: 20% | s.111A | Built |
| 6 | Listed shares and equity funds held longer: 12.5% above Rs 1.25 lakh, with the 31 Jan 2018 price rule | s.112A, 55(2)(ac) | Built |
| 7 | Unused basic exemption set against gains (residents only) | provisos to s.111A, 112, 112A | Built |
| 8 | Surcharge on gains and dividends limited to 15% | FA 2026 Para F | Built |
| 9 | Land and buildings: stamp value rule, improvements, cost before 2001, choice of 12.5% or 20% with indexation | s.48, 50C, 55(2)(b), 112(1) | Built |
| 10 | Other assets: gold, bonds, unlisted and foreign shares, with their holding periods | s.2(42A), 50CA, 112 | Built |
| 11 | Debt funds, market-linked debentures and unlisted bonds: always short-term | s.50AA | Built |
| 12 | Gifted and inherited assets; bonus and rights shares | s.47, 49, 55(2)(aa) | Built |
| 13 | Exemption for buying a house, farm land or bonds, and the capital gains account | s.54, 54B, 54EC, 54F | Built |
| 14 | Earlier exemption withdrawn, or account money left unused | s.54(2), 54F(3) and (4) | Built |
| 15 | Share buyback: money taxed as dividend, cost becomes a capital loss | s.2(22)(f), 46A | Built |
| 16 | Special cases: compulsory acquisition, joint development, insurance and ULIP payouts, company liquidation, gold bonds | s.45(1A), (1B), (5), (5A), 46, 47 | Built |
| 17 | Losses set off within capital gains, in the order that saves most tax | s.70 | Built |
| 18 | Crypto and other virtual digital assets: 30%, no loss set-off | s.115BBH | Built |

## C. Losses across heads and years

| # | Scenario | Law | Status |
|---|---|---|---|
| 19 | This year's house and other-source losses against other heads | s.71 | Built |
| 20 | Losses brought forward: house, short-term, long-term, race horses; expiry after 8 or 4 years | s.71B, 74, 74A | Built |
| 21 | Losses to carry forward, and which are lost when the return is late | s.80, 139(3) | Built |

## D. Other sources

| # | Scenario | Law | Status |
|---|---|---|---|
| 22 | Dividends with interest cost up to 20%; dividend types and dates | s.56, 57 | Built |
| 23 | Lottery, betting and online games: 30% | s.115BB, 115BBJ, 58(4) | Built |
| 24 | Gifts and property received below value | s.56(2)(x) | Built |
| 25 | Unexplained income: 60% plus 25% surcharge | s.68 to 69D, 115BBE | Built |
| 26 | Interest on enhanced compensation, letting of machinery, race horses, taxable insurance payouts | s.56(2), 57, 74A | Built |
| 27 | Provident fund withdrawn early; patent royalty; carbon credits; employee GDRs | s.111, 115BBF, 115BBG, 115ACA | Built |

## E. Income through or shared with others

| # | Scenario | Law | Status |
|---|---|---|---|
| 28 | Income of spouse, minor child or others added to the taxpayer's | s.60 to 65, 10(32) | Built |
| 29 | Business trusts and investment funds: pass-through income, and money a REIT or InvIT pays back above the issue price | s.115U, 115UA, 115UB, 115TCA, 56(2)(xii) | Built |
| 30 | Income shared with a spouse under the Portuguese Civil Code | s.5A | Built |
| 31 | Hindu undivided families: rates, deductions and limits | s.2(31), 80C to 80U | Built |

## F. Minimum tax

| # | Scenario | Law | Status |
|---|---|---|---|
| 32 | Author and patent royalty deductions, and minimum tax with its credit | s.80QQB, 80RRB, 115JC, 115JD | Built |

## G. Non-residents and foreign income

| # | Scenario | Law | Status |
|---|---|---|---|
| 33 | Working out residential status, including deemed residents | s.6 | Built |
| 34 | Not ordinarily resident and non-resident: what is taxed, and what is not allowed | s.5, 9, 87A, 80TTB and others | Built |
| 35 | Non-resident investment income and gains at special rates | s.115A, 115AC, 115AD, 115BBA, 115C to 115I, 48 first proviso | Built |
| 36 | Lower treaty rates, including on ordinary interest such as NRO deposits | s.90, 90A | Built |
| 37 | Foreign income of residents and relief for foreign tax | s.90, 91, Rule 128 | Built |
| 38 | Foreign retirement accounts | s.89A, Rule 21AAA | Built |

## H. Tax, interest and other returns

| # | Scenario | Law | Status |
|---|---|---|---|
| 39 | Tax on start-up employee shares paid later | s.17(2)(vi), 191, 192(1C) | Built |
| 40 | Instalment interest when gains, dividends or winnings come late in the year | s.234C provisos | Built |
| 41 | TDS brought forward, carried forward or belonging to someone else; TDS on cash withdrawals | s.199, 194N, Rule 37BA | Built |
| 42 | Revised, notice, condoned and updated (ITR-U) returns on ITR-2 | s.139(5), (8A), (9), 142(1), 148, 119(2)(b) | Built |
| 43 | Disclosures the return needs: assets above Rs 1 crore of income, foreign assets, directorships, unlisted shares | VR 456, Schedules AL and FA | Built |

## Points settled from the official utility

The Act leaves these open, so the engine follows the utility:

- **Dividend in the 15% surcharge limit:** its tax is its share of the slab tax, before agricultural income is added and after the rebate.
- **Marginal relief with special-rate income:** the tax on Rs 50 lakh, 1 crore, 2 crore or 5 crore is worked out by filling that amount with the lowest-taxed income first.
- **Unused basic exemption:** used first against 20% gains (s.111A), then 12.5% gains (s.112), then s.112A gains.
- **Treaty rates:** no surcharge, but cess is added.
- **Minimum tax:** 18.5% is applied to the income before rounding.
- **Tax put off on start-up shares:** their share of the slab tax, with its surcharge and cess. Never more than the year's tax.

One oddity is in the Act itself, and the utility has it too. In the new regime with farm income, tax can fall when income goes just above
Rs 12 lakh: the Rs 60,000 limit on the rebate (s.87A) applies only up to Rs 12 lakh.

## Choices the engine makes

- **Loss set-off:** the Act lets the taxpayer choose the order. The engine tries many orders and keeps the lowest tax. A separate search that
  splits each loss freely (`tests/second_calculator/set_off.py`) found a cheaper way in 1 of 80,000 invented cases, by Rs 1,962. With farm income in the new
  regime, the cheapest order can leave a long-term loss unused, because of the oddity above. In the old regime up to Rs 5 lakh, the rebate covers
  tax on short-term share gains but not on gains u/s 112A (s.112A(6)), so the engine also looks for the split where the rebate just runs out.
- **Minor child's Rs 1,500 exemption (s.10(32)):** taken off slab-rate income first.
- **Treaty rate or slab rates (s.90(2)):** for a non-resident's ordinary interest, the engine tries both and keeps the lower tax. With more
  than four such incomes, it takes all of them one way or the other.
- **Royalty deductions (80QQB, 80RRB):** claiming them can bring in minimum tax. The engine leaves them out if that makes this year's
  tax lower, and a warning gives both figures. `claim_royalties_despite_minimum_tax` keeps the claim, for the credit in later years.
- **Updated return:** refused if it is a return of a loss, or if no tax is due and no loss or credit becomes smaller.

## Asked before a result is final

The result stays a draft (`final` false) until these are answered: residential status, foreign assets, directorship, unlisted shares, sales, earlier
losses, tax paid, the stamp value of land or buildings (s.50C), the fair value of unlisted shares (s.50CA), the 31 Jan 2018 price of older shares
(s.55(2)(ac)), any cost left out, whether an asset was inherited or a gift (s.49(1)), a cost or stamp value many times the price, and entries that
appear twice. Totals from a broker with 2018 prices are also questioned, because the Act compares
each share on its own. So are:
- a debt fund bought before 1 Apr 2023, which can be long-term (s.50AA)
- a new house, farm land or bonds paid for after the return, or used for two sales; a deposit in the Capital Gains Account when the return is
  late; and two new houses (s.54 to 54F)
- foreign income on which relief is claimed, but which is not in the return (s.90, 91)

Last, the user approves the list of facts. The code is in `prosperr/review/`.

## Refused, or left to the user

- A Hindu undivided family with income under sections that are only for individuals, or as a foreign portfolio investor.
- A non-resident with both Portuguese Civil Code income and pass-through income.
- Income or a sale under a section that is not open to someone of that residence, such as a non-resident's royalty for a resident. One of the
  two facts is wrong, so nothing is computed.
- Entered as final figures: fair values, stamp values, foreign exchange rates, relief u/s 89, royalty that qualifies for 80QQB and
  80RRB, and tax put off on start-up shares in earlier years.
- Not produced: the filing JSON, and the detailed entries of Schedules AL, FA, FSI and TR. `schedules_to_fill` lists which are needed.

## Where the engine follows the Act and not the utility

`rule_checker/results/2025-26/FINDINGS.md` lists the differences that come with a warning, such as the rebate limit and interest. These are the others.

The tests have an example of each, and will show when a new version of the utility fixes them. "Excel" is the ITR-2 utility V1.5,
"offline" the common offline utility v1.2.5.

| Who | What the utility does | Effect | Where |
|---|---|---|---|
| Agricultural income, age 60 to 79, old regime, other income from Rs 3 lakh to 4 lakh | Uses an exemption of Rs 4 lakh. FA 2026 s.2(2) says Rs 3 lakh | Charges no tax | Excel |
| Agricultural income, new regime, income just above Rs 50 lakh, 1 crore or 2 crore | Works out marginal relief with old-regime slabs | Tax too high | Excel |
| Agricultural income, total income just above Rs 1 crore, 2 crore or 5 crore | Leaves the extra tax out of the surcharge at that limit | Tax slightly too low | Excel |
| New regime, slab income up to about Rs 13 lakh with large gains, total just above a surcharge limit | Gives a rebate that s.87A does not (total income is above Rs 12 lakh), and works out marginal relief without it | Tax too high | Both |
| New regime, total above Rs 5 crore, with income other than dividend and gains just above Rs 2 crore | Gives marginal relief at Rs 5 crore. The table in FA 2026 s.2(5), row 6, stops at Rs 2 crore | Tax too low, by up to several lakh | Both |
| New regime, non-resident with a large dividend | Charges 25% surcharge. FA 2026 s.2(4) limits it to 15% for any dividend | Tax too high | Both |
| Non-resident with a dividend from a business trust | The 10% rate is missing | Charges no tax on it | Excel |
| Minimum tax, income just above Rs 50 lakh, 1 crore, 2 crore or 5 crore | Works out marginal relief on the whole income | Tax slightly too high | Excel |
| Unexplained income, total just above Rs 5 crore | Counts its 25% surcharge twice in marginal relief | Tax too high | Excel |
| New regime, age 80 or more, total just above a surcharge limit; old regime, non-resident aged 60 or more, or a family whose head is | Gives the higher exemption for age in marginal relief, which they do not have | Tax too low, by up to Rs 25,000 or so | Offline |
| New regime, slab income below the exemption with large gains, total just above a surcharge limit | Works out marginal relief without the exemption that the gains use | Tax too high | Offline |
| New regime, slab income of Rs 20 lakh to 24 lakh with gains, total just above a surcharge limit | Does not cut back the 25% slab in marginal relief | Tax too high | Offline |
| Slab income mostly dividend, with lottery or crypto, total just above Rs 5 crore | Gives the 15% limit to the tax on the lottery too, in marginal relief | Tax too low | Offline |
| New regime, resident employee's GDR dividend (s.115ACA), total above Rs 2 crore | Charges 25% surcharge. FA 2026 s.2(4) limits it to 15% for any dividend | Tax too high | Offline |
| New regime, agricultural income, slab income just above Rs 12 lakh | Works out the s.87A rebate before the relief on agricultural income, so it is larger than the proviso allows | Tax too low | Offline |
| Old regime, almost only winnings, with agricultural income, total above Rs 5 crore | Gives marginal relief that is not due | Tax too low, by several lakh | Offline |
| Start-up shares with unexplained income | Counts the tax on unexplained income twice when it shares out the surcharge | Puts off less tax | Offline |

The Act does not settle these, and the two utilities differ. The engine follows the Excel utility:

- Unexplained income, total just above a surcharge limit: which income to leave out of marginal relief. The offline utility leaves out other
  income first, and its tax is higher.
- Dividend with agricultural income, total above Rs 2 crore: how much of the slab tax belongs to the dividend. The difference is small.

The offline utility fills in one order of loss set-off. The engine looks for the cheapest order the Act allows, so its tax can be lower. To
file that, the user has to turn on editing in the loss schedules and type the engine's shares.

In two rare cases the tests skip surcharge, cess and net tax, because the utility leaves income out of marginal relief:
agricultural income together with special-rate income, and a non-resident's 9% interest or business trust dividend.
