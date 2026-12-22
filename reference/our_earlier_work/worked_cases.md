# Checking the engine against the ITD utility

For each case, enter the facts in the utility named, in both regimes where allowed, and compare.
Record the utility's figure in `results.csv`. A difference of even 10 rupees is worth reporting.

- Interest depends on the filing date. The utility may use today's date, so compare 234A/B/F only
  if you can set the same date. Cases are filed 20-07-2026 unless stated.
- The ITR-1 utility is in `reference/AY2026-27/utilities/`. Download ITR-2 and ITR-4 from the portal.
- If a utility refuses a case (for example ITR-1 limits), use ITR-2 and note it.
- The engine keeps paise in tax and cess. The utility is likely to round to whole rupees, so note
  differences under 10 rupees separately: they point to a rounding rule to fix.
- Case 05 carries a loss forward. If ITR-1 will not accept that, use ITR-2.
- Cases 17-21 need the ITR-3 utility; 23 needs ITR-5, 24 and 25 ITR-6, 26 ITR-7. Enter the facts, not the engine's derived figures.
- All people and amounts are made up. Enter dummy identity details; do not submit anything.

## 01_rebate_marginal_relief (ITR-1)

Gross salary 12,85,000. Born 15-06-1990.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1210000 | 1235000 |
| Tax before rebate | 61500 | 183000 |
| Rebate 87A | 51500 | 0 |
| Cess | 400 | 7320 |
| Tax + cess | 10400 | 190320 |
| 234B | 416 | 7612 |
| 234C | 521 | 9607 |
| Payable (+) / refund (-) | 11340 | 207540 |

## 02_old_regime_80c (ITR-1)

Gross salary 10,00,000; professional tax 2,500; 80C 1,50,000; TDS 75,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 925000 | 797500 |
| Tax before rebate | 32500 | 72000 |
| Rebate 87A | 32500 | 0 |
| Cess | 0 | 2880 |
| Tax + cess | 0 | 74880 |
| Payable (+) / refund (-) | -75000 | -120 |

## 03_senior_interest (ITR-1)

Born 01-01-1960. Savings interest 20,000; deposit interest 6,00,000; TDS 40,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 620000 | 570000 |
| Tax before rebate | 11000 | 24000 |
| Rebate 87A | 11000 | 0 |
| Cess | 0 | 960 |
| Tax + cess | 0 | 24960 |
| Payable (+) / refund (-) | -40000 | -15040 |

## 04_self_occupied_loss (ITR-1)

Salary 15,00,000. Self-occupied house, loan interest 3,50,000 (qualifies for 2 lakh). TDS 2,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1425000 | 1250000 |
| Tax before rebate | 93750 | 187500 |
| Cess | 3750 | 7500 |
| Tax + cess | 97500 | 195000 |
| Payable (+) / refund (-) | -102500 | -5000 |

## 05_let_out_loss (ITR-1)

Salary 15,00,000. Let-out house: rent 3,60,000, municipal tax 20,000, interest 6,00,000. TDS 2,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1425000 | 1250000 |
| Tax before rebate | 93750 | 187500 |
| Cess | 3750 | 7500 |
| Tax + cess | 97500 | 195000 |
| Payable (+) / refund (-) | -102500 | -5000 |

Loss carried forward: house_property AY 2026-27, new regime: **362000**

Loss carried forward: house_property AY 2026-27, old regime: **162000**

## 06_late_filing_interest (ITR-1)

Salary 18,75,000, no taxes paid, filed 10-12-2026. New regime only.

| Figure | new regime |
|---|---:|
| Total income | 1800000 |
| Tax before rebate | 160000 |
| Cess | 6400 |
| Tax + cess | 166400 |
| 234A | 8320 |
| 234B | 14976 |
| 234C | 8399 |
| 234F | 5000 |
| Payable (+) / refund (-) | 203100 |

## 07_presumptive_profession (ITR-4)

44ADA gross receipts 30,00,000, all by bank. Advance tax 1,00,000 paid 15-03-2026.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1500000 | 1500000 |
| Tax before rebate | 105000 | 262500 |
| Cess | 4200 | 10500 |
| Tax + cess | 109200 | 273000 |
| 234B | 0 | 6920 |
| 234C | 92 | 1730 |
| Payable (+) / refund (-) | 9290 | 181650 |

## 08_equity_gains (ITR-2)

Salary 20,75,000. Listed shares sold 01-08-2025: (a) bought 01-05-2025 for 2,00,000, sold 3,00,000; (b) bought 10-01-2023 for 5,00,000, sold 8,25,000. STT paid. TDS 3,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 2425000 | 2450000 |
| Tax before rebate | 245000 | 465000 |
| Cess | 9800 | 18600 |
| Tax + cess | 254800 | 483600 |
| 234B | 0 | 7344 |
| 234C | 0 | 9270 |
| Payable (+) / refund (-) | -45200 | 200210 |

## 09_surcharge_relief_with_gains (ITR-2)

Salary 40,75,000. Listed shares bought 10-01-2023 for 5,00,000, sold 01-08-2025 for 16,25,000. TDS 12,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 5125000 | 5150000 |
| Tax before rebate | 905000 | 1145000 |
| Surcharge (before relief) | 90500 | 114500 |
| Surcharge marginal relief | 3000 | 9500 |
| Cess | 39700 | 50000 |
| Tax + cess | 1032200 | 1300000 |
| 234B | 0 | 4000 |
| 234C | 0 | 5050 |
| Payable (+) / refund (-) | -167800 | 109050 |

## 10_property_indexation (ITR-2)

Salary 20,75,000. Residential house bought 01-06-2010 for 10,00,000, sold 01-08-2025 for 30,00,000 (stamp duty value the same). TDS 4,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 4000000 | 4025000 |
| Tax before rebate | 349700.60 | 569700.60 |
| Cess | 13988.02 | 22788.02 |
| Tax + cess | 363688.62 | 592488.62 |
| 234B | 0 | 7696 |
| 234C | 0 | 9715 |
| Payable (+) / refund (-) | -36310 | 209900 |

## 11_capital_loss_set_off (ITR-2)

Salary 15,00,000. Shares sold 01-08-2025: (a) bought 01-05-2025 for 3,00,000, sold 1,00,000; (b) bought 10-01-2023 for 1,00,000, sold 5,00,000. Brought-forward long-term loss of AY 2022-23: 50,000. TDS 2,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1575000 | 1600000 |
| Tax before rebate | 96875 | 250625 |
| Cess | 3875 | 10025 |
| Tax + cess | 100750 | 260650 |
| 234B | 0 | 2424 |
| 234C | 0 | 3054 |
| Payable (+) / refund (-) | -99250 | 66130 |

## 12_hra_and_health (ITR-1)

Gross salary 14,00,000 including HRA 3,00,000; basic + DA 7,00,000; rent paid 2,40,000 in Mumbai for 12 months. 80C 1,50,000; 80D self and family: insurance 30,000, not senior. TDS 80,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1325000 | 1005000 |
| Tax before rebate | 78750 | 114000 |
| Cess | 3150 | 4560 |
| Tax + cess | 81900 | 118560 |
| 234B | 0 | 1540 |
| 234C | 0 | 1942 |
| Payable (+) / refund (-) | 1900 | 42040 |

## 13_presumptive_business (ITR-4)

44AD: turnover 1,50,00,000, all by bank, income declared at the minimum. Advance tax 40,000 paid 15-03-2026.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 900000 | 900000 |
| Tax before rebate | 30000 | 92500 |
| Rebate 87A | 30000 | 0 |
| Cess | 0 | 3700 |
| Tax + cess | 0 | 96200 |
| 234B | 0 | 2248 |
| 234C | 0 | 562 |
| Payable (+) / refund (-) | -40000 | 59010 |

## 14_winnings_dividends_agriculture (ITR-2)

Salary 16,75,000; dividend 1,00,000 received 01-08-2025; lottery winnings 2,00,000 on 01-08-2025; family pension 1,20,000; net agricultural income 3,00,000. TDS 2,50,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1995000 | 2030000 |
| Tax before rebate | 268750 | 489000 |
| Tax on winnings | 60000 | 60000 |
| Cess | 10750 | 19560 |
| Tax + cess | 279500 | 508560 |
| 234B | 1180 | 10340 |
| 234C | 1486 | 13052 |
| Payable (+) / refund (-) | 32170 | 281950 |

## 15_surcharge_above_2_crore (ITR-2)

Salary 1,80,75,000; listed shares bought 10-01-2023 for 10,00,000, sold 01-08-2025 for 1,01,25,000, STT paid. TDS 70,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 27125000 | 27150000 |
| Tax before rebate | 6105000 | 6345000 |
| Surcharge (before relief) | 915750 | 951750 |
| Cess | 280830 | 291870 |
| Tax + cess | 7301580 | 7588620 |
| 234B | 12060 | 23544 |
| 234C | 15225 | 29718 |
| Payable (+) / refund (-) | 328870 | 641880 |

## 16_crypto (ITR-2)

Salary 15,75,000; virtual digital asset sold 01-08-2025 for 5,00,000, cost 2,00,000. TDS 2,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1800000 | 1825000 |
| Tax before rebate | 195000 | 360000 |
| Tax on virtual digital assets | 90000 | 90000 |
| Cess | 7800 | 14400 |
| Tax + cess | 202800 | 374400 |
| 234B | 0 | 6976 |
| 234C | 0 | 8803 |
| Payable (+) / refund (-) | 2800 | 190180 |

## 17_books_with_depreciation (ITR-3)

Manufacturing business, books kept, turnover 90,00,000 (all by bank), no audit. Net profit 30,00,000 after no depreciation. Plant block 15%: opening 10,00,000; new machinery 10,00,000 used 180 days or more and 4,00,000 used less than 180 days. Advance tax 3,00,000 paid 15-03-2026.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 2670000 | 2430000 |
| Tax before rebate | 381000 | 541500 |
| Cess | 15240 | 21660 |
| Tax + cess | 396240 | 563160 |
| 234B | 3848 | 10524 |
| 234C | 17006 | 25434 |
| Payable (+) / refund (-) | 117090 | 299120 |

## 18_partner_in_firm (ITR-3)

Partner in an unaudited firm: remuneration 18,00,000, interest on capital 1,00,000, share of profit 6,00,000. No own expenses. No taxes paid.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1900000 | 1900000 |
| Tax before rebate | 180000 | 382500 |
| Cess | 7200 | 15300 |
| Tax + cess | 187200 | 397800 |
| 234B | 7488 | 15912 |
| 234C | 9450 | 20085 |
| Payable (+) / refund (-) | 204140 | 433800 |

## 19_business_and_speculation_loss (ITR-3)

Salary 15,00,000; business with books, turnover 90,00,000, net loss 4,00,000; intraday share trading loss 50,000. TDS 1,50,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 1425000 | 1450000 |
| Tax before rebate | 93750 | 247500 |
| Cess | 3750 | 9900 |
| Tax + cess | 97500 | 257400 |
| 234B | 0 | 4296 |
| 234C | 0 | 5421 |
| Payable (+) / refund (-) | -52500 | 117120 |

Loss carried forward: business AY 2026-27, new regime: **400000**

Loss carried forward: speculation AY 2026-27, new regime: **50000**

Loss carried forward: business AY 2026-27, old regime: **400000**

Loss carried forward: speculation AY 2026-27, old regime: **50000**

## 20_amt_applies (ITR-3)

Business with books, turnover 90,00,000, net profit 30,00,000; deduction u/s 80-IB 20,00,000. Advance tax 5,00,000 paid 15-03-2026.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 3000000 | 1000000 |
| Tax before rebate | 480000 | 112500 |
| Cess | 19200 | 4500 |
| Tax + cess | 499200 | 117000 |
| Alternate minimum tax | - | 577200 |
| Tax after AMT | - | 577200 |
| 234B | 0 | 3088 |
| 234C | 20214 | 24145 |
| Payable (+) / refund (-) | 19410 | 104430 |

AMT credit carried forward AY 2026-27, old regime: **460200**

## 21_amt_credit_used (ITR-3)

Business with books, turnover 90,00,000, net profit 30,00,000. AMT credit of AY 2024-25: 1,00,000. Advance tax 5,00,000 paid 15-03-2026.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 3000000 | 3000000 |
| Tax before rebate | 480000 | 712500 |
| Cess | 19200 | 28500 |
| Tax + cess | 499200 | 741000 |
| Alternate minimum tax | - | 577200 |
| AMT credit used | - | 100000 |
| Tax after AMT | - | 641000 |
| 234B | 0 | 5640 |
| 234C | 20214 | 27366 |
| Payable (+) / refund (-) | 19410 | 174010 |

## 22_non_resident (ITR-2)

Non-resident, born 15-06-1990. Dividend 10,00,000 received 01-08-2025; deposit interest 6,00,000; unlisted shares bought 01-01-2020 for 10,00,000, sold 01-08-2025 for 20,00,000. TDS 4,00,000.

| Figure | new regime | old regime |
|---|---:|---:|
| Total income | 2600000 | 2600000 |
| Tax before rebate | 335000 | 357500 |
| Tax on non-resident dividends | 200000 | 200000 |
| Cess | 13400 | 14300 |
| Tax + cess | 348400 | 371800 |
| Payable (+) / refund (-) | -51600 | -28200 |

## 23_firm (ITR-5)

Partnership firm. Net profit 30,00,000; turnover 90,00,000; deed authorises payments; working partner remuneration 12,00,000 already debited. Filed 20-07-2026.

| Figure | firm regime |
|---|---:|
| Total income | 3000000 |
| Tax before rebate | 900000 |
| Cess | 36000 |
| Tax + cess | 936000 |
| 234B | 37440 |
| 234C | 47268 |
| Payable (+) / refund (-) | 1020710 |

## 24_company_mat (ITR-6)

Domestic company, turnover of 2023-24 under 400 crore, not under 115BAA. Net profit 5,00,000; book profit for MAT 80,00,000. Filed 20-07-2026.

| Figure | normal regime |
|---|---:|
| Total income | 500000 |
| Tax before rebate | 125000 |
| Cess | 5000 |
| Tax + cess | 1248000 |
| 234B | 49920 |
| 234C | 63024 |
| Payable (+) / refund (-) | 1360940 |

## 25_company_115baa (ITR-6)

Domestic company under 115BAA. Net profit 50,00,000. Filed 20-07-2026.

| Figure | 115BAA regime |
|---|---:|
| Total income | 5000000 |
| Tax before rebate | 1100000 |
| Surcharge after relief | 110000 |
| Cess | 48400 |
| Tax + cess | 1258400 |
| 234B | 50336 |
| 234C | 63545 |
| Payable (+) / refund (-) | 1372280 |

## 26_trust (ITR-7)

Trust registered u/s 12AB. Voluntary contributions 10,00,000; applied on revenue account 6,50,000. Filed 20-07-2026.

| Figure | trust regime |
|---|---:|
| Total income | 200000 |
| Tax before rebate | 60000 |
| Cess | 2400 |
| Tax + cess | 62400 |
| 234B | 2496 |
| 234C | 3147 |
| Payable (+) / refund (-) | 68040 |
