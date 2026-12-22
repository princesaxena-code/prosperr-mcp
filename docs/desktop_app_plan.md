> **On hold.** Approved on 22 Dec 2026, not started. ITR-2 comes first.

# Prosperr desktop app: documents in, old vs new regime out (ITR-1)

## Context

The ITR-1 engine is finished, but every figure must be typed in by hand. The idea is to upload the client's documents, read what they contain, ask short questions for the rest, then compute both regimes and show the difference.

**You decided:**
- Our own desktop app, like Winman: `.dmg` for Mac and `.exe` for Windows
- Used by advisors only
- FY 2025-26 (AY 2026-27) first, then update for the 2027 season
- The files in the "prince" folder are for layout only. You will share other samples later

**Result:** an advisor drops in the files, checks the figures, answers a few questions, and gets the regime comparison with a source for every figure.

## The idea, with four changes

1. **Documents can't give 100%.** By my count, about 14 of the engine's 72 inputs can be filled fully from documents. They cover most income and the tax paid for a typical salaried client. The rest are hints or must be asked.
2. **"Not in the document" is not "no".** A missing item becomes a question, never a silent zero.
3. **Documents disagree and repeat each other.** The same interest can be in AIS, TIS and 26AS. We take each figure from one main document and use the others only to check it. We never add across documents.
4. **Ask fewer questions.** Compute the new regime first, then show "the old regime wins only if HRA, home loan interest and deductions together are above Rs X". If the client is clearly below that, the advisor skips those questions.

If an employee chose the new regime with the employer, Form 16 normally shows few or no deductions, so change 4 matters most for them.

## How it works

1. **Add files.** The app recognises each one by its content and asks for a password if needed.
2. **Check they belong together.** Same PAN and correct year on every file, or the app stops.
3. **Review figures.** One table: figure, source and place in the file, and any mismatch. The advisor confirms or corrects.
4. **Answer questions.** Yes/No with no answer pre-selected; "Yes" opens the amount box.
5. **See the result.** New and old side by side, the difference on each line, the cheaper regime that can be used, and any warnings.

## What comes from where

| Figure | Main source | Checked against |
|---|---|---|
| Salary, exempt allowances, professional tax, employer NPS | Form 16 Part B | 26AS and AIS salary entries |
| Deductions told to the employer (80C, 80D and others) | Form 16 Part B, as a suggestion | Advisor confirms |
| Savings and deposit interest, dividends with dates | AIS | TIS, 26AS |
| TDS and TCS | 26AS, booked entries only | Form 16 Part A, AIS |
| Advance and self-assessment tax | AIS (26AS has not shown these since AY 2023-24) | Prefill |
| Date of birth, residential status | Prefilled JSON | AIS |
| Last year's regime, losses, house, employer type | Last year's ITR JSON, as hints only. Amounts are never copied | Advisor confirms |

**Always asked:** foreign assets, directorship, unlisted shares, other capital gains, business income, losses brought forward, number and use of houses, agricultural income, income missing from the documents.

**Asked only if the old regime can still win:** rent and city, basic pay, home loan interest, 80D for parents, donations, 80E, disability and the other deductions.

**Warning signs that open a question or point to another ITR form:** professional or contract receipts, crypto, lottery, share or property sales, cash withdrawal TDS (194N), money sent abroad.

## What gets built

The tax engine stays as it is, except for one small new file.

| Part | Files | Job |
|---|---|---|
| Break-even | `prosperr/breakeven.py` | Rs X for change 4, by running the engine with rising deductions. Says so if the old regime can't be used |
| Readers | `intake/readers/`: `detect.py`, `form26as.py`, `prefill.py`, `filed_itr.py`, `ais.py` (AIS and TIS), `form16.py` | One file per document. Each returns figures with their place in the file |
| Matching | `intake/merge.py` | Main source, cross-checks, duplicates, same-PAN and year check |
| Questions | `intake/questions.py` | The list, and when each one appears |
| Hand-over | `intake/build.py` | Turns confirmed figures into the engine's existing `Taxpayer` model |
| App | `desktop/app.py`, `desktop/ui/` | Window and screens |
| Installers | `desktop/build/`, `.github/workflows/desktop.yml` | `.dmg` and `.exe` |

**Tools:** Python for everything behind the screens, React for the screens, `pywebview` for the window, `pdfplumber` for PDFs and PyInstaller for the installers. The screens talk to Python directly, so no web server or port is opened.

**Reused:**
- `compute_itr1`, `compute_revised_return` and `both_regimes` in `prosperr/`
- 26AS text and prefill reading: `prosperr-computation engine for tax advisors/adapters/portal_files.py`
- AIS table layout and section groups: `prosperr-apis-staging/lambdas/AIS_Parsing/` and `tax-platform-main/.../AisResponseMapper.java`. Rewritten cleanly, not copied
- React and Vite setup: `fast ds computation /ui`
- Field-by-field sources: `reference/our_earlier_work/input_sources.md`

## Order of work

| Step | Done when |
|---|---|
| 1. Break-even, 26AS, prefill and last year's ITR readers | Made-up files give exact totals; the "prince" 26AS and prefill are read without showing values |
| 2. Matching, questions and hand-over | Made-up clients go from files to the same result as typing the figures by hand |
| 3. App screens | An advisor can do a full case on this Mac |
| 4. AIS/TIS and Form 16 PDF readers | Totals match your real samples. Until then the app marks them "not yet tested on real files" |
| 5. `.dmg` and `.exe` | Both open on a clean computer and give the same result |

First version covers original, belated and revised returns. ITR-U and notice returns can follow, as the engine already supports them.

## Client data safety

- Files are read on the advisor's computer. The app makes no internet calls and uses no AI service.
- PAN is used only to check the files match, then dropped. Aadhaar, bank account numbers and addresses are never kept.
- Passwords stay in memory only. Uploaded files are not copied.
- A case can be saved where the advisor chooses, under a label they type. It holds figures, sources and answers, but no PAN.
- Case files are added to `.gitignore`; real samples go in `client_data/`, which is already ignored.
- An unreadable or scanned file is never guessed: the advisor types those figures.

## Needed from you

1. **Samples for step 4:** Form 16 (Part A and B) from two or three different employers, AIS and TIS as PDF, a salaried person's prefilled JSON, and a filed ITR JSON. The "prince" prefill has no salary in it, and its AIS JSON is encrypted, so we start with the AIS PDF.
2. **Approval to install:** `pdfplumber`, `pywebview`, `pyinstaller`, and for the screens `react`, `react-dom`, `vite`, `@vitejs/plugin-react`. Approving this plan covers these.
3. **For the `.exe` in step 5:** it must be built on Windows. I suggest GitHub's Windows machine, which needs a push. I'll ask then.
4. **Before giving it to other advisors:** Apple Developer membership (USD 99 a year) and a Windows signing service (about USD 10 a month). Without them, Mac and Windows show security warnings. Not needed for our own testing.

## Know before starting

- A late first return for FY 2025-26 can be filed only until 31 Dec 2026, and only under the new regime. The app still shows the old regime figure, marked "not available". Real use this season is mainly revised returns, until 31 Mar 2027.
- Returns filed in 2027 follow the Income-tax Act 2025. Form 16 becomes Form 130 and 26AS becomes Form 168, so year-specific layouts stay inside the readers and can be swapped.

## How it will be checked

- **Readers:** made-up documents with known totals, including two employers, a repeated Form 16, unbooked TDS, the wrong year and a different PAN.
- **Real samples:** a script prints only "matched" or "differs" per total, never names or amounts.
- **Matching:** the same interest in three documents counts once; a mismatch is always shown.
- **Questions:** no result until every required question is answered; skipping deduction questions never hides a cheaper old regime.
- **Break-even:** at Rs X the old regime is no costlier, and just below it is.
- **App:** I run full cases in the window and compare them with `compute_itr1`.
- **Existing engine:** all 178 tests, including the official utility match, must still pass.

## Not in this version

Direct login to the tax portal, filing JSON, scanned documents, the AIS encrypted JSON, broker statements, ITR-2 to ITR-4, automatic app updates.

## Sources

- [e-filing portal: AIS help](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement) and [tax credit FAQ](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/Tax%20Credit%20Mismatch%20-FAQ)
- [e-filing portal: returns FAQ on the 2025 Act](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq)
- [Free Press Journal: Form 16 to Form 130, 26AS to Form 168](https://www.freepressjournal.in/amp/business/form-16-to-turn-into-form-130-26as-to-become-168-from-april-1-2026-what-will-change-under-the-new-income-tax-act-2025)
- [Apple: Developer ID](https://developer.apple.com/support/developer-id) and [Microsoft: code signing options](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options)
- [pywebview packaging guide](https://sources.debian.org/src/python-pywebview/6.1%2Bdfsg-1/docs/guide/freezing.md)
