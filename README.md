# Prosperr

Computes ITR-1 to ITR-4 for the income of 2025-26 (AY 2026-27) and of 2026-27 (tax year 2026-27, Income-tax Act, 2025) under both regimes: original, belated, revised and updated (ITR-U) returns, and returns filed in reply to a notice or late with permission. All tax maths is in `prosperr/`; the upload app in `app/` and `ui/` uses it.

- `prosperr/rules/`: slabs, limits and dates, one file for each year. `prosperr/years.py` picks the file by the input's `income_year`, and `prosperr/sections.py` gives the new Act's
  section numbers. `docs/tax_year_2026_27.md` says what changed, how it was checked and what is still open. The section numbers and dates below are those of 2025-26
- `prosperr/models.py`: taxpayer input
- `prosperr/engine.py`: the public functions; import from here
  - `original.py`, `revised.py`, `updated.py`, `special.py`: one file per kind of return
  - `regime.py`: interest, fees and balance for each regime
  - `forms.py`: picks the form; `itr1.py` and `itr2/` hold what differs between them, from income to net tax
  - `itr2/`: `models.py` and the `*_models.py` files are the input; `heads.py` adds up income, `sales.py`, `gains.py` and
    `exemptions.py` do capital gains, `losses.py` and `set_off_order.py` losses, `tax.py` and `minimum_tax.py` tax,
    `treaties.py` treaty rates, and `residence.py` residential status
  - `eligibility.py`, `income.py`, `deductions.py`, `tax.py`, `interest.py`, `instalments.py` (s.234C): one step of the computation each
  - `common.py`: rules file, rounding and dates; `basis.py`: by the Act, or as on the portal
- `docs/itr3_itr4_scenarios.md`: what ITR-3 and ITR-4 cover, and how each was checked
- `reference/`: the Act, Rules, Finance Acts and CBDT documents for ITR-1 to ITR-4; start with its README

Setup: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt`

Tests: `.venv/bin/python -m pytest`. They include a line-by-line match with the department's ITR-1 (v1.2) and ITR-2 (v1.5) Excel
utilities on invented taxpayers; `tests/official_utility/` explains how, and which parts of the utility cannot be read.
`tests/test_offline_utility.py` does the same with the formulas of the department's offline utility (v1.2.5), which also show the slab tax, the
80D limits and the order of loss set-off, and lists where it differs from the engine; it needs Node.
`tests/test_offline_utility_business.py` does so for ITR-4 and `tests/test_offline_utility_itr3.py` for ITR-3, with interest and fees.
`tests/test_interest_on_portal.py` compares interest and the late fee with the same formulas.
`tests/test_consistency.py` checks relations between results, such as more income never meaning less tax. For a longer run of it:
`ROUNDS=600 .venv/bin/python -m pytest tests/test_consistency.py`.
`tests/test_second_calculator.py` compares the engine with second calculations written from the Act, for what the utilities keep in locked
macros: ITR-1 tax with interest and fees, gains and exemptions on each sale, residential status, and the order of loss set-off. `ROUNDS` works there too.

ITR-1 covers salary, up to two houses, other sources, tax-free LTCG u/s 112A and agricultural income up to Rs 5,000.
ITR-2 adds capital gains, crypto, losses, winnings, gifts, income of a spouse or child, families, non-residents and foreign
income: `docs/itr2_scenarios.md` lists all 43 scenarios, and where the engine and the utility differ. Works out HRA and all
Chapter VI-A limits. The rules were checked against the Income-tax Act, the Finance Act 2026
and the CBDT validation rules for ITR-1 (v1.0, 15 May 2026) and ITR-2; `sources` in the rules file gives the section for each.

Entered as final eligible amounts: LTA and similar allowances, and the value of perquisites. Exempt gratuity, leave encashment, commuted pension and relief u/s 89 can be entered as final
amounts too, or worked out from facts: `retirement.py`, `arrears.py`, and `prepare.py` for rent, interest before completion and large employer contributions.

Revised returns (s.139(5)): until 31 Mar 2027, with the s.234-I fee after 31 Dec 2026. Updated returns (s.139(8A), 140B):
until 31 Mar 2031, with 25% to 70% additional tax. ITR-U keeps the regime of the earlier return. A revised return
cannot move from the new to the old regime after 31 Jul 2026. Moving from old to new gives a warning: the law is silent.

Special returns: in reply to a notice u/s 142(1), 148 or 139(9) (defective return), or after 31 Dec 2026 with permission
u/s 119(2)(b). They have no s.234-I fee.

Where the department's tools and the Act differ, the engine follows the Act:
- NPS limits (s.80CCD): on basic pay and DA. The utility uses the whole salary, so it can allow more.
- ITR-1's limit of Rs 50 lakh (Rule 12): on total income with tax-free gains u/s 112A. The utility leaves them out, and then charges no surcharge.
- s.234C: no interest for June or September once 12% or 36% is paid. The website calculator charges it.

The portal works out some figures by itself, and not always as the Act says. The result keeps the Act's figures, and a warning gives the portal's
total and the reason (`prosperr/act_differences.py`): the Rs 12 lakh rebate limit with gains or other income at special rates, earlier minimum tax
credit, family pension in the new regime, losses against winnings, 80TTA and 80TTB on interest that losses used up, and interest u/s 234A and 234C. `rule_checker/results/2025-26/FINDINGS.md` lists them with examples.
`prosperr/basis.py` runs the engine as on the portal; the tests against the department's utilities use that.

Not supported by the engine itself: document reading and the return file (the app below does both), interest u/s 234D on excess refunds.

## A second opinion on the rules

`rule_checker/` has an agent read only the law, work out what a rule should give, and compares that with the engine. It covers 75 rules for
2025-26 and 74 for 2026-27. `rule_checker/results/` has a folder for each year: `REPORT.md` is the result, and `FINDINGS.md` is what we make of each difference. No client data is used.

1. `.venv/bin/python -m rule_checker prepare 2026-27 FOLDER`: a new folder outside the project, with the law and the questions, and nothing of ours.
2. In Claude Code, ask the `rule-checker` agent to answer the questions in that folder. It is told to stay in it, but nothing forces it to: look at the files it opened.
3. Copy the folder's `answers/` to `rule_checker/results/2026-27/answers/` and run `.venv/bin/python -m rule_checker check 2026-27`. It also plants known mistakes in the
   engine for a moment, to see whether the agent's cases notice them.

To add a rule, put its question in the right file of `rule_checker/rules/`, without giving away our reading, and at least one mistake in `planted.py`.
`rules/next_year.py` moves the questions to 2026-27. When a rule
changes, ask the agent again. The agent is an AI too: a match is not a sign-off by a chartered accountant.

## Drafts, questions and doubts

Every result starts with these lines:
- `final`: false while anything below is open. The tax is then only a draft.
- `questions`: facts nobody gave that can change the tax or the form, such as the stamp value of land sold or a foreign bank account. Leaving a
  fact out is not a "no": send 0, false or an empty list only if the user said so.
- `doubts`: figures that look wrong, such as the same Form 16 twice, or TDS far too low for the salary.
- `facts`: shown once nothing else is open. It lists every value entered, and everything taken as no, none or zero. The user must approve it
  before the result is final, because the engine cannot tell a real "no" from a guess.

Each entry has the question to ask, the reason, and the input fields for the answer (entries of a list are counted from 1). If the user says the
entry is right as it is, add its `id` to `confirmed`. The end of an id depends on the figures it is about, so a confirmation ends when they
change, and the approval ends when anything changes. The code is in `prosperr/review/`, apart from the tax rules. It never changes a figure.
`final` means nothing is left to ask; it does not replace a professional's check. `tests/test_scenarios_backwards.py` takes real-life cases from draft to final and works the tax back to the income.

Keep client files in `client_data/` (ignored by git). The engine does not accept names or PAN.

## Upload app

A web app on this computer: upload documents, check what was read, answer questions, see the tax with its working, and compare with Winman.

```bash
.venv/bin/pip install -r requirements-app.txt
cd ui && npm install && npm run build && cd ..
.venv/bin/python -m app        # http://127.0.0.1:8765
```

| Folder | Job |
|---|---|
| `app/reading/` | The two PDF readers (pdfplumber and Docling), the comparison between them, removal of personal details |
| `app/readers/` | One file for each document: Form 16, Form 26AS, AIS, prefilled return |
| `app/intake/` | Matching across documents, the form questions, the choice of ITR form, the engine's input |
| `app/results/` | The working for each line, the comparison with Winman |
| `app/output/` | The computation sheet (PDF) |
| `app/filing/` | The return as a file (JSON) in the department's format |
| `app/logs/` | The logs, and their copy to an online database |
| `app/api/` | The server |
| `ui/` | The screens |

- **Reading:** a figure counts as agreed only if both readers saw the same amount and the document's own totals add up. Scans always need a check. Nothing is used until the user accepts it.
- **Tests use only made-up documents** in the official layouts (`tests/app/documents.py`), and rows broken the way the PDF readers break real ones (`tests/app/test_broken_tables.py`).
- **Scans:** one that lies on its side or upside down is turned before it is read (`app/reading/turned.py`).
- **Checklist:** one screen says whether everything the tax needs is there: what is needed before the tax is final, what is worth adding, and which papers to compare with (`app/intake/checklist.py`).
- **Computation sheet:** a PDF with the income, the tax, both regimes and the sales. It says DRAFT while questions are open.
- **Return file:** a first return, on time or late, for ITR-1 to ITR-4 of 2025-26. The user gives the portal's prefilled file and types what is still missing; nothing is guessed. The file is offered only if it fits the department's
  format (`reference/cbdt/schemas`) and passes a second set of sums written from its validation rules (`app/filing/checks*.py`). It uses the portal's figures, and says where the sheet, which follows the Act, differs.
  The tests also work finished ITR-3 files out again with the formulas of the department's own utility (`tests/official_utility/offline.js`).
  It refuses what it does not cover: foreign assets and income (Schedules FA, FSI, TR), minimum tax, start-up shares, income of others, funds and trusts, Schedule 5A, families, firms, non-residents, revised and updated returns.
  For ITR-3 also: specified businesses, units and SEZ, a gain on depreciated assets (s.50), depreciation above the profit, transfer pricing, farm produce, and expenses on research or spread over years (`app/filing/itr3.py`).
  It is for checking the return, not for filing: it does not say which software made it, and the portal refuses such a file.
- **Forms:** the app computes ITR-1 to ITR-4 and suggests the right one. For a business it asks for the turnover, the profit and the adjustments; the return file then asks for the lines of the accounts and the balance sheet.
- **Privacy:** uploaded files stay in memory and are dropped after reading. PAN, names and addresses are not stored. The database is `data/prosperr.db`, which git ignores.
- **AIS:** as the PDF, or as the portal's encrypted JSON file. Both open with the PAN in small letters and the date of birth. Sales of listed shares and equity funds are read with price, cost, term and date; other sales are entered by hand.
- **Logs:** the `logs` table keeps actions, timings, failure reasons and the place of an error in the code. It never holds tax figures, names, PAN, dates of birth, file names, document text or error messages (`app/logs/record.py` lists what is allowed).
- **Detailed logs (development only):** with `LOG_DETAILS=on` in `data/settings.env`, the real data is kept too: names, PAN, dates of birth, figures, file names, all document text and whole error messages. It is in the table `log_details` and is deleted with its case. It stays on this computer unless `LOG_DETAILS_ONLINE=on`, which copies it to `prosperr.log_details` online and deletes it there too once the case is deleted here. File passwords are never logged. Set it to `off` before anyone else uses the app; what was already kept stays, here and online, until the tables are emptied.
- **Logs online (optional):** put `LOGS_DATABASE_URL=postgresql://...` in `data/settings.env`. New entries are copied to the table `prosperr.logs` there within about 20 seconds, over an encrypted connection. Without internet they wait. The connection is encrypted, but the server's certificate is checked only if the link ends with `?sslmode=verify-full`.
- **No login yet**, so the app answers only this computer. Database changes have no migrations yet; both are needed before hosting.
