# What the rule check of 2026-27 found

`REPORT.md` lists every case. This page is about the points where the law-reading agents and our engine differed, or where the Act is not clear. The passages were read again by hand on 29 Dec 2026.
The agents opened nothing of the project. On the rules of ITR-1 and ITR-2, 74 of the 75 questions were asked: Schedule AL rests on the portal's validation rules, which are not out.

## Mistakes of ours, now corrected

| Rule | What was wrong | The law | Years |
|---|---|---|---|
| **Care of a dependant with a disability (earlier 80DD)** | We deducted the flat Rs 75,000 or Rs 1,25,000 | s.127(1): a deduction "up to Rs 75000". So it is now what was spent, up to the limit. One's own disability (s.154) stays a flat sum | 2026-27 |
| **New house that is built (54, 54F)** | A house finished before the sale was accepted | "has within three years after that date constructed": only a house that is bought may come first (s.82, 86) | Both |
| **Earlier minimum tax credit** | Refused in the new regime | s.206(2)(i) allows the credit "irrespective of" clause (d), which names the new regime. The 1961 Act barred it in s.115JD(7), and the new Act has no such bar. A warning says that the portal may differ | 2026-27 |
| **Interest on an award for land** | Half was always taxed | Schedule III, no. 38C exempts any income from an award under the land acquisition Act of 2013, except its section 46. The engine asks which law applied | 2026-27 |
| **Government securities of a foreign portfolio investor** | Nothing was said | Interest and gains are exempt (Schedule VI, no. 13D). A warning says to leave them out | 2026-27 |

The first three showed in the agents' cases, the other two in their notes.

## Cases that still differ: 6 of 1,097

| Rule | Agent | Ours | Why we keep ours |
|---|---|---|---|
| House or other-source loss against lottery winnings, 2 cases | Allowed: s.94(4) bars only expenditure, and crypto has a bar in words that lottery lacks | Not allowed: s.194(1) taxes winnings "irrespective of anything contained in any other provision" | Disputed. Ours never shows too little tax |
| Interest on instalments, gain in July, 2 cases | s.425(4), word for word: no interest at all if the tax on the gain is paid by 31 March, and no relief at all if it is not | The gain counts from the first instalment after it arose, as under the 1961 Act | The words changed a little ("any of the remaining instalments, or by the 31st day of March"). The difference is up to 3% of an instalment. Look at the department's utility when it is out |
| Royalty deductions in a return of August 2027, 1 case | In time, as professional income | Late, as income from other sources, which is all that ITR-2 can have | As in 2025-26 |
| Updated return after 36 months in reply to a notice, 1 case | Barred, taking it that a show-cause notice came first | 80%, as the case does not mention one | The same rule: the engine refuses once `notice_148a_after_36_months` is given |

## Business rules (ITR-3 and ITR-4), checked on 30 Dec 2026

27 rules, 285 cases. 9 differ:

| Rule | Agent | Ours | Why |
|---|---|---|---|
| Depreciation against interest, rent and gains, 4 cases | Not allowed: s.33(11) says "available profits and gains". Marked doubtful | Allowed, with a warning | The 1961 Act had nearly the same words and allowed it. **Ask a chartered accountant** |
| Audit with a profit of 60%, 3 cases | None: s.63(2) lifts it for a profit "as per section 58(2)". Marked unclear | Needed, if the profit is from the books | A person who declares under s.58 has no audit in the engine either. The result now points to that |
| Pay of partners, 2 cases | Up to Rs 3,00,000 | Not more than the income | As in 2025-26 |

**Not checked by the agent this year:** zone units (s.144), and power, food processing and zone developers (s.80-IA, 80-IB, 80-IAB). The new Act sends the reader to
the 1961 Act for these, which was not in the folder. The same rules matched in 2025-26, but for the case of a zone unit begun in 2020-21.
Going back to the old regime after giving it up under the 1961 Act is unclear in the new Act; the engine and the agent both refuse it.

## Ask a chartered accountant

The Act can be read in two ways here, and the agents marked it so. The engine takes the first reading.

1. **Losses against lottery winnings** (s.194(1)): not allowed, or allowed.
2. **Minimum tax credit in the new regime** (s.206(2)(i), 536(2)(l)): allowed, or barred as before.
3. **Care of a dependant** (s.127): the amount spent, or still a flat sum.
4. **Small rebate in the new regime** (s.156(1)): with total income up to Rs 5 lakh, the rebate is no longer worded as an alternative to that of the new regime. We give only the new regime's rebate, which does not cover tax on gains or winnings. Word for word, up to Rs 12,500 more could be claimed.
5. **Interest for filing late** (s.423): "number of months comprised in the period", where the 1961 Act had "every month or part of a month". We count a part month as a full one.
6. **Medical bills of parents below 60** (s.126(2)(d) and (7)): nothing, or up to Rs 50,000.
7. **Surcharge on dividends** when other income is above Rs 2 crore: the 15% limit applies to the dividend's share of the tax in proportion, or as the top slice.
8. **From the new to the old regime in a revised return** filed by 31 July: allowed, or not.
9. **House loss in the new regime** (s.202(3)): lost, or carried forward. The words are the same as in the 1961 Act.
10. **Interest on instalments with a gain** (s.425(4)): see above.

## Planted mistakes

139 of 143 were noticed. The four that were not:

- Two new houses for a gain above Rs 2 crore: the agent made no such case, as the Act gives no single figure. `tests/test_itr2_gains.py` covers our reading.
- Losses against winnings: the agent reads the law the other way, so its cases already differ. `tests/test_next_year_limits.py` covers our reading.
- Food processing units and zone units, one mistake each: no cases this year, see above. Both were noticed in 2025-26.
