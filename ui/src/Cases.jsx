import { useEffect, useState } from "react";
import { date, get, post, remove } from "./api.js";

export default function Cases() {
  const [cases, setCases] = useState(null);
  const [label, setLabel] = useState("");
  const [problem, setProblem] = useState("");
  const load = () => get("/cases").then(setCases, (e) => setProblem(e.message));
  useEffect(() => { load(); }, []);

  const add = async (e) => {
    e.preventDefault();
    try { location.hash = `#/case/${(await post("/cases", { label: label.trim() || `Case ${(cases?.length || 0) + 1}` })).id}`; } catch (x) { setProblem(x.message); }
  };
  const drop = async (c) => {
    if (confirm(`Delete ${c.label} with its figures, results and feedback? This cannot be undone.`)) { await remove(`/cases/${c.id}`).catch((x) => setProblem(x.message)); load(); }
  };
  return (
    <main className="page">
      <h1>Cases</h1>
      <form className="new-case" onSubmit={add}>
        <label htmlFor="label">New case</label>
        <input id="label" value={label} onChange={(e) => setLabel(e.target.value)} maxLength={60} placeholder={`Case ${(cases?.length || 0) + 1}`} />
        <button className="main">Start</button>
        <small>Use a number or a nickname, not the client's name or PAN.</small>
      </form>
      {problem && <p className="problem" role="alert">{problem}</p>}
      {cases?.length === 0 && <p className="empty">No cases yet. Start one, then drop in its Form 16, AIS and 26AS.</p>}
      <ul className="cases">
        {cases?.map((c) => (
          <li key={c.id}>
            <a href={`#/case/${c.id}`}><strong>{c.label}</strong>
              <span>{c.documents} document{c.documents === 1 ? "" : "s"}{c.winman ? ", Winman entered" : ""}{c.feedback ? `, ${c.feedback} feedback` : ""}</span></a>
            <span className={`form-mark ${c.form ? "" : "none"}`}>{c.form || "Form not known"}</span>
            <span className="when">{c.final ? "Final" : "Draft"} · {date(c.created_at)}</span>
            <button className="quiet" onClick={() => drop(c)} aria-label={`Delete ${c.label}`}>Delete</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
