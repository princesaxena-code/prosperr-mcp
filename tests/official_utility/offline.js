// Runs the interest formulas in reference/cbdt/utilities/offline_1.2.5 on taxpayers given as JSON on standard input.
// usage: node offline.js FOLDER    in: [{form, filed, data: {field: value}}]    out: [{"234F": , "234C": , "234B": , "234A": }]
const fs = require("fs");
const NAMES = ["LateFilingFee234F", "IntrstPayUs234C", "IntrstPayUs234B", "IntrstPayUs234A"]; // each uses the ones before it
const FIELD = { itr1: "Total_Tax_Liability.Total_Int_fee.", itr2: "PartB_TTI.ComputationOfTaxLiability.IntrstPay." };
const DAY = 24 * 60 * 60 * 1000;
// The app's own helpers, as in its JSONService.
const JSONService = {
  round(x, places) { const m = 10 ** places; return Math.round(x * m) / m; },
  dateDiff(a, b) { const t = new Date(a) - new Date(b); return t < 0 ? -Math.ceil(-t / DAY) : Math.ceil(t / DAY); },
  month: (s) => (s == "" ? "00" : s.substr(5, 2)),
  year: (s) => (s == "" ? "0000" : s.substr(0, 4)),
};
const formulas = {};
for (const form of ["itr1", "itr2"]) for (const name of NAMES) {
  const text = fs.readFileSync(`${process.argv[2]}/${form}_${name}.js`, "utf8");
  formulas[form + name] = new Function("itr_shared__WEBPACK_IMPORTED_MODULE_2__", "console", `return function () { return (${text}); }`)({ JSONService }, { log() {} });
}
const isList = (field) => /TaxPayment$|SplCodeRateTax$|OthersIncDtlsOthSrc$/.test(field);
const out = JSON.parse(fs.readFileSync(0)).map(({ form, filed, data }) => {
  const globalVariables = new Map([["systemDate", filed]]), result = {};
  const app = { jsonService: {
    globalVariables, appendG() {}, checkProperty: (o, name) => o != null && o[name] !== undefined,
    getData: (field) => (field in data ? data[field] : isList(field) ? undefined : 0),
  } };
  for (const name of NAMES) result[name.slice(-4)] = data[FIELD[form] + name] = formulas[form + name].call(app)({ name: "" });
  return result;
});
fs.writeSync(1, JSON.stringify(out));
