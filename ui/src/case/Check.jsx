import { useState } from "react";
import { post, shown, wholeRupees } from "../api.js";

export default function Check({ id, state, act }) {
  const documents = state.documents.filter((d) => d.status === "done" && d.values.length);
  const save = (ids, more = {}) => act(() => post(`/cases/${id}/values`, { ids, ...more }));
  const agreed = documents.flatMap((d) => d.values).filter((v) => !v.confirmed && v.status !== "check").map((v) => v.id);
  if (!documents.length) return <p className="empty">No figures to check yet. <a href={`#/case/${id}/documents`}>Add documents</a>, or <a href={`#/case/${id}/questions`}>go on to the questions</a>.</p>;
  return (
    <>
      <div className="lead">
        <h2>{state.to_confirm ? `${state.to_confirm} figures wait for your yes` : "All figures are confirmed"}</h2>
        {agreed.length > 0 && <button className="main" onClick={() => save(agreed)}>Accept the {agreed.length} with no doubts</button>}
        {!state.to_confirm && <a className="main link" href={`#/case/${id}/questions`}>Go to the questions</a>}
        <p>Only confirmed figures are used for the tax.</p>
      </div>
      {state.notes.length > 0 && <ul className="notes">{state.notes.map((n) => <li key={n.text} className={n.level}>{n.text}</li>)}</ul>}
      {documents.map((d) => (
        <section key={d.id} className="doc">
          <h3>{d.name} {d.source && <small>{d.source}</small>}</h3>
          <ul className="values">{[...d.values].sort((a, b) => (b.status === "check") - (a.status === "check")).map((v) => <Value key={v.id} v={v} group={v.group === d.source ? "" : v.group} save={save} />)}</ul>
        </section>
      ))}
    </>
  );
}

function Value({ v, group, save }) {
  const [text, setText] = useState(null);
  const [more, setMore] = useState(false);
  const value = v.corrected ?? v.value;
  const bad = text !== null && v.kind === "amount" && wholeRupees(text) === null;
  const store = async (e) => { e.preventDefault(); if (!bad && await save([v.id], { corrected: v.kind === "amount" ? String(wholeRupees(text)) : text })) setText(null); };
  return (
    <li className={`value ${v.status} ${v.confirmed ? "confirmed" : ""}`}>
      <div className="what"><strong>{v.label}</strong>{group && <span>{group}</span>}</div>
      {text === null ? <button className="amount" onClick={() => setText(value)} aria-label={`Change ${v.label}`}>{shown(value, v.kind)}</button>
        : <form onSubmit={store}><input autoFocus aria-label={v.label} aria-invalid={bad} value={text} onChange={(e) => setText(e.target.value)} /><button className="main" disabled={bad}>Save</button><button type="button" className="quiet" onClick={() => setText(null)}>Cancel</button></form>}
      <button className="mark" onClick={() => setMore(!more)} aria-expanded={more}>{v.corrected != null ? "Corrected" : v.status === "agreed" ? "Both agree" : v.status === "exact" ? "Exact" : "Check"}</button>
      <button className={v.confirmed ? "quiet" : v.status === "check" ? "main small" : "small"} onClick={() => save([v.id], { confirmed: !v.confirmed })}>{v.confirmed ? "Undo" : "Accept"}</button>
      {v.status === "check" && v.note && <p className="why">{v.note}{Object.keys(v.readings).length > 1 && new Set(Object.values(v.readings)).size > 1 ? `: ${Object.entries(v.readings).map(([r, x]) => `${r} ${shown(x, v.kind)}`).join(", ")}` : ""}</p>}
      {more && <p className="source">Page {v.page}: {v.text || "no text"}</p>}
    </li>
  );
}
