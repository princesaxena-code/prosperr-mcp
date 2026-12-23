import { useEffect, useState } from "react";
import { date, get, post, remove } from "./api.js";
import { Icon } from "./parts/Icon.jsx";
import { Title } from "./parts/Shell.jsx";

export default function Cases() {
  const [cases, setCases] = useState(null);
  const [label, setLabel] = useState("");
  const [problem, setProblem] = useState("");
  const load = () => get("/cases").then(setCases, (e) => setProblem(e.message));
  useEffect(() => { load(); }, []);

  const next = `Case ${(cases?.[0]?.id || 0) + 1}`;
  const add = async (e) => {
    e.preventDefault();
    try { location.hash = `#/case/${(await post("/cases", { label: label.trim() || next })).id}`; } catch (x) { setProblem(x.message); }
  };
  const drop = async (c) => {
    if (confirm(`Delete ${c.label} with its figures, results and feedback? This cannot be undone.`)) { await remove(`/cases/${c.id}`).catch((x) => setProblem(x.message)); load(); }
  };
  return (
    <>
      <Title sub="One for each person and year. Assessment year 2026-27.">Cases</Title>
      {problem && <p className="alert" role="alert">{problem}</p>}
      <div className="case-grid">
        <form className="case-new" onSubmit={add}>
          <h2>Start a new case</h2>
          <label htmlFor="label">Label. Use a number or nickname, not the client's name or PAN</label>
          <input id="label" value={label} onChange={(e) => setLabel(e.target.value)} maxLength={60} placeholder={next} />
          <button className="lime">Start <Icon name="next" /></button>
        </form>
        {cases?.map((c) => (
          <article className="case-card" key={c.id}>
            <a href={`#/case/${c.id}${c.final ? "/tax" : ""}`}>
              <span className={`tag ${c.form ? "form" : ""}`}>{c.form || "Form not known yet"}</span>
              <h2>{c.label}</h2>
              <p>{c.documents} document{c.documents === 1 ? "" : "s"}{c.winman ? ", compared with Winman" : ""}</p>
              <p className={`status ${c.final ? "ok" : ""}`}>{c.final ? "Final" : "In progress"}<span>{date(c.created_at)}</span></p>
            </a>
            <button className="icon-only" onClick={() => drop(c)} aria-label={`Delete ${c.label}`}><Icon name="close" /></button>
          </article>
        ))}
      </div>
    </>
  );
}
