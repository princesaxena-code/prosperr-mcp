import { useEffect, useState } from "react";
import { date, get, patch, post, remove, YEARS, yearName } from "./api.js";
import { Icon } from "./parts/Icon.jsx";
import { RenameButton, RenameForm } from "./parts/Rename.jsx";
import { Title } from "./parts/Shell.jsx";

export default function Cases() {
  const [cases, setCases] = useState(null);
  const [label, setLabel] = useState("");
  const [year, setYear] = useState("");
  const [problem, setProblem] = useState("");
  const [renaming, setRenaming] = useState(null);
  const load = () => get("/cases").then(setCases, (e) => setProblem(e.message));
  useEffect(() => { load(); }, []);

  const next = `Case ${(cases?.[0]?.id || 0) + 1}`;
  const add = async (e) => {
    e.preventDefault();
    try { location.hash = `#/case/${(await post("/cases", { label: label.trim() || next, income_year: year })).id}`; } catch (x) { setProblem(x.message); }
  };
  const rename = async (c, name) => {
    try { setProblem(""); await patch(`/cases/${c.id}`, { label: name }); await load(); return true; } catch (x) { setProblem(x.message); return false; }
  };
  const drop = async (c) => {
    if (confirm(`Delete ${c.label} with its figures, results and feedback? This cannot be undone.`)) { await remove(`/cases/${c.id}`).catch((x) => setProblem(x.message)); load(); }
  };
  return (
    <>
      <Title sub="One for each person and year.">Cases</Title>
      {problem && <p className="alert" role="alert">{problem}</p>}
      <div className="case-grid">
        <form className="case-new" onSubmit={add}>
          <h2>Start a new case</h2>
          <label htmlFor="label">Label. Use a number or nickname, not the client's name or PAN</label>
          <input id="label" value={label} onChange={(e) => setLabel(e.target.value)} maxLength={60} placeholder={next} />
          <fieldset className="years">
            <legend>Income of which year?</legend>
            {YEARS.map(([key, months, official]) => (
              <label key={key}><input type="radio" name="year" value={key} checked={year === key} onChange={() => setYear(key)} required /><span>{months}<small>{official}</small></span></label>
            ))}
          </fieldset>
          <button className="lime">Start <Icon name="next" /></button>
        </form>
        {cases?.map((c) => renaming === c.id ? (
          <article className="case-card renaming" key={c.id}><h2>Rename {c.label}</h2><RenameForm label={c.label} save={(name) => rename(c, name)} close={() => setRenaming(null)} /></article>
        ) : (
          <article className="case-card" key={c.id}>
            <a href={`#/case/${c.id}${c.final ? "/tax" : ""}`}>
              <span className={`tag ${c.form ? "form" : ""}`}>{c.form || "Form not known yet"}</span> <span className="tag">{yearName(c.income_year)}</span>
              <h2>{c.label}</h2>
              <p>{c.documents ? `${c.documents} document${c.documents === 1 ? "" : "s"}` : c.typed ? "Figures typed in" : "Nothing added yet"}{c.winman ? ", compared with Winman" : ""}</p>
              <p className={`status ${c.final ? "ok" : ""}`}>{c.final ? "Final" : "In progress"}<span>{date(c.created_at)}</span></p>
            </a>
            <div className="card-tools"><RenameButton label={c.label} open={() => setRenaming(c.id)} /><button className="icon-only" onClick={() => drop(c)} aria-label={`Delete ${c.label}`} title="Delete"><Icon name="close" /></button></div>
          </article>
        ))}
      </div>
    </>
  );
}
