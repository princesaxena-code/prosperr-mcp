# Formulas of the department's offline utility

Every formula of ITR-1 (`itr1_formulas.js`, 260) and ITR-2 (`itr2_formulas.js`, 771) in the common offline utility for AY 2026-27,
version 1.2.5, copied unchanged. The Excel utilities keep some of these in locked macros: slab tax, the 80D limits, interest, fees and the
order of loss set-off.

- Source: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/ITDe-Filing-2026-1.2.5.dmg_.zip, taken on 28 Dec 2026
- SHA-256 of the zip: `061a8e0db0d4a7f15a2b5c5fb48b5a75dc4607edb5701bdb25a8cc41cbd0bfae`
- Where: in `projects_itr-offline_src_app_wrappers_itr1-lib-wrapper_module_ts.js` and the same file for itr2, inside the app's program file.
  Each is the `Formula` entry of the field, such as `PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234C`

`tests/official_utility/offline.js` runs them with Node, without the app, for `tests/test_offline_utility.py` (income to net tax) and
`tests/test_interest_on_portal.py`. Replace them when the department publishes a new version.
