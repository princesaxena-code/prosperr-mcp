// Runs the formulas of the department's offline utility, copied in reference/cbdt/utilities/offline_1.2.5, on taxpayers given as
// JSON on standard input.   usage: node offline.js FOLDER
// in:  [{form, filed, data: {field: typed value}, want: [field], remembered?, fixed?, only?}]    out: [{field: value}]
//   remembered: typed deductions the app keeps outside the form     fixed: fields that keep their typed value
//   only: the fields to calculate; every other field is as typed, or 0
const fs = require("fs");
const DAY = 24 * 60 * 60 * 1000;
// The app's own helpers, as in its JSONService.
const JSONService = {
  round(x, places) { const m = 10 ** places; return Math.round(x * m) / m; },
  dateDiff(a, b) { const t = new Date(a) - new Date(b); return t < 0 ? -Math.ceil(-t / DAY) : Math.ceil(t / DAY); },
  month: (s) => (s == "" ? "00" : s.substr(5, 2)),
  year: (s) => (s == "" ? "0000" : s.substr(0, 4)),
  getLength: (x) => (x ? x.length : 0),
  getSpecialEnumValue: () => "19",
  checkProperty: (o, name) => o != null && o[name] !== undefined,
  appendG() {}, setData() {}, setJsonDataByKey() {},
};
const LIST = /TaxPayment$|SplCodeRateTax$|OthersIncDtlsOthSrc$/; // lists the formulas test for being absent
const generic = (path) => path.split(".").filter((part) => !/^\d+$/.test(part)).join("."); // Salaries.0.Salary: Salaries.Salary

function load(form) {
  const app = {}, text = fs.readFileSync(`${process.argv[2]}/${form}_formulas.js`, "utf8");
  const formulas = new Function("itr_shared__WEBPACK_IMPORTED_MODULE_2__", "console", `return ${text}`).call(app, { JSONService }, { log() {} });
  const groups = new Set();
  for (const field of Object.keys(formulas)) {
    const parts = field.split(".");
    for (let i = 1; i < parts.length; i++) groups.add(parts.slice(0, i).join("."));
  }
  return { app, formulas, groups };
}
const forms = {};

function results({ form, filed, data, want, remembered = {}, fixed = [], only }) {
  const { app, formulas, groups } = (forms[form] ??= load(form)), known = new Map(), busy = new Set();
  const calculates = (path) => formulas[generic(path)] && !fixed.includes(path) && (!only || (only.includes(path) && !(path in data)));
  const typed = (path) => {
    if (path in data) return data[path];
    const parts = path.split(".");
    for (let i = parts.length - 1; i > 0; i--) {
      const start = parts.slice(0, i).join(".");
      if (start in data) return parts.slice(i).reduce((o, part) => (o == null ? undefined : o[part]), data[start]);
    }
  };
  // A group or list whose members are calculated when they are read.
  const view = (path, o) => new Proxy(o, { get: (o, name) =>
    (typeof name !== "string" || (Array.isArray(o) && name === "length") ? Reflect.get(o, name) : get(`${path}.${name}`)) });
  const get = (path) => {
    if (known.has(path)) return known.get(path);
    let value = typed(path);
    if (calculates(path)) {
      if (busy.has(path)) throw new Error(`${path} depends on itself`);
      busy.add(path);
      value = formulas[generic(path)]({ name: path, value: value === undefined ? 0 : value }) ?? value; // no answer: keeps the typed value
      busy.delete(path);
    }
    if (value !== null && typeof value === "object") value = view(path, value);
    else if (value === undefined && !only && groups.has(generic(path)) && Object.keys(data).some((k) => k.startsWith(path + "."))) value = view(path, {});
    known.set(path, value);
    return value;
  };
  const getData = (path) => {
    const value = get(path);
    return value === undefined && !LIST.test(path) && (only || !groups.has(generic(path))) ? 0 : value;
  };
  const globalVariables = new Map([["systemDate", filed], ...Object.entries(remembered)]);
  Object.assign(app, JSONService, { globalVariables, jsonService: { ...JSONService, globalVariables, getData } });
  return Object.fromEntries(want.map((path) => [path, get(path) ?? 0]));
}

// Works every calculated field of a finished return file out again from the other fields of the file.
// in: {form, filed, file}    out: [[field, what the file has, what the formula gives]] where they differ
function differences({ form, filed, file }) {
  const { app, formulas } = (forms[form] ??= load(form));
  const at = (path) => path.split(".").reduce((o, part) => (o == null ? undefined : o[part]), file);
  const getData = (path) => { const value = at(path); return value === undefined && !LIST.test(path) ? 0 : value; };
  const globalVariables = new Map([["systemDate", filed]]);
  Object.assign(app, JSONService, { globalVariables, jsonService: { ...JSONService, globalVariables, getData } });
  const places = (parts, o, done = []) => { // one path for each row of the lists on the way
    if (Array.isArray(o)) return o.flatMap((x, i) => places(parts, x, [...done, i]));
    return parts.length ? places(parts.slice(1), o == null ? undefined : o[parts[0]], [...done, parts[0]]) : [done.join(".")];
  };
  const out = [];
  for (const field of Object.keys(formulas)) for (const path of places(field.split("."), file)) {
    const have = at(path);
    if (have !== null && typeof have === "object") continue;
    let want;
    try { want = formulas[field]({ name: path, value: have === undefined ? 0 : have }) ?? have; } catch (e) { want = `error: ${e.message}`; }
    if ((have ?? 0) !== want && !(have === undefined && !want)) out.push([path, have ?? null, want]);
  }
  return out;
}
fs.writeSync(1, JSON.stringify(JSON.parse(fs.readFileSync(0)).map((x) => (x.file ? differences(x) : results(x)))));
