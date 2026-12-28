# Interest formulas of the department's offline utility

Eight formulas copied unchanged from the common offline utility for AY 2026-27, version 1.2.5: interest u/s 234A, 234B and 234C and the
fee u/s 234F, for ITR-1 and ITR-2. The Excel utilities keep these in locked macros.

- Source: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/ITDe-Filing-2026-1.2.5.dmg_.zip, taken on 28 Dec 2026
- SHA-256 of the zip: `061a8e0db0d4a7f15a2b5c5fb48b5a75dc4607edb5701bdb25a8cc41cbd0bfae`
- Where: in `projects_itr-offline_src_app_wrappers_itr1-lib-wrapper_module_ts.js` and the same file for itr2, inside the app's program file.
  Each is the `Formula` entry of the field, such as `PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234C`

`tests/test_interest_on_portal.py` runs them with Node, without the app. Replace them when the department publishes a new version.
