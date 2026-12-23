import { useEffect, useState } from "react";
import { Title } from "./parts/Shell.jsx";
import { date, get, patch, post, rupees } from "./api.js";

const STATUS = { new: "New", checking: "Checking", fixed: "Fixed", no_change: "No change needed", later: "Decide later" };
const CAUSE = { "": "Not known yet", our_bug: "Our bug", our_entry: "Wrong entry in ours", winman_entry: "Wrong entry in Winman", winman_differs_from_act: "Winman differs from the Act", not_supported: "Not supported yet", rounding: "Rounding" };
const CHANGE = { fixed: "Now matches", newly_different: "Newly different", same: "No change" };
const RESULT = { matched: "Matches", partly_matched: "Entered lines match", different: "Different", nothing_entered: "Nothing entered", not_computed: "Not computed" };

export default function Feedback() {
  const [items, setItems] = useState(null);
  const [run, setRun] = useState(null);
  const [busy, setBusy] = useState(false);
  const [problem, setProblem] = useState("");
  useEffect(() => { get("/feedback").then(setItems, (e) => setProblem(e.message)); }, []);
  const change = async (f, body) => { try { const next = await patch(`/feedback/${f.id}`, body); setItems((all) => all.map((x) => (x.id === f.id ? next : x))); } catch (e) { setProblem(e.message); } };
  const rerun = async () => { setBusy(true); try { setRun(await post("/rerun")); } catch (e) { setProblem(e.message); } setBusy(false); };
  return (
    <>
      <Title sub="Every difference from Winman that was sent, exactly as it was at that moment." side={<><a className="button" href="/api/feedback.csv">Download CSV</a><button className="dark" onClick={rerun} disabled={busy}>{busy ? "Running…" : "Run all cases again"}</button></>}>Feedback</Title>
      {problem && <p className="alert" role="alert">{problem}</p>}
      {run && <section className="rerun card"><h2>On engine {run.engine_version}</h2>{run.cases.length ? <ul>{run.cases.map((c) => <li key={`${c.case_id}-${c.regime}`} className={c.change}><a href={`#/case/${c.case_id}/winman`}>{c.case}</a><span>{c.form}, {c.regime} regime</span><span>{RESULT[c.now]}</span><b>{CHANGE[c.change]}</b></li>)}</ul> : <p>No case has Winman figures yet.</p>}</section>}
      {items?.length === 0 && <p className="empty card">Nothing yet. When a case differs from Winman, one click on its Winman tab saves everything here.</p>}
      <ul className="feedback">{items?.map((f) => (
        <li key={f.id} className="card">
          <header><strong>{f.case_label}</strong><span>{f.form}, {f.regime} regime, {date(f.at)}, engine {f.engine_version}{f.winman_version && `, Winman ${f.winman_version}`}</span></header>
          <div className="scroll"><table className="lines"><thead><tr><th>Line</th><th>Prosperr</th><th>Winman</th><th>Difference</th></tr></thead>
            <tbody>{f.differences.map((d) => <tr key={d.line}><th scope="row">{d.label}</th><td>{rupees(d.ours)}</td><td>{rupees(d.winman)}</td><td>{rupees(d.difference)}</td></tr>)}</tbody></table></div>
          {f.note && <p>{f.note}</p>}
          <div className="actions">
            <label>Status <select value={f.status} onChange={(e) => change(f, { status: e.target.value })}>{Object.entries(STATUS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select></label>
            <label>Cause <select value={f.cause} onChange={(e) => change(f, { cause: e.target.value })}>{Object.entries(CAUSE).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select></label>
            <label>Fixed in <input defaultValue={f.fixed_in} maxLength={60} onBlur={(e) => e.target.value !== f.fixed_in && change(f, { fixed_in: e.target.value })} /></label>
          </div>
        </li>))}</ul>
    </>
  );
}
