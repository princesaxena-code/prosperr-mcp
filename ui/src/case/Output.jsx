import { useState } from "react";
import { download, post, save } from "../api.js";
import { Title } from "../parts/Shell.jsx";

const REGIME = { new: "New regime", old: "Old regime" };

export default function Output({ id, state, act }) {
  const regimes = Object.keys(state.lines || {});
  const [regime, setRegime] = useState(() => (state.result?.lower_tax_regime?.startsWith("old") ? "old" : "new"));
  if (!regimes.length) return <><Title>Sheet and return file</Title><p className="empty card">There is nothing to make until the tax is worked out. <a href={`#/case/${id}/questions`}>Go to the questions</a></p></>;
  const chosen = regimes.includes(regime) ? regime : regimes[0];
  return (
    <>
      <Title sub="Names, PAN and bank details typed here are not stored. They are gone when you leave this screen." side={<div className="segment" role="group" aria-label="Regime">{regimes.map((g) => <button key={g} aria-pressed={chosen === g} onClick={() => setRegime(g)}>{REGIME[g]}</button>)}</div>}>Sheet and return file</Title>
      <Sheet id={id} regime={chosen} final={state.result.final} act={act} />
      <ReturnFile key={chosen} id={id} regime={chosen} form={state.form.form} act={act} />
    </>
  );
}

function Sheet({ id, regime, final, act }) {
  const [name, setName] = useState(""), [pan, setPan] = useState("");
  const make = (e) => {
    e.preventDefault();
    const body = new FormData();
    Object.entries({ regime, name, pan }).forEach(([k, v]) => body.append(k, v));
    act(() => download(`/cases/${id}/sheet`, body, `computation_case_${id}_${regime}.pdf`));
  };
  return (
    <form className="card output" onSubmit={make}>
      <h2>Computation sheet</h2><p>A PDF for the client, with the income, the tax, both regimes and the sales.{!final && " It is marked as a draft while questions are open."}</p>
      <div className="fields">
        <div className="field"><label htmlFor="sheet-name">Client's name (optional)</label><input id="sheet-name" value={name} maxLength={125} autoComplete="off" onChange={(e) => setName(e.target.value)} /></div>
        <div className="field"><label htmlFor="sheet-pan">PAN (optional)</label><input id="sheet-pan" value={pan} maxLength={10} autoComplete="off" onChange={(e) => setPan(e.target.value.toUpperCase())} /></div>
      </div>
      <button className="dark">Download the PDF</button>
    </form>
  );
}

function ReturnFile({ id, regime, form, act }) {
  const [prefilled, setPrefilled] = useState(null), [typed, setTyped] = useState({}), [made, setMade] = useState(null), [changed, setChanged] = useState(false), [busy, setBusy] = useState(false);
  const check = async (e) => {
    e?.preventDefault();
    const body = new FormData();
    body.append("regime", regime);
    body.append("typed", JSON.stringify(typed));
    if (prefilled) body.append("prefilled", prefilled);
    setBusy(true);
    await act(async () => { setMade(await post(`/cases/${id}/return-file`, body)); setChanged(false); });
    setBusy(false);
  };
  const type = (key, value) => { setTyped((t) => ({ ...t, [key]: value })); setChanged(true); };
  const asked = made ? [...made.missing.filter((q) => !q.optional), ...made.given.filter((q) => !q.optional)] : [], extra = made ? [...made.missing, ...made.given].filter((q) => q.optional) : [];
  const left = made ? made.missing.filter((q) => !q.optional).length : 0, ready = made?.ready && !changed;
  const groups = [...new Set(asked.map((q) => q.group))], more = [...new Set(extra.map((q) => q.group))];
  return (
    <form className="card output" onSubmit={check}>
      <h2>Return file for {form}</h2><p>The return in the department's JSON format, for checking. The portal does not accept it for filing. The portal's prefilled file fills in most of the personal details; the rest is asked here. It makes a first return, not a revised or updated one.</p>
      <div className="field"><label htmlFor="prefilled">The portal's prefilled file (JSON)</label><input id="prefilled" type="file" accept=".json,application/json" onChange={(e) => { setPrefilled(e.target.files[0] || null); setChanged(true); }} /></div>
      {made && <>
        <Points title="This app cannot make the file for" points={made.cannot} />
        <Points title="To put right first" points={made.case} />
        <Points title="The file does not pass the department's checks. This is a fault of the app: please report it" points={made.faults} />
        <Points title="Good to know" points={made.notes} />
        {!made.cannot.length && groups.map((g) => <fieldset key={g}><legend>{g || "Other details"}</legend><div className="fields">{asked.filter((q) => q.group === g).map((q) => <Detail key={q.key} q={q} value={typed[q.key]} type={type} />)}</div></fieldset>)}
        {!made.cannot.length && more.map((g) => <details key={g}><summary>{g || "Other details"}: lines to fill in only if they apply</summary><div className="fields">{extra.filter((q) => q.group === g).map((q) => <Detail key={q.key} q={q} value={typed[q.key]} type={type} />)}</div></details>)}
      </>}
      <div className="actions">
        <button className={ready ? "" : "dark"} disabled={busy}>{busy ? "Checking…" : made ? "Check again" : "Check what is needed"}</button>
        {ready && <button type="button" className="dark" onClick={() => save(new Blob([JSON.stringify(made.file)], { type: "application/json" }), `${form.replace("-", "")}_case_${id}_${regime}.json`)}>Download the return file</button>}
        <p role="status">{ready ? "The file fits the department's format, and its sums add up." : made && !made.cannot.length && !changed && left ? `${left} detail${left === 1 ? "" : "s"} left` : ""}</p>
      </div>
    </form>
  );
}

const Points = ({ title, points }) => points.length > 0 && <div className="points"><h3>{title}</h3><ul>{points.map((p) => <li key={p}>{p}</li>)}</ul></div>;

function Detail({ q, value, type }) {
  const own = `d-${q.key}`, props = { id: own, value: value ?? "", autoComplete: "off", "aria-invalid": !!q.problem, onChange: (e) => type(q.key, e.target.value) };
  const names = Object.entries(q.choices);
  return (
    <div className="field"><label htmlFor={own}>{q.label}</label>
      {names.length ? <select {...props}><option value="">Choose</option>{names.map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select>
        : <input {...props} type={q.kind === "date" ? "date" : "text"} inputMode={["amount", "number", "count"].includes(q.kind) ? "numeric" : undefined} />}
      {q.hint && !value && <small>In the case: {names.length ? q.choices[q.hint] || q.hint : q.hint} <button type="button" className="link" onClick={() => type(q.key, q.hint)}>Use this</button></small>}
      {q.problem && <small className="wrong">{q.problem}</small>}
    </div>
  );
}
