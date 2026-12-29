import { useEffect, useState } from "react";
import { get, post, rupees } from "../api.js";
import { Field, Structure } from "../parts/Fields.jsx";
import { Icon } from "../parts/Icon.jsx";
import { kindOf, nameOf, plain, useSchema } from "../parts/schema.js";
import { Title } from "../parts/Shell.jsx";

const REGIME = { new: "New regime", old: "Old regime" };

const PARTS = [["Income", "How the income adds up"], ["Tax", "Tax on it"], ["Interest and fee", "Interest and late fee"], ["Payment", "Already paid, and what is left"]];
const SUMS = ["total_income", "net_tax", "total_liability", "refund", "tax_payable"];

export default function Tax({ id, state, act }) {
  const [parts, setParts] = useState(null);
  useEffect(() => { get("/lines").then((all) => setParts(Object.fromEntries(all.map((l) => [l.line, l.part]))), () => setParts({})); }, []);
  const stop = (text) => <><Title>Tax</Title><div className="empty card">{text}</div></>;
  if (!state.form) return stop(<>The tax appears once the form is known. <a href={`#/case/${id}/questions`}>Answer {state.open_questions.length} questions</a></>);
  if (!state.form.can_compute) return stop(`This case needs ${state.form.form}. Its tax is not built yet; ITR-1 and ITR-2 are.`);
  if (!state.result) return stop(state.errors.join(". "));
  const { result, lines, workings } = state, regimes = Object.keys(lines);
  if (!regimes.length) return stop(result.issues.join(". "));
  const best = regimes.find((g) => result.lower_tax_regime?.startsWith(g)), lead = best || regimes[0];
  const still = result.questions.length + result.doubts.length;
  const warnings = [...new Set(regimes.flatMap((g) => result[`${g}_regime`].warnings || []))];
  const find = (g, name) => workings[g].find((w) => w.line === name);
  const names = [...new Set(regimes.flatMap((g) => workings[g].map((w) => w.line)))].filter((n) => n === "net_tax" || regimes.some((g) => find(g, n)?.value));
  return (
    <>
      <Hero lines={lines} lead={lead} best={best} regimes={regimes} form={state.form.form} />
      {state.sales_missing && <p className="draft"><b>Sales missing</b> You said some sales are not in the AIS. Add {state.form.form === "ITR-1" ? "their gain to the total gain" : "them under Add or change a figure, Sales"}, then <a href={`#/case/${id}/questions`}>change your answer</a></p>}
      {!result.final && still > 0 && <p className="draft"><b>Draft</b> {still} open question{still === 1 ? "" : "s"} can still change this. <a href={`#/case/${id}/checklist`}>See what is missing</a></p>}
      {warnings.length > 0 && <section className="card notes-card"><ul>{warnings.map((w) => <li key={w}>{w.replace(/\b[a-z]+(_[a-z0-9]+)+\b/g, (m) => m.replaceAll("_", " "))}</li>)}</ul></section>}
      {parts && PARTS.map(([part, about]) => { const own = names.filter((n) => parts[n] === part); return own.length > 0 && (
        <section key={part} className="card bill"><header><h2>{about}</h2>{regimes.map((g) => <span key={g} className={g === lead ? "lead" : ""}>{REGIME[g]}</span>)}</header>
          {own.map((n) => <Row key={n} name={n} regimes={regimes} lead={lead} find={find} />)}</section>); })}
      <Inputs id={id} state={state} act={act} />
      <p className="foot">Engine version {state.engine_version}</p>
    </>
  );
}

function Hero({ lines, lead, best, regimes, form }) {
  const l = lines[lead], most = Math.max(...regimes.map((g) => lines[g].net_tax), 1);
  const saved = regimes.length > 1 ? Math.abs(lines.new.net_tax - lines.old.net_tax) : 0;
  return (
    <section className="hero">
      <div><p>{l.refund ? "Refund" : l.tax_payable ? "Tax to pay" : "Nothing to pay"} in the {REGIME[lead].toLowerCase()}, {form}</p>
        <h1>{rupees(l.refund || l.tax_payable || 0)}</h1>
        {best && saved > 0 && <p className="saves">{REGIME[best]} saves {rupees(saved)} in tax</p>}{!best && regimes.length > 1 && <p className="saves">Both regimes give the same tax</p>}</div>
      <ul>{regimes.map((g) => <li key={g} className={g === lead ? "lead" : ""}><span>{REGIME[g]}</span><b>{rupees(lines[g].net_tax)}</b><i><u style={{ width: `${Math.max(2, (lines[g].net_tax / most) * 100)}%` }} /></i>
        <small>on {rupees(lines[g].total_income)} of income</small></li>)}</ul>
    </section>
  );
}

function Row({ name, regimes, lead, find }) {
  const [open, setOpen] = useState(false);
  return (
    <div className={`bill-row ${open ? "open" : ""} ${SUMS.includes(name) ? "sum" : ""}`}>
      <button onClick={() => setOpen(!open)} aria-expanded={open}><span>{regimes.map((g) => find(g, name)).find(Boolean).label}<Icon name="down" /></span>{regimes.map((g) => <b key={g} className={g === lead ? "lead" : ""}>{rupees(find(g, name)?.value)}</b>)}</button>
      {open && <div className="how">{regimes.map((g) => find(g, name) && <Working key={g} name={REGIME[g]} w={find(g, name)} />)}</div>}
    </div>
  );
}

const Working = ({ name, w }) => (
  <div className="working"><h3>{name}</h3>
    {w.steps.length > 0 && <ul>{w.steps.map((s, i) => <li key={i}><span>{s.text}</span><b>{rupees(s.amount)}</b></li>)}<li className="total"><span>{w.label}</span><b>{rupees(w.value)}</b></li></ul>}
    {w.text && <p>{w.text}</p>}<p className="rule">{w.rule}</p></div>
);

function Inputs({ id, state, act }) {
  const [path, setPath] = useState("");
  const schema = useSchema(state.form.form, state.income_year);
  if (!schema) return null;
  const names = Object.keys(schema.properties).filter((n) => !["confirmed", "income_year", "date_of_birth", "filing_date"].includes(n));
  const save = (value) => act(() => post(`/cases/${id}/edits`, [{ path, value }]));
  const node = path && plain(schema, schema.properties[path]);
  return (
    <details className="card change"><summary>Add or change a figure</summary>
      <label htmlFor="which">What to change</label>
      <select id="which" value={path} onChange={(e) => setPath(e.target.value)}><option value="">Choose</option>{names.map((n) => <option key={n} value={n}>{nameOf(n)}</option>)}</select>
      {path && (["list", "group"].includes(kindOf(node)) ? <Structure key={path} name={nameOf(path)} node={node} schema={schema} now={state.inputs[path]} save={save} />
        : <Field key={path} f={{ path }} schema={schema} inputs={state.inputs} save={save} />)}
      {path && state.origins && Object.entries(state.origins).filter(([k]) => k.startsWith(path)).map(([k, v]) => <p key={k} className="source">{nameOf(k)}: from {v}</p>)}
    </details>
  );
}
