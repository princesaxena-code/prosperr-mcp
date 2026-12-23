import { useState } from "react";
import { post, rupees } from "../api.js";
import { Structure } from "../parts/Fields.jsx";
import { kindOf, nameOf, plain, useSchema } from "../parts/schema.js";
import { Field } from "../parts/Fields.jsx";

const REGIME = { new: "New regime", old: "Old regime" };

export default function Tax({ id, state, act }) {
  const [open, setOpen] = useState(null);
  if (!state.form) return <p className="empty">The tax appears once the form is known. <a href={`#/case/${id}/questions`}>Answer {state.open_questions.length} questions</a></p>;
  if (!state.form.can_compute) return <p className="empty">This case needs {state.form.form}: {state.form.reasons.join(". ")}. Its tax is not built yet. ITR-1 and ITR-2 are.</p>;
  if (!state.result) return <ul className="notes">{state.errors.map((e) => <li key={e} className="mismatch">{e}</li>)}</ul>;
  const { result, lines, workings } = state, regimes = Object.keys(lines);
  if (!regimes.length) return <ul className="notes">{result.issues.map((i) => <li key={i} className="mismatch">{i}</li>)}</ul>;
  const best = regimes.find((g) => result.lower_tax_regime?.startsWith(g));
  const names = [...new Set(regimes.flatMap((g) => workings[g].map((w) => w.line)))];
  const find = (g, name) => workings[g].find((w) => w.line === name);
  const still = result.questions.length + result.doubts.length;
  const warnings = [...new Set(regimes.flatMap((g) => result[`${g}_regime`].warnings || []))];
  return (
    <>
      {!result.final && <p className="draft"><strong>Draft.</strong> {still} open question{still === 1 ? "" : "s"} can still change these figures. <a href={`#/case/${id}/questions`}>Answer them</a></p>}
      <div className="outcomes">{regimes.map((g) => <Outcome key={g} name={REGIME[g]} l={lines[g]} best={g === best} tie={!best} />)}</div>
      {warnings.length > 0 && <ul className="notes">{warnings.map((w) => <li key={w}>{w.replace(/\b[a-z]+(_[a-z0-9]+)+\b/g, (m) => m.replaceAll("_", " "))}</li>)}</ul>}
      <p className="hint">Choose a line to see how it was worked out.</p>
      <div className="scroll"><table className="lines">
        <thead><tr><th>Line</th>{regimes.map((g) => <th key={g}>{REGIME[g]}</th>)}</tr></thead>
        <tbody>{names.map((name) => {
          const any = regimes.map((g) => find(g, name)).find(Boolean), on = open === name;
          if (regimes.every((g) => !find(g, name)?.value) && !["net_tax"].includes(name)) return null;
          return [
            <tr key={name} className={`${on ? "on" : ""} ${["total_income", "net_tax", "gross_total_income", "total_liability"].includes(name) ? "sum" : ""}`}>
              <th scope="row"><button onClick={() => setOpen(on ? null : name)} aria-expanded={on}>{any.label}</button></th>{regimes.map((g) => <td key={g}>{rupees(find(g, name)?.value)}</td>)}</tr>,
            on && <tr key={`${name}-how`} className="how"><td colSpan={regimes.length + 1}><div>{regimes.map((g) => find(g, name) && <Working key={g} name={REGIME[g]} w={find(g, name)} />)}</div></td></tr>,
          ];
        })}</tbody>
      </table></div>
      <Inputs id={id} state={state} act={act} />
      <p className="foot">Engine version {state.engine_version}</p>
    </>
  );
}

const Outcome = ({ name, l, best, tie }) => (
  <section className={best ? "best" : ""}><h2>{name}{best ? ": lower tax" : tie ? ": same tax" : ""}</h2>
    <p className="big">{rupees(l.refund || l.tax_payable || 0)}</p><p>{l.refund ? "refund" : l.tax_payable ? "to pay" : "nothing to pay"}</p>
    <p className="under">Net tax {rupees(l.net_tax)} on {rupees(l.total_income)}</p></section>
);

const Working = ({ name, w }) => (
  <div className="working"><h4>{name}</h4>
    {w.steps.length > 0 && <ul>{w.steps.map((s, i) => <li key={i}><span>{s.text}</span><b>{rupees(s.amount)}</b></li>)}<li className="total"><span>{w.label}</span><b>{rupees(w.value)}</b></li></ul>}
    {w.text && <p>{w.text}</p>}<p className="rule">{w.rule}</p></div>
);

function Inputs({ id, state, act }) {
  const [path, setPath] = useState("");
  const schema = useSchema(state.form.form);
  if (!schema) return null;
  const names = Object.keys(schema.properties).filter((n) => !["confirmed", "date_of_birth", "filing_date"].includes(n));
  const save = (value) => act(() => post(`/cases/${id}/edits`, [{ path, value }]));
  const node = path && plain(schema, schema.properties[path]);
  return (
    <details className="change"><summary>Add or change a figure</summary>
      <label htmlFor="which">What to change</label>
      <select id="which" value={path} onChange={(e) => setPath(e.target.value)}><option value="">Choose</option>{names.map((n) => <option key={n} value={n}>{nameOf(n)}</option>)}</select>
      {path && (["list", "group"].includes(kindOf(node)) ? <Structure key={path} name={nameOf(path)} node={node} schema={schema} now={state.inputs[path]} save={save} />
        : <Field key={path} f={{ path }} schema={schema} inputs={state.inputs} save={save} />)}
      {path && state.origins && Object.entries(state.origins).filter(([k]) => k.startsWith(path)).map(([k, v]) => <p key={k} className="source">{nameOf(k)}: from {v}</p>)}
    </details>
  );
}
